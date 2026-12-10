"""Step 2: put real molecules on a cap made by cap_builder.py and write a PDB file.

    python3 place_molecules.py --r 10 --seed 0 --offset 0 --out system_R10_100.pdb

Methane is a single united atom ("C1") by default, as in the paper's printed coordinates.
Explicit-hydrogen methane (--methane explicit) clashes: neighbours are only ~3 A apart.

Needs only numpy and cap_builder.py. Geometries are ideal textbook values, so run a
minimisation before any simulation (the relaxation step does this).
"""
import argparse
import numpy as np
from cap_builder import build_cap

def perpendicular_pair(a):
    """Two unit vectors that are perpendicular to a and to each other."""
    helper = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = np.cross(a, helper); e1 /= np.linalg.norm(e1)
    e2 = np.cross(a, e1)
    return e1, e2

def methane(center, rng):
    """C at `center`, four H in a tetrahedron (C-H 1.09 A), random orientation."""
    t = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)))      # random rotation
    if np.linalg.det(q) < 0: q[:, 0] *= -1
    return [("C", center)] + [("H", center + 1.09 * (q @ v)) for v in t]

def methane_united(center):
    """One-site methane (a single Lennard-Jones sphere), as in the paper's SI coordinates."""
    return [("C", center)]

def acetonitrile(n_pos, a):
    """N at n_pos, chain runs away from the probe. a = unit vector pointing to the probe."""
    c1 = n_pos - 1.16 * a                              # nitrile carbon (C#N 1.16 A)
    c2 = c1 - 1.46 * a                                 # methyl carbon (C-C 1.46 A)
    e1, e2 = perpendicular_pair(a)
    theta = np.radians(109.5)                          # H-C-C angle
    atoms = [("N", n_pos), ("C", c1), ("C", c2)]
    for phi in np.radians([0, 120, 240]):
        d = np.cos(theta) * a + np.sin(theta) * (np.cos(phi) * e1 + np.sin(phi) * e2)
        atoms.append(("H", c2 + 1.09 * d))
    return atoms

def ammonia(n_pos, a):
    """N at n_pos; one N-H points back at the nitrile N (a hydrogen bond start)."""
    e1, e2 = perpendicular_pair(a)
    atoms = [("N", n_pos), ("H", n_pos - 1.01 * a)]
    cos_hh = np.cos(np.radians(106.7))
    for phi in np.radians([120, 240]):
        d = -cos_hh * a + np.sqrt(1 - cos_hh**2) * (np.cos(phi) * e1 + np.sin(phi) * e2)
        atoms.append(("H", n_pos + 1.01 * d))
    return atoms

def write_pdb(path, molecules):
    """molecules = list of (resname, atoms). One residue per molecule."""
    lines, serial = [], 1
    for resid, (resname, atoms) in enumerate(molecules, start=1):
        for k, (el, xyz) in enumerate(atoms, start=1):
            name = f"{el}{k}"
            lines.append("ATOM  %5d %-4s %3s A%4d    %8.3f%8.3f%8.3f  1.00  0.00          %2s" %
                         (serial, name, resname, resid, *xyz, el))
            serial += 1
    lines.append("END")
    open(path, "w").write("\n".join(lines) + "\n")

def min_contact(molecules):
    """Smallest distance between atoms of different molecules (clash check)."""
    best = 99.0
    for i, (_, A) in enumerate(molecules):
        for j, (_, B) in enumerate(molecules):
            if j <= i: continue
            a_xyz = np.array([x for _, x in A]); b_xyz = np.array([x for _, x in B])
            d = np.linalg.norm(a_xyz[:, None] - b_xyz[None], axis=-1).min()
            best = min(best, d)
    return best

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--r", type=float, default=10)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--methane", choices=["united", "explicit"], default="united")
    ap.add_argument("--out", default="system.pdb")
    args = ap.parse_args()
    methanes, central, probe, axis = build_cap(r=args.r, seed=args.seed, offset=args.offset)
    rng = np.random.default_rng(args.seed)
    make = methane_united if args.methane == "united" else (lambda p: methane(p, rng))
    mols = [("CH4", make(p)) for p in methanes]
    mols.append(("CCN", acetonitrile(central, axis)))
    mols.append(("NH3", ammonia(probe, axis)))
    write_pdb(args.out, mols)
    natoms = sum(len(a) for _, a in mols)
    print(f"{len(methanes)} methanes, 1 acetonitrile, 1 ammonia, {natoms} atoms -> {args.out}")
    print(f"closest contact between different molecules: {min_contact(mols):.2f} A")
    print(f"N...N (acetonitrile N to ammonia N): {np.linalg.norm(probe - central):.2f} A")
