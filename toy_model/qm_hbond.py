"""Quantum-chemistry reference for the gas-phase hydrogen-bond scans of `smd_openmm.py hbscan`.

Same rigid geometries as hbscan (rebuilt here from the committed system.prmtop / system.inpcrd, no OpenMM needed):
  NH3...NCCH3  ammonia moved rigidly along the tleap N...N line, N...N = d
  H2O...NCCH3  water (TIP3P geometry) on the nitrile axis, linear N...H-O, N...O = d
Counterpoise-corrected interaction energies, E_int = E_AB(AB basis) - E_A(AB basis) - E_B(AB basis), at
  DFT      wB97M-V/def2-TZVPPD (the functional/basis family of MACE-OFF's SPICE training data), every distance
  CCSD(T)  CCSD(T)/aug-cc-pVDZ + [MP2/aug-cc-pVTZ - MP2/aug-cc-pVDZ] (frozen core), first around each DFT
           minimum, then at the remaining distances
Every finished calculation is appended to --results (JSON lines); a rerun skips what is already there.

Run (pyscf >= 2.3 in the active env):
  python qm_hbond.py --selftest                      # ~1 min, tiny basis: checks pyscf, ghosts and geometry
  nohup python qm_hbond.py --threads 16 --mem-gb 40 > qm_hbond.out 2>&1 &
  python qm_hbond.py --report                        # table from the results file, at any time
"""
import argparse, json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HARTREE = 627.5094740631          # kcal/mol
DIST = [2.6, 2.8, 3.0, 3.1, 3.2, 3.3, 3.4, 3.6, 4.0, 4.5, 5.0, 6.0, 8.0, 10.0]   # hbscan defaults


# ------------------------------------------------------------------ geometry (as smd_openmm.py cmd_hbscan)
def _prmtop_sections(path):
    secs, name, fmt = {}, None, None
    for line in open(path):
        if line.startswith("%FLAG"):
            name = line.split()[1]; secs[name] = []
        elif line.startswith("%FORMAT"):
            fmt = line[line.index("(") + 1:line.index(")")]
        elif name and not line.startswith("%"):
            n, rest = fmt.split("a") if "a" in fmt else fmt.split("I") if "I" in fmt else fmt.split("E")
            w = int(rest.split(".")[0])
            s = line.rstrip("\n")
            secs[name] += [s[i:i + w].strip() for i in range(0, len(s), w) if s[i:i + w].strip()]
    return secs


def _inpcrd(path, natom):
    lines = open(path).read().splitlines()[2:]
    vals = []
    for s in lines:
        vals += [float(s[i:i + 12]) for i in range(0, len(s.rstrip()), 12)]
        if len(vals) >= 3 * natom:
            break
    return np.array(vals[:3 * natom]).reshape(natom, 3)            # Angstrom


def build_frames(build_dir, distances):
    p = _prmtop_sections(os.path.join(build_dir, "system.prmtop"))
    names, labels = p["ATOM_NAME"], p["RESIDUE_LABEL"]
    ptr = [int(v) - 1 for v in p["RESIDUE_POINTER"]] + [len(names)]
    res = {}
    for k, lab in enumerate(labels):
        if lab in ("CCN", "NH3") or (lab in ("WAT", "HOH") and "WAT" not in res):
            res["WAT" if lab == "HOH" else lab] = list(range(ptr[k], ptr[k + 1]))
    x0 = _inpcrd(os.path.join(build_dir, "system.inpcrd"), len(names))
    at = lambda r, n: next(i for i in res[r] if names[i] == n)
    nit, c2, ammN = at("CCN", "N1"), at("CCN", "C2"), at("NH3", "N1")
    el = lambda i: names[i][0]
    ccn = [(el(i), x0[i]) for i in res["CCN"]]
    out = {"NH3": [], "H2O": []}
    u = x0[ammN] - x0[nit]; d0 = np.linalg.norm(u); u /= d0
    for d in distances:
        out["NH3"].append((ccn, [(el(i), x0[i] + (d - d0) * u) for i in res["NH3"]]))
    ax = x0[nit] - x0[c2]; ax /= np.linalg.norm(ax)
    perp = np.cross(ax, [1.0, 0, 0]); perp = perp if np.linalg.norm(perp) > 0.1 else np.cross(ax, [0, 1.0, 0])
    perp /= np.linalg.norm(perp)
    th, roh = np.radians(104.52), 0.9572
    for d in distances:
        O = x0[nit] + ax * d
        out["H2O"].append((ccn, [("O", O), ("H", O - ax * roh),
                                 ("H", O + roh * (np.cos(th) * (-ax) + np.sin(th) * perp))]))
    return out


