"""Independent 1D numerical test of the SMD work bookkeeping (smd_openmm.py::cmd_pull)
and Jarzynski free-energy analysis (jarzynski.py).

Uses only numpy, scipy and matplotlib (no OpenMM). Runs a 1D BAOAB Langevin particle
at T = 300 K (kT = 0.596 kcal/mol) pulled by a stiff harmonic spring
0.5 * k * (r - r0)^2 (k = 5000 kcal/mol/A^2) from r0 = 7.0 A to 2.5 A, mirroring
cmd_pull's pre-pull spring ramp + hold (starting from a wider ~0.3 A snapshot spread),
2 fs spring-centre update interval (--update-fs), protocol work accumulation, and
fixed-dA output grid logic.

Run directly:
    python3 test_smd_1d.py
or via pytest:
    pytest test_smd_1d.py
"""
import os
import subprocess
import sys
import tempfile
import time
import numpy as np

# Allow running from repo root or from inside toy_model/
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
if THIS_DIR not in sys.path:
    sys.path.insert(0, THIS_DIR)

import jarzynski

T_KELVIN = 300.0
KT = jarzynski.KB * T_KELVIN          # 0.59616 kcal/mol
K_SPRING = 5000.0                     # kcal/mol/A^2 (0.5 * k * (r - r0)^2)
R_START = 7.0                         # A
R_END = 2.5                           # A
MASS_N = 14.007                       # g/mol (ammonia nitrogen)
GAMMA_PS = 6.0                        # ps^-1 (SI p. S16)
# Acceleration conversion: 1 (kcal/mol/A) / (g/mol) = 418.4 A/ps^2
ACCEL_CONV = 418.4

_TRAPEZOID = getattr(np, "trapezoid", getattr(np, "trapz", None))


# ------------------------------------------------------------------ model potentials
def _u_base(r):
    """Shallow bound well near 3.0 A with a repulsive wall below ~2.8 A."""
    well = -0.60 * np.exp(-0.5 * ((r - 3.0) / 0.50) ** 2)
    wall = 0.35 * np.exp(-(r - 2.65) / 0.15)
    return well + wall


def _du_base(r):
    well_d = 0.60 * ((r - 3.0) / 0.50 ** 2) * np.exp(-0.5 * ((r - 3.0) / 0.50) ** 2)
    wall_d = -(0.35 / 0.15) * np.exp(-(r - 2.65) / 0.15)
    return well_d + wall_d


def u_nobump(r):
    """Smooth potential without an interior barrier, shifted so U(7.0 A) = 0."""
    return _u_base(r) - _u_base(R_START)


def du_nobump(r):
    return _du_base(r)


def u_barrier(r):
    """Potential with a 0.6 kcal/mol Gaussian barrier at 4.0 A above the shallow well at 3.0 A."""
    bump = 0.60 * np.exp(-0.5 * ((r - 4.0) / 0.35) ** 2)
    bump_ref = 0.60 * np.exp(-0.5 * ((R_START - 4.0) / 0.35) ** 2)
    return u_nobump(r) + (bump - bump_ref)


def du_barrier(r):
    bump_d = -0.60 * ((r - 4.0) / 0.35 ** 2) * np.exp(-0.5 * ((r - 4.0) / 0.35) ** 2)
    return du_nobump(r) + bump_d


def _u_table_s6_raw(r):
    """SI Table S6-like R10_100 profile at 300 K: unbound=0, bound min ~+0.58 near 3.2 A,
    transition-state peak ~+1.15 near 4.0 A, steric wall below 3.0 A."""
    step = 0.56 / (1.0 + np.exp((r - 5.2) / 0.35))
    bump = 0.60 * np.exp(-0.5 * ((r - 4.0) / 0.35) ** 2)
    wall = 0.40 * np.exp(-(r - 2.65) / 0.14)
    return step + bump + wall


def u_table_s6(r):
    return _u_table_s6_raw(r) - _u_table_s6_raw(R_START)


def du_table_s6(r):
    s = 1.0 / (1.0 + np.exp((r - 5.2) / 0.35))
    step_d = -(0.56 / 0.35) * s * (1.0 - s)
    bump_d = -0.60 * ((r - 4.0) / 0.35 ** 2) * np.exp(-0.5 * ((r - 4.0) / 0.35) ** 2)
    wall_d = -(0.40 / 0.14) * np.exp(-(r - 2.65) / 0.14)
    return step_d + bump_d + wall_d


