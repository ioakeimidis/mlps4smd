"""Jarzynski free-energy profile with bootstrap error bars, from the work_*.csv files written by smd_openmm.py pull.

    python jarzynski.py work_*.csv --out profile --label R10_100

Writes <out>.csv and <out>.png. The profile is plotted against the spring centre r0 (the moving restraint position).
Bootstrap follows the SI: 500 random half-sets of the runs (N/2 runs each, without replacement).
"""
import argparse, sys
import numpy as np

KB = 0.0019872041   # kcal/mol/K


def load(files):
    arrs = [np.genfromtxt(f, delimiter=",", skip_header=1) for f in files]
    n = min(len(a) for a in arrs)
    arrs = [a[:n] for a in arrs]
    r0 = arrs[0][:, 0]
    for a in arrs:
        assert np.allclose(a[:, 0], r0), "runs have different r0 grids"
    W = np.stack([a[:, 1] for a in arrs])            # runs x points
    water = np.stack([a[:, 3] for a in arrs]).astype(float)
    return r0, W, water


def jarzynski(W, kT):
    """dG(r0) = -kT ln < exp(-W/kT) >, computed stably. W: runs x points."""
    a = -W / kT
    m = a.max(axis=0)
    return -kT * (m + np.log(np.mean(np.exp(a - m), axis=0)))


def weighted_mean(W, X, kT):
    """Boltzmann-weighted mean of X (SI Eq. 7-8)."""
    a = -W / kT
    a = a - a.max(axis=0)
    F = np.exp(a); F /= F.sum(axis=0)
    return (F * X).sum(axis=0)


def smooth(G, w=15):
    """Moving average over w points (edges handled by shrinking the window)."""
    k = np.ones(w) / w
    num = np.convolve(G, k, mode="same")
    den = np.convolve(np.ones_like(G), k, mode="same")
    return num / den


def barrier(r0, G, min_prominence=0.15, w=15, bound_max=3.6):
    """Barrier = height of a real peak between the unbound end and the bound minimum, above that minimum
    (SI Table S6: ddG_TS = dG_max - dG_min). The bound minimum is the lowest point with r0 <= bound_max:
    it is NOT the global minimum, because in the paper the bound state can lie above the unbound one (dG_min > 0).
    A real peak must be an interior local maximum of the smoothed profile with prominence >= min_prominence (kcal/mol);
    a profile that just slopes down towards the bound state has NO barrier (returns 0.0, nan).
    Returns (barrier, r_ts, r_min). r0 runs from large (unbound) to small (bound)."""
    from scipy.signal import find_peaks
    Gs = smooth(G, w)
    bound = np.where(r0 <= bound_max)[0]
    i_min = int(bound[np.argmin(Gs[bound])]) if len(bound) else int(np.argmin(Gs))
    if i_min < 3:
        return 0.0, float("nan"), float(r0[i_min])
    peaks, props = find_peaks(Gs[:i_min + 1], prominence=min_prominence)
    if len(peaks) == 0:
        return 0.0, float("nan"), float(r0[i_min])
    j = int(peaks[np.argmax(props["prominences"])])
    return float(Gs[j] - Gs[i_min]), float(r0[j]), float(r0[i_min])