def check_frames(frames, distances):
    """Geometry sanity: the scanned distance and the water geometry."""
    for k, d in enumerate(distances):
        (a, b), (c, w) = frames["NH3"][k], frames["H2O"][k]
        nn = np.linalg.norm(b[0][1] - a[0][1])
        no = np.linalg.norm(w[0][1] - c[0][1])
        oh1, oh2 = (np.linalg.norm(w[i][1] - w[0][1]) for i in (1, 2))
        v1, v2 = w[1][1] - w[0][1], w[2][1] - w[0][1]
        hoh = np.degrees(np.arccos(v1 @ v2 / np.linalg.norm(v1) / np.linalg.norm(v2)))
        assert abs(nn - d) < 1e-6 and abs(no - d) < 1e-6, (d, nn, no)
        assert abs(oh1 - 0.9572) < 1e-6 and abs(oh2 - 0.9572) < 1e-6 and abs(hoh - 104.52) < 1e-4
    return True


# ------------------------------------------------------------------ quantum chemistry (pyscf)
def _mol(A, B, ghost_B, ghost_A, basis, mem_mb):
    from pyscf import gto
    atoms, bas = [], {}
    for frag, ghost in ((A, ghost_A), (B, ghost_B)):
        for e, x in frag:
            lab = f"GHOST-{e}" if ghost else e
            atoms.append([lab, tuple(x)])
            bas[lab] = gto.basis.load(basis, e)
    m = gto.M(atom=atoms, basis=bas, charge=0, spin=0, unit="Angstrom", verbose=0, max_memory=mem_mb)
    return m


def _ncore(frag):
    return sum(1 for e, _ in frag if e != "H")


def energies(A, B, part, method, mem_mb):
    """Energy (Hartree) of part 'AB', 'A' or 'B', always in the full dimer basis (counterpoise)."""
    from pyscf import scf, dft, mp, cc
    gA, gB = part == "B", part == "A"
    if method == "dft":
        m = _mol(A, B, gB, gA, "def2-tzvppd", mem_mb)
        mf = dft.RKS(m); mf.xc = "wb97m_v"; mf.grids.level = 4; mf.conv_tol = 1e-10
        e = mf.kernel()
        if not mf.converged:
            raise RuntimeError("SCF not converged")
        return {"e": e}
    basis = {"ccsdt_adz": "aug-cc-pvdz", "mp2_atz": "aug-cc-pvtz"}[method]
    m = _mol(A, B, gB, gA, basis, mem_mb)
    mf = scf.RHF(m); mf.conv_tol = 1e-10
    ehf = mf.kernel()
    if not mf.converged:
        raise RuntimeError("SCF not converged")
    nc = (_ncore(A) if part != "B" else 0) + (_ncore(B) if part != "A" else 0)
    pt = mp.MP2(mf, frozen=nc); emp2 = pt.kernel()[0]
    out = {"hf": ehf, "mp2": emp2}
    if method == "ccsdt_adz":
        c = cc.CCSD(mf, frozen=nc); c.conv_tol = 1e-9; c.kernel()
        if not c.converged:
            raise RuntimeError("CCSD not converged")
        out.update(ccsd=c.e_corr, t=c.ccsd_t())
    return out


def interaction(r, dimer, d, method, key):
    """Counterpoise interaction energy (kcal/mol) from stored parts, or None."""
    parts = [r.get((dimer, d, method, p)) for p in ("AB", "A", "B")]
    if any(p is None for p in parts):
        return None
    f = lambda q: q[key] if key != "ccsdt" else q["hf"] + q["ccsd"] + q["t"]
    return (f(parts[0]) - f(parts[1]) - f(parts[2])) * HARTREE


def load(path):
    r = {}
    if os.path.exists(path):
        for line in open(path):
            j = json.loads(line); r[(j["dimer"], j["d"], j["method"], j["part"])] = j["E"]
    return r