def exact_pmf(u_fn, r0_grid, k=K_SPRING, kT=KT):
    """Exact free-energy profile F(r0) - F(r_start) of U(r) + 0.5*k*(r - r0)^2 via
    dense quadrature over +/- 8 sigma around each r0."""
    sigma = np.sqrt(kT / k)
    offsets = np.linspace(-8.0 * sigma, 8.0 * sigma, 401)
    r_mat = r0_grid[:, None] + offsets[None, :]
    log_w = -(u_fn(r_mat) + 0.5 * k * (offsets[None, :] ** 2)) / kT
    m = log_w.max(axis=1, keepdims=True)
    log_z = m[:, 0] + np.log(_TRAPEZOID(np.exp(log_w - m), offsets, axis=1))
    F = -kT * log_z
    return F - F[0]


# ------------------------------------------------------------------ 1D BAOAB SMD engine
def _baoab_steps(r, v, du_fn, k_spring, r0, nsteps, dt_ps, mass, c1, c2, rng):
    for _ in range(nsteps):
        a = -ACCEL_CONV * (du_fn(r) + k_spring * (r - r0)) / mass
        v += 0.5 * dt_ps * a
        r += 0.5 * dt_ps * v
        v = c1 * v + c2 * rng.normal(size=r.shape)
        r += 0.5 * dt_ps * v
        a = -ACCEL_CONV * (du_fn(r) + k_spring * (r - r0)) / mass
        v += 0.5 * dt_ps * a
    return r, v


def run_smd_ensemble(
    u_fn,
    du_fn,
    outdir,
    n_runs=24,
    ps=45.0,
    dt_ps=0.001,
    update_fs=2.0,
    record_dA=0.02,
    ramp_ps=1.0,
    hold_ps=5.0,
    init_sd_A=0.30,
    k=K_SPRING,
    r_start=R_START,
    r_end=R_END,
    mass=MASS_N,
    gamma=GAMMA_PS,
    kT=KT,
    seed=42,
):
    """Run n_runs independent 1D BAOAB Langevin pulls mirroring toy_model/smd_openmm.py::cmd_pull:
    start from a wide snapshot spread (init_sd_A ~ 0.3 A, as from kr=10 equilibration), ramp the
    spring linearly to k over ramp_ps in 50 steps, hold for hold_ps at r_start without counting
    work, then pull r_start -> r_end updating r0 every update_fs fs and writing CSV files."""
    rng = np.random.default_rng(seed)

    # Wider initial spread mimicking snapshots from kr=10 kcal/mol/A^2 position restraints
    r = r_start + rng.normal(0.0, init_sd_A, size=n_runs)
    v = rng.normal(0.0, np.sqrt(ACCEL_CONV * kT / mass), size=n_runs)
    c1 = np.exp(-gamma * dt_ps)
    c2 = np.sqrt((1.0 - c1 ** 2) * ACCEL_CONV * kT / mass)

    # Same pre-pull ramp + hold as smd_openmm.py::cmd_pull (no work counted)
    n_ramp = 50
    per_ramp = max(1, int(round(ramp_ps / dt_ps / n_ramp)))
    for i in range(n_ramp):
        k_cur = k * (i + 1) / n_ramp
        r, v = _baoab_steps(r, v, du_fn, k_cur, r_start, per_ramp, dt_ps, mass, c1, c2, rng)
    r, v = _baoab_steps(r, v, du_fn, k, r_start, int(round(hold_ps / dt_ps)), dt_ps, mass, c1, c2, rng)
    post_hold_lag = float(np.max(np.abs(r - r_start)))
    assert post_hold_lag < 0.06, f"Pre-pull ramp+hold failed to equilibrate spring: max |r - r_start| = {post_hold_lag:.4f} A"

    # Same update-interval and r0 output grid logic as smd_openmm.py::cmd_pull
    chunk = max(1, int(round(update_fs / (dt_ps * 1000.0))))
    nchunks = int(round(ps / dt_ps)) // chunk
    record_every = max(1, int(round(nchunks * record_dA / abs(r_start - r_end))))

    W = np.zeros(n_runs)
    rec_r0 = []
    rec_W = []
    rec_r = []

    for c in range(nchunks):
        r0_old = r_start + (r_end - r_start) * c / nchunks
        r0_new = r_start + (r_end - r_start) * (c + 1) / nchunks
        if c % record_every == 0:
            rec_r0.append(r0_old)
            rec_W.append(W.copy())
            rec_r.append(r.copy())
        # Protocol work at fixed configuration (identical to cmd_pull)
        W += 0.5 * k * ((r - r0_new) ** 2 - (r - r0_old) ** 2)
        r, v = _baoab_steps(r, v, du_fn, k, r0_new, chunk, dt_ps, mass, c1, c2, rng)

    rec_r0.append(r_end)
    rec_W.append(W.copy())
    rec_r.append(r.copy())

    rec_r0 = np.asarray(rec_r0)
    rec_W = np.asarray(rec_W)       # npoints x n_runs
    rec_r = np.asarray(rec_r)       # npoints x n_runs

    files = []
    zeros_wat = np.zeros_like(rec_r0, dtype=int)
    for i in range(n_runs):
        path = os.path.join(outdir, f"work_{i:02d}.csv")
        rows = np.column_stack([rec_r0, rec_W[:, i], rec_r[:, i], zeros_wat])
        np.savetxt(
            path,
            rows,
            delimiter=",",
            header="r0_A,work_kcal,r_A,n_water_3p4A",
            comments="",
            fmt=["%.4f", "%.4f", "%.4f", "%d"],
        )
        files.append(path)
    return files, post_hold_lag


