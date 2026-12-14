"""Figures of the Jarzynski free-energy profiles (docs/profiles/*/profile_*.csv,
copied from the cluster). Run: python docs/plot_profiles.py  -> docs/figures/*.png
Shaded bands are +/- 1 SD over the 500 half-set bootstraps written by jarzynski.py.
"""
import csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures")
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"   # validated set (dataviz validator)
INK, INK2, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"
TITLES = {"R10_100": "R10_100 (buried nitrile)", "R10_080": "R10_080 (exposed nitrile)"}
# SI Table S6, 300 K: bound minimum and barrier top (kcal/mol); barrier position from SI p. S23
SI = {"R10_100": (0.58, 1.15), "R10_080": (0.27, 0.54)}

plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 150})


def load(system, label):
    with open(os.path.join(HERE, "profiles", system, f"profile_{label}.csv")) as f:
        rows = list(csv.DictReader(f))
    col = lambda k: np.array([float(r[k]) for r in rows])
    return col("r0_A"), col("dG_kcal"), col("sd_kcal"), col("waters_within_3p4A")


def figure(series, fname, suptitle, show_si=False, waters=True, out=OUT):
    nrow = 2 if waters else 1
    fig, axes = plt.subplots(nrow, 2, figsize=(9.5, 6.4 if waters else 3.9), sharex=True,
                             sharey="row", squeeze=False,
                             gridspec_kw={"height_ratios": [2.2, 1] if waters else [1]})
    for j, system in enumerate(["R10_100", "R10_080"]):
        ax = axes[0, j]
        ax.axhline(0, color=GRID, lw=1, zorder=0)
        for label, name, color, ls in series:
            if not os.path.exists(os.path.join(HERE, "profiles", system, f"profile_{label}.csv")):
                print(f"  (no profile_{label}.csv for {system}: curve skipped)")
                continue
            r, g, sd, w = load(system, label)
            ax.fill_between(r, g - sd, g + sd, color=color, alpha=0.18, lw=0)
            ax.plot(r, g, color=color, lw=2, ls=ls, label=name)
            if waters:
                k = 11                              # running mean over 11 points (0.22 A)
                ws = np.convolve(w, np.ones(k) / k, mode="same")
                axes[1, j].plot(r[k:-k], ws[k:-k], color=color, lw=2, ls=ls)
        if show_si:
            mn, mx = SI[system]
            for y in (mn, mx):
                ax.axhline(y, color=INK2, lw=1, ls=":", zorder=0)
            ax.text(6.9, -1.35, f"dotted: SI Table S6 bound minimum ({mn:.2f})\nand barrier top ({mx:.2f}), kcal/mol",
                    color=INK2, fontsize=8, ha="left", va="bottom")
        ax.set_title(TITLES[system], color=INK, fontsize=11, loc="left")
        ax.set_xlim(7.0, 2.5)                       # pull direction: left to right
        ax.set_ylim(-1.5, 2.5)
        ax.grid(axis="y", color=GRID, lw=0.8)
        if j == 0:
            ax.set_ylabel("ΔG (kcal/mol)")
            ax.legend(frameon=False, loc="upper left")
        if waters:
            a = axes[1, j]
            a.grid(axis="y", color=GRID, lw=0.8)
            if j == 0:
                a.set_ylabel("waters within 3.4 Å\nof nitrile N (smoothed)")
    for a in axes[-1]:
        a.set_xlabel("N···N spring centre r0 (Å)  →  pull direction")
    fig.suptitle(suptitle, color=INK, fontsize=12, x=0.01, ha="left")
    fig.tight_layout(w_pad=3)
    os.makedirs(out, exist_ok=True)
    fig.savefig(os.path.join(out, fname))
    plt.close(fig)
    print("wrote", os.path.join(out, fname))


# 1. Main result: force field vs MACE-OFF23 on the solute, corrected cup, RESP charges, 20 x 200 ps each
figure([("nonresp200", "force field (20 × 200 ps)", BLUE, "-"),
        ("soluteresp200", "MACE on solute (20 × 200 ps)", ORANGE, "--")],
       "fig1_ff_vs_mace.png", "Force field vs MACE-OFF23 on the hydrogen bond (corrected cup, RESP charges)")
# 1b. The same with AM1-BCC charges (round 4): the MACE result depends on the force-field charges of the solute
figure([("nonect200", "force field (20 × 200 ps)", BLUE, "-"),
        ("solutect200", "MACE on solute (20 × 200 ps)", ORANGE, "--")],
       "fig1b_ff_vs_mace_am1bcc.png", "Force field vs MACE-OFF23, AM1-BCC charges (round 4)")

# 2. Force-field baseline vs the paper: the cup fix, both with the paper protocol (20 x 1 ns)
figure([("none1ns", "old cup, AM1-BCC charges", ORANGE, "--"),
        ("ct1ns", "corrected cup, AM1-BCC charges", BLUE, "-"),
        ("resp1ns", "corrected cup, RESP charges", AQUA, "-.")],
       "fig2_cup_fix_vs_si.png", "Force-field baseline, paper protocol (20 × 1 ns), vs SI Table S6",
       show_si=True, waters=False)

# 3. Pull-speed check: same force field and snapshots, 1 ns vs 200 ps pulls
figure([("ct1ns", "20 × 1 ns", BLUE, "-"),
        ("nonect200", "20 × 200 ps", ORANGE, "--")],
       "fig3_pull_speed.png", "Force field, corrected cup: effect of pull speed", waters=False)
# 3 (RESP). The same check with RESP charges: resp1ns and nonresp200 start from the same eq_resp1ns snapshots
figure([("resp1ns", "20 × 1 ns", BLUE, "-"),
        ("nonresp200", "20 × 200 ps", ORANGE, "--")],
       "fig3_pull_speed_resp.png", "Force field, corrected cup, RESP charges: effect of pull speed", waters=False,
       out=HERE)