def report(r, distances):
    rows = {}
    for dimer in ("NH3", "H2O"):
        print(f"\n{dimer}...NCCH3, counterpoise-corrected interaction energy (kcal/mol); "
              f"in brackets relative to {distances[-1]:.1f} A as in hbscan")
        print(f"{'d (A)':>6} {'wB97M-V/TZVPPD':>22} {'CCSD(T)/aDZ+dMP2(aTZ)':>26}")
        dft = [interaction(r, dimer, d, "dft", "e") for d in distances]
        cc = []                                  # CCSD(T)/aDZ + [MP2/aTZ - MP2/aDZ]
        for d in distances:
            a_dz = interaction(r, dimer, d, "ccsdt_adz", "ccsdt")
            m_dz = _mp2_total(r, dimer, d, "ccsdt_adz")
            m_tz = _mp2_total(r, dimer, d, "mp2_atz")
            cc.append(None if None in (a_dz, m_dz, m_tz) else a_dz + m_tz - m_dz)
        ref = lambda v: v[-1] if v[-1] is not None else None
        for i, d in enumerate(distances):
            cells = []
            for v in (dft, cc):
                if v[i] is None:
                    cells.append("-")
                else:
                    cells.append(f"{v[i]:7.2f}" + (f" ({v[i] - ref(v):6.2f})" if ref(v) is not None else ""))
            print(f"{d:6.2f} {cells[0]:>22} {cells[1]:>26}")
        rows[dimer] = (dft, cc)
    print("\nWell depths (kcal/mol, minimum over the scan, relative to 10 A as in hbscan):")
    for lbl, k in (("wB97M-V/def2-TZVPPD", 0), ("CCSD(T) focal point", 1)):
        w = {}
        for dimer in ("NH3", "H2O"):
            v = rows[dimer][k]
            done = [x for x in v if x is not None]
            w[dimer] = (min(done) - v[-1]) if (done and v[-1] is not None) else None
        s = "  ".join(f"{dm}...N {w[dm]:6.2f}" if w[dm] is not None else f"{dm}...N    -  " for dm in w)
        ratio = f"   ratio NH3/H2O {w['NH3'] / w['H2O']:5.2f}" if None not in w.values() else ""
        print(f"  {lbl:22s} {s}{ratio}")
    print("Compare with hbscan (job 263382): FF RESP -2.86 / -4.75 (0.60), MACE-OFF23 small -3.35 / -4.94 (0.68).")


def _mp2_total(r, dimer, d, method):
    parts = [r.get((dimer, d, method, p)) for p in ("AB", "A", "B")]
    if any(p is None for p in parts):
        return None
    f = lambda q: q["hf"] + q["mp2"]
    return (f(parts[0]) - f(parts[1]) - f(parts[2])) * HARTREE