def run_jarzynski_cli(csv_files, out_prefix, label):
    """Run toy_model/jarzynski.py as a subprocess and return stdout."""
    script = os.path.join(THIS_DIR, "jarzynski.py")
    cmd = [sys.executable, script, *csv_files, "--out", out_prefix, "--label", label, "--T", str(T_KELVIN)]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return proc.stdout


# ------------------------------------------------------------------ tests
def test_slow_pull_recovers_barrier_profile():
    """Criterion 1: slow pulling recovers exact PMF within 0.1 kcal/mol and barrier position within 0.15 A of 4.0 A."""
    with tempfile.TemporaryDirectory() as tmp:
        files, lag0 = run_smd_ensemble(
            u_barrier, du_barrier, tmp,
            n_runs=30, ps=60.0, dt_ps=0.001, update_fs=2.0, seed=101,
        )
        stdout = run_jarzynski_cli(files, os.path.join(tmp, "prof_barrier"), "1D barrier slow")
        r0, W, water = jarzynski.load(files)
        res = jarzynski.analyse(r0, W, water, T=T_KELVIN)
        F_exact = exact_pmf(u_barrier, r0)
        U_exact = u_barrier(r0)

        max_err_pmf = float(np.max(np.abs(res["G"] - F_exact)))
        max_err_U = float(np.max(np.abs(res["G"] - U_exact)))
        ts_pos = res["ts_pos_mean"]
        ts_err = abs(ts_pos - 4.0)

        print(f"[test 1: slow pull, barrier] {len(r0)} grid pts, post-hold lag={lag0:.3f} A, "
              f"max |G - PMF|={max_err_pmf:.4f}, max |G - U|={max_err_U:.4f} kcal/mol, "
              f"barrier_found={100 * res['barrier_found']:.0f}%, "
              f"r_ts={ts_pos:.3f} +/- {res['ts_pos_sd']:.3f} A, "
              f"diss={res['dissipation']:.4f} kcal/mol")

        assert os.path.isfile(os.path.join(tmp, "prof_barrier.csv"))
        assert os.path.isfile(os.path.join(tmp, "prof_barrier.png"))
        assert "barrier position r0" in stdout
        assert "WARNING: dissipation" not in stdout
        assert max_err_pmf < 0.1, f"PMF error {max_err_pmf:.4f} >= 0.1 kcal/mol"
        assert max_err_U < 0.1, f"|G - U| error {max_err_U:.4f} >= 0.1 kcal/mol"
        assert res["barrier_found"] > 0.9, f"Expected barrier in >90% of bootstraps, got {res['barrier_found']:.2f}"
        assert ts_err < 0.15, f"Barrier position {ts_pos:.3f} A differs from 4.0 A by {ts_err:.3f} A"


