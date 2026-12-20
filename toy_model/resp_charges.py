"""RESP charges for acetonitrile (CCN), ammonia (NH3) and all-atom methane (CH4), the paper's charge model
(Schmidtke et al. 2011 SI: RESP), to replace our AM1-BCC charges (issue #29).

Standard Amber RESP recipe:
  1. optimise each molecule at HF/6-31G* (pyscf + geomeTRIC),
  2. electrostatic potential on Merz-Kollman shells (1.4, 1.6, 1.8, 2.0 x vdW radius),
  3. two-stage RESP fit with AmberTools `resp` (qwt 0.0005, then 0.001 for the methyl group).

Needs, in ONE conda env: AmberTools (`resp` on PATH) and
    python -m pip install pyscf geometric --only-binary=:all:
Run:  python resp_charges.py            (about a minute on a laptop CPU)
Test without pyscf:  python resp_charges.py --selftest   (fits ESP of known point charges)
Atom order matches the prmtop residues CCN (N1 C2 C3 H4 H5 H6), NH3 (N1 H2 H3 H4) and the all-atom
methane template of build_system.sh METHANE=aa (C1 H1 H2 H3 H4). The SI (p. S14) fitted RESP for methane
too, which only makes sense if their methane had hydrogens (docs/paper_protocol_notes.md).
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
import numpy as np

BOHR = 0.52917721092           # Angstrom per bohr
MK_RADII = {1: 1.20, 6: 1.50, 7: 1.50, 8: 1.40}   # Merz-Kollman radii (Angstrom)
AM1BCC = {"CCN": [-0.376, 0.209, -0.045, 0.071, 0.071, 0.071],   # read from our prmtop
          "NH3": [-1.010, 0.337, 0.337, 0.337],
          "CH4": [-0.1088, 0.0267, 0.0267, 0.0267, 0.0267]}               # antechamber -c bcc, 2026-12-16

# starting geometries (Angstrom); the HF/6-31G* optimisation refines them
MOLS = {
    "CCN": {"names": ["N1", "C2", "C3", "H4", "H5", "H6"], "Z": [7, 6, 6, 1, 1, 1],
            "xyz": [[0, 0, 2.615], [0, 0, 1.458], [0, 0, 0],
                    [1.028, 0, -0.363], [-0.514, 0.890, -0.363], [-0.514, -0.890, -0.363]],
            # stage 1: all free; stage 2: refit methyl C + equivalent H, freeze N1, C2
            "stage1": [0, 0, 0, 0, 0, 0], "stage2": [-1, -1, 0, 0, 4, 4]},
    "NH3": {"names": ["N1", "H2", "H3", "H4"], "Z": [7, 1, 1, 1],
            "xyz": [[0, 0, 0.116], [0.939, 0, -0.271], [-0.470, 0.813, -0.271],
                    [-0.470, -0.813, -0.271]],
            # no methyl group: one stage, the three H equivalent
            "stage1": [0, 0, 2, 2], "stage2": None},
    "CH4": {"names": ["C1", "H1", "H2", "H3", "H4"], "Z": [6, 1, 1, 1, 1],
            "xyz": [[0, 0, 0], [0.629, 0.629, 0.629], [-0.629, -0.629, 0.629],
                    [-0.629, 0.629, -0.629], [0.629, -0.629, -0.629]],
            # stage 1: all free; stage 2: the whole molecule is a methyl-type group, refit with equivalent H
            "stage1": [0, 0, 0, 0, 0], "stage2": [0, 0, 2, 2, 2]},
}


def mk_points(Z, xyz, density=6.0, scales=(1.4, 1.6, 1.8, 2.0)):
    """Merz-Kollman shells (Angstrom), points inside any scaled sphere removed."""
    xyz = np.asarray(xyz, float)
    radii = np.array([MK_RADII[z] for z in Z])
    pts = []
    for s in scales:
        for a in range(len(Z)):
            R = s * radii[a]
            n = max(int(4 * np.pi * R * R * density), 10)
            k = np.arange(n) + 0.5                      # Fibonacci sphere
            phi, th = np.arccos(1 - 2 * k / n), np.pi * (1 + 5 ** 0.5) * k
            p = xyz[a] + R * np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
            d = np.linalg.norm(p[:, None, :] - xyz[None, :, :], axis=2)
            pts.append(p[(d >= s * radii[None, :] - 1e-6).all(axis=1)])
    return np.vstack(pts)


def write_esp(path, xyz_A, pts_A, pot_au):
    with open(path, "w") as f:
        f.write(f"{len(xyz_A):5d}{len(pts_A):5d}\n")
        for x in np.asarray(xyz_A) / BOHR:
            f.write(" " * 17 + "".join(f"{v:16.7E}" for v in x) + "\n")
        for v, p in zip(pot_au, np.asarray(pts_A) / BOHR):
            f.write(" " + f"{v:16.7E}" + "".join(f"{c:16.7E}" for c in p) + "\n")


def write_respin(path, name, Z, ivary, qwt, stage2):
    cntrl = f"nmol=1, ihfree=1, ioutopt=1, qwt={qwt}" + (", iqopt=2" if stage2 else "")
    with open(path, "w") as f:
        f.write(f"{name} RESP\n &cntrl\n  {cntrl},\n &end\n    1.0\n{name}\n")
        f.write(f"{0:5d}{len(Z):5d}\n")
        for z, v in zip(Z, ivary):
            f.write(f"{z:5d}{v:5d}\n")
        f.write("\n")


def read_qout(path, n):
    vals = []
    for line in open(path):
        vals += [float(line[i:i + 10]) for i in range(0, len(line.rstrip("\n")), 10)
                 if line[i:i + 10].strip()]
    return vals[:n]


def fit_resp(name, mol, xyz, pts, pot, work):
    resp = shutil.which("resp")
    if not resp:
        sys.exit("`resp` not found: activate the conda env that has AmberTools")
    esp = os.path.join(work, f"{name}.esp")
    write_esp(esp, xyz, pts, pot)
    run = lambda *a: subprocess.run([resp, "-O", *a], cwd=work, check=True,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    write_respin(os.path.join(work, "in1"), name, mol["Z"], mol["stage1"], 0.0005, False)
    run("-i", "in1", "-o", "out1", "-e", esp, "-t", "q1")
    if mol["stage2"] is None:
        return read_qout(os.path.join(work, "q1"), len(mol["Z"]))
    write_respin(os.path.join(work, "in2"), name, mol["Z"], mol["stage2"], 0.001, True)
    run("-i", "in2", "-o", "out2", "-e", esp, "-q", "q1", "-t", "q2")
    return read_qout(os.path.join(work, "q2"), len(mol["Z"]))


def esp_pyscf(mol_def):
    from pyscf import gto, scf, df
    from pyscf.geomopt.geometric_solver import optimize
    atoms = [(n[0], c) for n, c in zip(mol_def["names"], mol_def["xyz"])]
    m = gto.M(atom=atoms, basis="6-31g*", unit="Angstrom", verbose=0)
    m = optimize(scf.RHF(m), maxsteps=100)
    mf = scf.RHF(m).run()
    xyz = m.atom_coords() * BOHR                                   # Angstrom
    pts = mk_points(mol_def["Z"], xyz)
    pb = pts / BOHR
    dm = mf.make_rdm1()
    ints = df.incore.aux_e2(m, gto.fakemol_for_charges(pb))          # (nao, nao, npts)
    pot = -np.einsum("ijp,ij->p", ints, dm)
    for Zc, R in zip(m.atom_charges(), m.atom_coords()):
        pot += Zc / np.linalg.norm(pb - R, axis=1)
    dip = np.linalg.norm(mf.dip_moment(verbose=0))
    return xyz, pts, pot, mf.e_tot, dip


def esp_point_charges(xyz, pts, q):
    d = np.linalg.norm(pts[:, None, :] - np.asarray(xyz)[None, :, :], axis=2) / BOHR
    return (np.asarray(q)[None, :] / d).sum(axis=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true",
                    help="no pyscf: fit the ESP of the AM1-BCC point charges; must return them")
    ap.add_argument("--out", default="resp_charges.json")
    a = ap.parse_args()
    res = {}
    with tempfile.TemporaryDirectory() as work:
        for name, mol in MOLS.items():
            if a.selftest:
                xyz = np.array(mol["xyz"], float)
                pts = mk_points(mol["Z"], xyz)
                pot = esp_point_charges(xyz, pts, AM1BCC[name])
                info = "selftest (ESP of the AM1-BCC point charges)"
            else:
                xyz, pts, pot, e, dip = esp_pyscf(mol)
                info = f"HF/6-31G* E = {e:.6f} Eh, dipole {dip:.2f} D"
            q = fit_resp(name, mol, xyz, pts, pot, work)
            res[name] = dict(zip(mol["names"], [round(v, 4) for v in q]))
            print(f"\n{name}: {info}; {len(pts)} ESP points; total charge {sum(q):+.4f}")
            print(f"  {'atom':5s} {'AM1-BCC (now)':>14s} {'RESP':>8s}")
            for n, old, new in zip(mol["names"], AM1BCC[name], q):
                print(f"  {n:5s} {old:14.3f} {new:8.3f}")
    if not a.selftest:
        json.dump(res, open(a.out, "w"), indent=1)
        print(f"\nwrote {a.out}")


if __name__ == "__main__":
    main()
