"""Matched-pull comparison figures: every curve from the SAME number of pulls (the even snapshots 00, 02, ..., 18).

    python3 toy_model/plot_matched.py [--work data/work] [--out docs/figures]

Reads data/work/R10_100|R10_080/work_<run>_NN.csv (copied from the cluster; not in git) and writes
  fig5_vacuum_ff_vs_mace.png         vacuum: force field vs MACE-OFF23 small (solute)
  fig6_mace_mechanical_vs_emle.png   water: MACE solute, mechanical vs electrostatic (EMLE) embedding
plus a CSV of each matched profile and a printed summary. Profiles and bootstrap errors as in jarzynski.py.
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jarzynski import load, analyse, smooth, KB  # noqa: E402

SNAPS = [f"{i:02d}" for i in range(0, 20, 2)]           # the 10 even snapshots used by every ML run
SYSTEMS = [("R10_100", "buried pocket (R10_100)"), ("R10_080", "exposed pocket (R10_080)")]
BLUE, ORANGE = "#0072B2", "#D55E00"                      # Okabe-Ito pair, colour-blind safe
FIGS = {
    "fig5_vacuum_ff_vs_mace": dict(
        title="Vacuum: force field vs MACE-OFF23 on the solute (10 pulls each)", ylim=(-3.2, 6),
        runs=[("vacnone", "force field", BLUE), ("vacsolute", "MACE-OFF23", ORANGE)], water=False),
    "fig6_mace_mechanical_vs_emle": dict(
        title="ML/MM in water: mechanical vs electrostatic (EMLE) embedding (10 pulls each)\n"
              "ML = acetonitrile + ammonia (MACE-OFF23); MM = TIP3P water + methane cup (GAFF)",
        ylim=(-1.8, 6), runs=[("aasolute", "mechanical (fixed FF charges)", BLUE), ("aaemle", "electrostatic (EMLE)", ORANGE)], water=True),
}


def profile(work, sys_, run):
    files = [os.path.join(work, sys_, f"work_{run}_{s}.csv") for s in SNAPS]
    missing = [f for f in files if not os.path.exists(f)]
    if missing:
        sys.exit(f"missing work files, e.g. {missing[0]}")
    r0, W, water = load(files)
    res = analyse(r0, W, water)
    return r0, W, res


def summary(r0, res, label):
    kT = KB * 300
    Gs = smooth(res["G_mean"])
    i = int(np.argmin(Gs))
    top = int(np.argmax(Gs[: i + 1])) if i > 0 else 0
    print(f"  {label:22s} lowest point {Gs[i]:+.2f} at {r0[i]:.2f} A; highest point before it {Gs[top]:+.2f} at "
          f"{r0[top]:.2f} A; end (2.5 A) {res['G_mean'][-1]:.2f} +/- {res['G_sd'][-1]:.2f}; "
          f"barrier found in {100*res['barrier_found']:.0f}% of bootstraps; dissipation {res['dissipation']:.2f}"
          + (" (> kT!)" if res["dissipation"] > kT else ""))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--work", default="data/work")
    p.add_argument("--out", default="docs/figures")
    a = p.parse_args()
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    os.makedirs(a.out, exist_ok=True)
    for name, spec in FIGS.items():
        print(f"== {name}")
        rows = 2 if spec["water"] else 1
        fig, axes = plt.subplots(rows, 2, figsize=(10, 6.2 if rows == 2 else 4.2), sharex=True, sharey="row", squeeze=False,
                                 gridspec_kw={"height_ratios": [3, 1]} if rows == 2 else None)
        for c, (sys_, sys_label) in enumerate(SYSTEMS):
            ax = axes[0][c]
            print(f" {sys_}")
            out_cols, hdr = [], ["r0_A"]
            for run, label, col in spec["runs"]:
                r0, W, res = profile(a.work, sys_, run)
                summary(r0, res, label)
                G, sd = res["G_mean"], res["G_sd"]
                ax.fill_between(r0, G - sd, G + sd, color=col, alpha=0.2, lw=0)
                ax.plot(r0, G, color=col, lw=2, label=label)
                if not out_cols:
                    out_cols.append(r0)
                out_cols += [G, sd]; hdr += [f"dG_{run}", f"sd_{run}"]
                if spec["water"]:
                    w = res["water"]
                    axes[1][c].plot(r0, smooth(w), color=col, lw=2)        # 15-point moving average
                    out_cols.append(w); hdr.append(f"waters_{run}")
            np.savetxt(os.path.join(a.out, f"{name}_{sys_}.csv"), np.column_stack(out_cols), delimiter=",",
                       header=",".join(hdr), comments="", fmt="%.4f")
            ax.axhline(0, color="#999999", lw=0.8, zorder=0)
            ax.set_title(sys_label, fontsize=11)
            ax.set_ylabel("free energy (kcal/mol)") if c == 0 else None
            ax.grid(alpha=0.25, lw=0.6)
            ax.set_ylim(*spec["ylim"])                    # clip the steep contact wall so the region of interest shows
            if spec["water"]:
                wa = axes[1][c]
                wa.set_ylabel("waters on\nnitrile N") if c == 0 else None
                wa.set_ylim(0, 3); wa.grid(alpha=0.25, lw=0.6)
        bottom = axes[-1]
        for ax in bottom:
            ax.set_xlabel("N...N spring centre r0 (Å)   ← pull direction")
        axes[0][0].invert_xaxis()                         # shared x: pull goes from 7 Å (left) to 2.5 Å (right)
        axes[0][1].legend(loc="upper left", frameon=False, fontsize=9)
        fig.suptitle(spec["title"], fontsize=11)
        fig.text(0.01, 0.005, "Same starting snapshots (even 00-18) for every curve; band = ±1 SD over 500 half-set "
                 "bootstraps; contact wall clipped." + ("\nWaters: Boltzmann-weighted count within 3.4 Å of the "
                 "nitrile N, 15-point moving average." if spec["water"] else ""),
                 fontsize=7.5, color="#555555")
        fig.tight_layout(rect=(0, 0.05 if spec["water"] else 0.03, 1, 0.96))
        path = os.path.join(a.out, name + ".png")
        fig.savefig(path, dpi=200)
        plt.close(fig)
        print(f" wrote {path}")


if __name__ == "__main__":
    main()