def run(frames, distances, jobs, path, mem_mb):
    r = load(path)
    for dimer, k, method in jobs:
        d = distances[k]
        A, B = frames[dimer][k]
        for part in ("AB", "A", "B"):
            if (dimer, d, method, part) in r:
                continue
            t0 = time.time()
            E = energies(A, B, part, method, mem_mb)
            r[(dimer, d, method, part)] = E
            with open(path, "a") as f:
                f.write(json.dumps(dict(dimer=dimer, d=d, method=method, part=part, E=E)) + "\n")
            print(f"  {dimer} {d:5.2f} A {method:10s} {part:2s} done in {time.time() - t0:6.0f} s", flush=True)
        v = (interaction(r, dimer, d, "dft", "e") if method == "dft" else None)
        if v is not None:
            print(f"{dimer} {d:5.2f} A  wB97M-V interaction {v:7.2f} kcal/mol", flush=True)
    return r


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--build", default=os.path.join(HERE, "build_R10_100"), help="folder with system.prmtop/.inpcrd")
    p.add_argument("--results", default="qm_hbond_results.jsonl")
    p.add_argument("--threads", type=int, default=8)
    p.add_argument("--mem-gb", dest="mem_gb", type=float, default=16)
    p.add_argument("--no-cc", dest="no_cc", action="store_true", help="DFT curves only")
    p.add_argument("--selftest", action="store_true")
    p.add_argument("--report", action="store_true")
    p.add_argument("--geometry-only", dest="geometry_only", action="store_true",
                   help="build and check the frames, write qm_hbond_frames.xyz, no pyscf")
    a = p.parse_args()

    frames = build_frames(a.build, DIST)
    check_frames(frames, DIST)
    if a.geometry_only:
        with open("qm_hbond_frames.xyz", "w") as f:
            for dimer in frames:
                for k, d in enumerate(DIST):
                    at = frames[dimer][k][0] + frames[dimer][k][1]
                    f.write(f"{len(at)}\n{dimer} d={d}\n" + "".join(f"{e} {x[0]:.6f} {x[1]:.6f} {x[2]:.6f}\n" for e, x in at))
        print(f"geometry OK for {len(DIST)} distances x 2 dimers; wrote qm_hbond_frames.xyz")
        return
    if a.report:
        report(load(a.results), DIST)
        return

    import pyscf
    from pyscf import lib
    lib.num_threads(a.threads)
    mem_mb = int(a.mem_gb * 1000)
    print(f"pyscf {pyscf.__version__}, {lib.num_threads()} threads, {a.mem_gb:g} GB; geometry checked", flush=True)

    if a.selftest:
        from pyscf import dft
        A, B = frames["NH3"][DIST.index(3.2)]
        mf = dft.RKS(_mol(A, B, True, False, "sto-3g", mem_mb)); mf.xc = "wb97m_v"
        e = mf.kernel()
        try:
            nlc = bool(dft.libxc.is_nlc(mf.xc))
        except AttributeError:
            nlc = "unknown (old pyscf?)"
        print(f"wB97M-V/STO-3G acetonitrile with ghost NH3: {e:.6f} Eh, converged {mf.converged}; "
              f"VV10 non-local part on: {nlc}")
        assert mf.converged
        from pyscf import scf
        e_own = scf.RHF(_mol(A, [], False, False, "sto-3g", mem_mb)).kernel()
        e_cp = scf.RHF(_mol(A, B, True, False, "sto-3g", mem_mb)).kernel()
        print(f"acetonitrile HF/STO-3G own basis {e_own:.6f}, with ghost NH3 basis {e_cp:.6f} (must be lower or equal)")
        assert e_cp <= e_own + 1e-8
        r = {}
        for d in (3.2, 10.0):
            A, B = frames["NH3"][DIST.index(d)]
            for part in ("AB", "A", "B"):
                from pyscf import mp, cc
                m = _mol(A, B, part == "B", part == "A", "sto-3g", mem_mb)
                mf = scf.RHF(m); mf.kernel()
                nc = (_ncore(A) if part != "B" else 0) + (_ncore(B) if part != "A" else 0)
                c = cc.CCSD(mf, frozen=nc); c.kernel()
                r[(d, part)] = mf.e_tot + c.e_corr + c.ccsd_t()
            print(f"NH3...NCCH3 at {d:4.1f} A: CCSD(T)/STO-3G CP interaction "
                  f"{(r[(d, 'AB')] - r[(d, 'A')] - r[(d, 'B')]) * HARTREE:7.2f} kcal/mol")
        e10 = (r[(10.0, 'AB')] - r[(10.0, 'A')] - r[(10.0, 'B')]) * HARTREE
        assert abs(e10) < 0.5, "interaction at 10 A should be close to zero"
        print("SELFTEST PASSED (STO-3G numbers are not meaningful, only the machinery is checked)")
        return

    nd = len(DIST)
    jobs = [(dm, k, "dft") for dm in ("NH3", "H2O") for k in range(nd)]
    t0 = time.time()
    print("phase 1: wB97M-V/def2-TZVPPD curves", flush=True)
    r = run(frames, DIST, jobs, a.results, mem_mb)
    report(r, DIST)
    if a.no_cc:
        return
    first = []
    for dm in ("NH3", "H2O"):
        v = [interaction(r, dm, d, "dft", "e") for d in DIST]
        kmin = int(np.argmin(v))
        first += [(dm, k) for k in (kmin - 1, kmin, kmin + 1) if 0 <= k < nd] + [(dm, nd - 1)]
    rest = [(dm, k) for dm in ("NH3", "H2O") for k in range(nd) if (dm, k) not in first]
    for phase, pts in (("phase 2: CCSD(T) around the DFT minima (and 10 A)", first),
                       ("phase 3: CCSD(T) at the remaining distances", rest)):
        print(phase, flush=True)
        r = run(frames, DIST, [(dm, k, m) for dm, k in pts for m in ("ccsdt_adz", "mp2_atz")], a.results, mem_mb)
        report(r, DIST)
    print(f"all done in {(time.time() - t0) / 3600:.1f} h")


if __name__ == "__main__":
    sys.exit(main())
