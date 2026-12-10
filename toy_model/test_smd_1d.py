"""Independent 1D numerical test of the SMD work bookkeeping (smd_openmm.py::cmd_pull)
and Jarzynski free-energy analysis (jarzynski.py).

Uses only numpy, scipy and matplotlib (no OpenMM). Runs a 1D BAOAB Langevin particle
at T = 300 K (kT = 0.596 kcal/mol) pulled by a stiff harmonic spring
0.5 * k * (r - r0)^2 (k = 5000 kcal/mol/A^2) from r0 = 7.0 A to 2.5 A, using the
same chunked spring-centre protocol work and r0 output grid logic as cmd_pull.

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


_TRAPEZOID = getattr(np, "trapezoid", getattr(np, "trapz", None))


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
def run_smd_ensemble(
    u_fn,
    du_fn,
    outdir,
    n_runs=20,
    ps=60.0,
    dt_ps=0.001,
    chunk=5,
    record_dA=0.02,
    k=K_SPRING,
    r_start=R_START,
    r_end=R_END,
    mass=MASS_N,
    gamma=GAMMA_PS,
    kT=KT,
    seed=42,
):
    """Run n_runs independent 1D BAOAB Langevin pulls using the exact work bookkeeping
    and r0 grid logic of toy_model/smd_openmm.py::cmd_pull, and write CSV files.

    Note: chunk=5 (5 fs at dt=1 fs) is used instead of cmd_pull's current default 100
    because jumping a k=5000 spring only once every 50-100 fs (>3 spring periods) injects
    large artificial discretization dissipation (filed separately in issue #5).
    """
    rng = np.random.default_rng(seed)

    # Exact initial canonical sampling from H(r; r_start) = U(r) + 0.5*k*(r - r_start)^2
    # via importance resampling around r_start (stiff spring -> ~100% acceptance efficiency).
    sigma = np.sqrt(kT / k)
    r = np.empty(n_runs)
    n_acc = 0
    while n_acc < n_runs:
        cand = r_start + rng.normal(0.0, sigma, size=n_runs * 4)
        u_vals = u_fn(cand)
        u_min = u_vals.min()
        accept = rng.random(size=cand.size) < np.exp(-(u_vals - u_min) / kT)
        good = cand[accept]
        take = min(n_runs - n_acc, good.size)
        r[n_acc:n_acc + take] = good[:take]
        n_acc += take

    v = rng.normal(0.0, np.sqrt(ACCEL_CONV * kT / mass), size=n_runs)
    c1 = np.exp(-gamma * dt_ps)
    c2 = np.sqrt((1.0 - c1 ** 2) * ACCEL_CONV * kT / mass)

    # Same grid logic as smd_openmm.py::cmd_pull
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
        # Protocol work at fixed configuration (identical to cmd_pull L436)
        W += 0.5 * k * ((r - r0_new) ** 2 - (r - r0_old) ** 2)
        for _ in range(chunk):
            a = -ACCEL_CONV * (du_fn(r) + k * (r - r0_new)) / mass
            v += 0.5 * dt_ps * a
            r += 0.5 * dt_ps * v
            v = c1 * v + c2 * rng.normal(size=n_runs)
            r += 0.5 * dt_ps * v
            a = -ACCEL_CONV * (du_fn(r) + k * (r - r0_new)) / mass
            v += 0.5 * dt_ps * a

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
    return files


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
        files = run_smd_ensemble(
            u_barrier, du_barrier, tmp,
            n_runs=30, ps=60.0, dt_ps=0.001, chunk=5, seed=101,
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

        print(f"[test 1: slow pull, barrier] {len(r0)} grid points, "
              f"max |G - PMF_exact| = {max_err_pmf:.4f} kcal/mol, "
              f"max |G - U| = {max_err_U:.4f} kcal/mol, "
              f"barrier_found = {100 * res['barrier_found']:.0f}%, "
              f"r_ts = {ts_pos:.3f} +/- {res['ts_pos_sd']:.3f} A, "
              f"dissipation = {res['dissipation']:.4f} kcal/mol")

        assert os.path.isfile(os.path.join(tmp, "prof_barrier.csv"))
        assert os.path.isfile(os.path.join(tmp, "prof_barrier.png"))
        assert "barrier position r0" in stdout
        assert max_err_pmf < 0.1, f"PMF error {max_err_pmf:.4f} >= 0.1 kcal/mol"
        assert max_err_U < 0.1, f"|G - U| error {max_err_U:.4f} >= 0.1 kcal/mol"
        assert res["barrier_found"] > 0.9, f"Expected barrier in >90% of bootstraps, got {res['barrier_found']:.2f}"
        assert ts_err < 0.15, f"Barrier position {ts_pos:.3f} A differs from 4.0 A by {ts_err:.3f} A"


def test_no_bump_reports_no_barrier():
    """Criterion 2: potential without a bump yields barrier_found < 20%."""
    with tempfile.TemporaryDirectory() as tmp:
        files = run_smd_ensemble(
            u_nobump, du_nobump, tmp,
            n_runs=30, ps=60.0, dt_ps=0.001, chunk=5, seed=202,
        )
        stdout = run_jarzynski_cli(files, os.path.join(tmp, "prof_nobump"), "1D no bump")
        r0, W, water = jarzynski.load(files)
        res = jarzynski.analyse(r0, W, water, T=T_KELVIN)
        F_exact = exact_pmf(u_nobump, r0)
        max_err_pmf = float(np.max(np.abs(res["G"] - F_exact)))

        print(f"[test 2: slow pull, no bump] max |G - PMF_exact| = {max_err_pmf:.4f} kcal/mol, "
              f"barrier_found = {100 * res['barrier_found']:.0f}%, "
              f"dissipation = {res['dissipation']:.4f} kcal/mol")

        assert max_err_pmf < 0.1, f"No-bump PMF error {max_err_pmf:.4f} >= 0.1 kcal/mol"
        assert res["barrier_found"] < 0.20, f"False-positive barrier rate {res['barrier_found']:.2f} >= 0.20"
        assert "a barrier peak was found in" in stdout


def test_fast_pull_dissipation_exceeds_kT():
    """Criterion 3: fast pulling gives mean dissipation > kT and jarzynski.py prints the bias warning."""
    with tempfile.TemporaryDirectory() as tmp:
        # High friction + short pull (1.5 ps, chunk=1) so dissipation comes purely from fast
        # viscous pulling rather than chunk discretization.
        files = run_smd_ensemble(
            u_barrier, du_barrier, tmp,
            n_runs=20, ps=1.5, dt_ps=0.001, chunk=1, gamma=12.0, seed=303,
        )
        stdout = run_jarzynski_cli(files, os.path.join(tmp, "prof_fast"), "1D fast pull")
        r0, W, water = jarzynski.load(files)
        res = jarzynski.analyse(r0, W, water, T=T_KELVIN)

        print(f"[test 3: fast pull] dissipation = {res['dissipation']:.3f} kcal/mol "
              f"(kT = {KT:.3f} kcal/mol)")
        if res["dissipation"] > KT:
            print(f"  WARNING confirmed: dissipation ({res['dissipation']:.2f} kcal/mol) > kT ({KT:.2f} kcal/mol)")

        assert res["dissipation"] > KT, f"Expected dissipation > kT ({KT:.3f}), got {res['dissipation']:.3f}"
        assert "mean dissipated work at the end" in stdout
        assert "Jarzynski estimate is biased" in stdout


def main():
    t0 = time.time()
    test_slow_pull_recovers_barrier_profile()
    test_no_bump_reports_no_barrier()
    test_fast_pull_dissipation_exceeds_kT()
    print(f"ALL 1D SMD TESTS PASSED in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