def test_table_s6_positive_bound_state():
    """Table S6-like profile with dG_bound > 0 (~+0.58) and peak ~+1.15 at 4.0 A:
    verifies jarzynski.py::barrier() (bound_max=3.6) recovers barrier_found > 80% and r_ts within 0.15 A of 4.0."""
    with tempfile.TemporaryDirectory() as tmp:
        files, lag0 = run_smd_ensemble(
            u_table_s6, du_table_s6, tmp,
            n_runs=30, ps=60.0, dt_ps=0.001, update_fs=2.0, seed=151,
        )
        stdout = run_jarzynski_cli(files, os.path.join(tmp, "prof_s6"), "1D Table S6 (dG_bound > 0)")
        r0, W, water = jarzynski.load(files)
        res = jarzynski.analyse(r0, W, water, T=T_KELVIN)
        F_exact = exact_pmf(u_table_s6, r0)
        max_err_pmf = float(np.max(np.abs(res["G"] - F_exact)))
        ts_pos = res["ts_pos_mean"]
        ts_err = abs(ts_pos - 4.0)

        bnd = r0 <= 3.6
        dG_bound = float(np.min(res["G"][bnd]))
        print(f"[test 2: Table S6, dG_bound > 0] post-hold lag={lag0:.3f} A, "
              f"dG_bound={dG_bound:+.3f} kcal/mol, max |G - PMF|={max_err_pmf:.4f} kcal/mol, "
              f"barrier_found={100 * res['barrier_found']:.0f}%, "
              f"height={res['barrier_mean_found']:.3f} kcal/mol, "
              f"r_ts={ts_pos:.3f} +/- {res['ts_pos_sd']:.3f} A, "
              f"diss={res['dissipation']:.4f} kcal/mol")

        assert dG_bound > 0.3, f"Expected positive bound minimum (Table S6-like), got {dG_bound:.3f}"
        assert max_err_pmf < 0.1, f"Table S6 PMF error {max_err_pmf:.4f} >= 0.1 kcal/mol"
        assert res["barrier_found"] > 0.80, f"Expected barrier_found > 80%, got {100 * res['barrier_found']:.1f}%"
        assert ts_err < 0.15, f"Barrier position {ts_pos:.3f} A differs from 4.0 A by {ts_err:.3f} A"
        assert "bound minimum" in stdout


def test_no_bump_reports_no_barrier():
    """Criterion 2: potential without a bump yields barrier_found < 20%."""
    with tempfile.TemporaryDirectory() as tmp:
        files, lag0 = run_smd_ensemble(
            u_nobump, du_nobump, tmp,
            n_runs=30, ps=60.0, dt_ps=0.001, update_fs=2.0, seed=202,
        )
        stdout = run_jarzynski_cli(files, os.path.join(tmp, "prof_nobump"), "1D no bump")
        r0, W, water = jarzynski.load(files)
        res = jarzynski.analyse(r0, W, water, T=T_KELVIN)
        F_exact = exact_pmf(u_nobump, r0)
        max_err_pmf = float(np.max(np.abs(res["G"] - F_exact)))

        print(f"[test 3: slow pull, no bump] post-hold lag={lag0:.3f} A, "
              f"max |G - PMF|={max_err_pmf:.4f} kcal/mol, "
              f"barrier_found={100 * res['barrier_found']:.0f}%, "
              f"diss={res['dissipation']:.4f} kcal/mol")

        assert max_err_pmf < 0.1, f"No-bump PMF error {max_err_pmf:.4f} >= 0.1 kcal/mol"
        assert res["barrier_found"] < 0.20, f"False-positive barrier rate {res['barrier_found']:.2f} >= 0.20"
        assert "a barrier peak was found in" in stdout
        assert "WARNING: dissipation" not in stdout


def test_fast_pull_dissipation_exceeds_kT():
    """Criterion 3: fast pulling gives mean dissipation > kT and jarzynski.py prints the bias warning."""
    with tempfile.TemporaryDirectory() as tmp:
        # Short pull (1.5 ps, update_fs=2.0, higher friction) so dissipation exceeds kT
        files, lag0 = run_smd_ensemble(
            u_barrier, du_barrier, tmp,
            n_runs=20, ps=1.5, dt_ps=0.001, update_fs=2.0,
            ramp_ps=0.5, hold_ps=2.0, gamma=12.0, seed=303,
        )
        stdout = run_jarzynski_cli(files, os.path.join(tmp, "prof_fast"), "1D fast pull")
        r0, W, water = jarzynski.load(files)
        res = jarzynski.analyse(r0, W, water, T=T_KELVIN)

        print(f"[test 4: fast pull] post-hold lag={lag0:.3f} A, "
              f"dissipation={res['dissipation']:.3f} kcal/mol (kT={KT:.3f} kcal/mol)")
        if res["dissipation"] > KT:
            print(f"  WARNING confirmed: dissipation ({res['dissipation']:.2f} kcal/mol) > kT ({KT:.2f} kcal/mol)")

        assert res["dissipation"] > KT, f"Expected dissipation > kT ({KT:.3f}), got {res['dissipation']:.3f}"
        assert "mean dissipated work at the end" in stdout
        assert "WARNING: dissipation is above kT" in stdout


def main():
    t0 = time.time()
    test_slow_pull_recovers_barrier_profile()
    test_table_s6_positive_bound_state()
    test_no_bump_reports_no_barrier()
    test_fast_pull_dissipation_exceeds_kT()
    print(f"ALL 1D SMD TESTS PASSED in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
