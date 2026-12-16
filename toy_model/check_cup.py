"""How much did the methane cup deform during equilibration? (issue #29)

Compares every snapshot in build_*/eq_*/ with the built geometry (system.inpcrd), using distances that do not
depend on where the system sits in the box:
  nn    mean nearest-neighbour CH4-CH4 distance (built cup: about 3.0 A)
  in6   mean distance from the nitrile N to its 6 nearest CH4 (the bottom of the pocket)
  dr    mean CH4 displacement after superposing the cup on the built one (rigid fit)

Run from toy_model/:  python check_cup.py            (seconds; fine on the login node)
"""
import glob, os, sys
import numpy as np
import openmm.app as app
from openmm import unit


def cup_stats(x, cap, n1):
    c = x[cap]
    d = np.linalg.norm(c[:, None] - c[None], axis=-1); np.fill_diagonal(d, np.inf)
    nn = d.min(axis=1).mean()
    in6 = np.sort(np.linalg.norm(c - x[n1], axis=1))[:6].mean()
    return nn, in6


def kabsch_rmsd(a, b):
    a0, b0 = a - a.mean(0), b - b.mean(0)
    u, s, vt = np.linalg.svd(a0.T @ b0)
    dd = np.sign(np.linalg.det(u @ vt))
    r = u @ np.diag([1, 1, dd]) @ vt
    return np.linalg.norm(a0 @ r - b0, axis=1).mean()


def main():
    for build in sorted(glob.glob("build_R*")):
        if not os.path.exists(os.path.join(build, "system.prmtop")):
            continue
        prm = app.AmberPrmtopFile(os.path.join(build, "system.prmtop"))
        ref = np.array(app.AmberInpcrdFile(os.path.join(build, "system.inpcrd")).positions.value_in_unit(unit.angstrom))
        cap = [a.index for a in prm.topology.atoms() if a.residue.name == "CH4" and a.name[0] == "C"]  # carbons (all-atom cup too)
        n1 = [a.index for a in prm.topology.atoms() if a.residue.name == "CCN" and a.name == "N1"][0]
        nn0, in0 = cup_stats(ref, cap, n1)
        print(f"\n{build}: built cup  nn {nn0:.2f} A   in6 {in0:.2f} A")
        for eq in sorted(glob.glob(os.path.join(build, "eq_*"))):
            rows = []
            for f in sorted(glob.glob(os.path.join(eq, "snap_*.npz"))):
                x = np.load(f)["pos"] * 10.0
                nn, in6 = cup_stats(x, cap, n1)
                rows.append((nn, in6, kabsch_rmsd(x[cap], ref[cap])))
            if rows:
                r = np.array(rows)
                print(f"  {os.path.basename(eq):12s} {len(r):2d} snapshots   nn {r[:,0].mean():.2f} "
                      f"(max {r[:,0].max():.2f})   in6 {r[:,1].mean():.2f} (max {r[:,1].max():.2f})   "
                      f"dr {r[:,2].mean():.2f} (max {r[:,2].max():.2f}) A")


if __name__ == "__main__":
    sys.exit(main())