def analyse(r0, W, water, T=300.0, nboot=500, seed=0, bound_max=3.6):
    kT = KB * T
    G = jarzynski(W, kT)
    rng = np.random.default_rng(seed)
    N = W.shape[0]
    boots, bar, pos = [], [], []
    for _ in range(nboot):
        idx = rng.choice(N, size=max(2, N // 2), replace=False)
        g = jarzynski(W[idx], kT); boots.append(g)
        b, rts, _ = barrier(r0, g, bound_max=bound_max); bar.append(b); pos.append(rts)
    found = float(np.mean(np.array(bar) > 0))
    boots = np.array(boots)
    return dict(G=G, G_mean=boots.mean(0), G_sd=boots.std(0),
                barrier_mean=float(np.mean(bar)), barrier_sd=float(np.std(bar)), barrier_found=found,
                barrier_mean_found=float(np.mean([b for b in bar if b > 0])) if found > 0 else 0.0,
                ts_pos_mean=float(np.nanmean(pos)) if np.any(~np.isnan(pos)) else float('nan'), ts_pos_sd=float(np.nanstd(pos)) if np.any(~np.isnan(pos)) else float('nan'),
                dissipation=float(W[:, -1].mean() - G[-1]),
                water=weighted_mean(W, water, kT) if (water >= 0).all() else None)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("files", nargs="+")
    p.add_argument("--out", default="profile")
    p.add_argument("--label", default="")
    p.add_argument("--T", type=float, default=300.0)
    p.add_argument("--bound-max", dest="bound_max", type=float, default=3.6,
                   help="the bound minimum is searched at r0 <= this (A)")
    a = p.parse_args()
    r0, W, water = load(a.files)
    res = analyse(r0, W, water, T=a.T, bound_max=a.bound_max)
    N = W.shape[0]
    print(f"{N} runs, {len(r0)} points per run")
    print(f"free energy at r0={r0[-1]:.2f} A (end of pull): {res['G_mean'][-1]:.2f} +/- {res['G_sd'][-1]:.2f} kcal/mol")
    Gs = smooth(res["G_mean"]); bnd = np.where(r0 <= a.bound_max)[0]
    ib = int(bnd[np.argmin(Gs[bnd])])
    print(f"bound minimum (smoothed mean profile, r0 <= {a.bound_max} A): {Gs[ib]:.2f} kcal/mol at r0 = {r0[ib]:.2f} A"
          + ("  (at the edge of the search window: no clear bound well)" if ib in (bnd[0], bnd[-1]) else ""))
    print(f"a barrier peak was found in {100*res['barrier_found']:.0f}% of the bootstrap profiles")
    if res['barrier_found'] > 0:
        print(f"barrier height where found: {res['barrier_mean_found']:.2f} kcal/mol (all samples, zeros included: {res['barrier_mean']:.2f} +/- {res['barrier_sd']:.2f})")
        print(f"barrier position r0: {res['ts_pos_mean']:.2f} +/- {res['ts_pos_sd']:.2f} A")
    else:
        print("no barrier: the profile has no interior peak between the unbound end and the bound minimum")
    kT = KB * a.T
    print(f"mean dissipated work at the end: {res['dissipation']:.2f} kcal/mol (kT = {kT:.2f} kcal/mol)")
    if res['dissipation'] > kT:
        print(f"WARNING: dissipation is above kT, so the Jarzynski estimate is biased: pull slower or run more")
    if N < 10:
        print("WARNING: fewer than 10 runs; the error bars are not reliable.")
    cols = [r0, res["G_mean"], res["G_sd"]] + ([res["water"]] if res["water"] is not None else [])
    hdr = "r0_A,dG_kcal,sd_kcal" + (",waters_within_3p4A" if res["water"] is not None else "")
    np.savetxt(a.out + ".csv", np.column_stack(cols), delimiter=",", header=hdr, comments="", fmt="%.4f")
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(5.5, 3.8))
    ax.plot(r0, res["G_mean"], color="#1f77b4")
    ax.fill_between(r0, res["G_mean"] - res["G_sd"], res["G_mean"] + res["G_sd"], color="#1f77b4", alpha=0.25)
    ax.invert_xaxis(); ax.set_xlabel("spring centre r0 (A), N...N distance"); ax.set_ylabel("free energy (kcal/mol)")
    ax.set_title(f"{a.label} ({N} runs; barrier found in {100*res['barrier_found']:.0f}% of bootstraps)", fontsize=9)
    fig.tight_layout(); fig.savefig(a.out + ".png", dpi=200)
    print("wrote", a.out + ".csv and", a.out + ".png")


if __name__ == "__main__":
    main()
