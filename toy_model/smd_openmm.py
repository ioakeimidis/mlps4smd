"""Steered MD of the acetonitrile / NH3 methane-cup model (Schmidtke et al. 2011, SI pp. S14-S16),
with an optional machine-learned potential (openmm-ml) for part of the system.

The force field is the Amber one in system.prmtop (made by build_system.sh: GAFF + AM1-BCC, TIP3P,
one-site methane). The --ml option chooses what the ML potential computes:
  none    : nothing, plain force field (the baseline)
  solute  : acetonitrile + ammonia (the H-bond itself); everything else, including all water, stays classical
  all     : everything except the methane cup (acetonitrile, ammonia and ALL water); the cup stays a
            classical, uncharged Lennard-Jones sphere interacting with the rest by LJ only
Run the same --ml and --model in every stage of one system: equil, then pull.

Stages (see README_mlmm.md for the order and the exact commands):
  check : versions, platforms, energies and speed for each --ml mode   (run this first, on the GPU node)
  scan  : gas-phase NH3...acetonitrile energy along the N...N line, force field vs ML (cheap, CPU is fine)
  equil : minimise, heat 200->250 K (NVT) and 250->300 K (NPT) with the force field, then switch to the
          chosen Hamiltonian and run production (C and N restrained), saving snapshots
  pull  : one steered pull of the ammonia N towards the nitrile N from one snapshot; writes work vs r0

Add --quick to equil or pull for a short smoke test that prints ns/day.
Vacuum: a prmtop without a box (make_vacuum_build.sh: the same cup and solute, no water) runs without periodic
boundaries, cut-off or barostat; everything else, including the restraints and the pull protocol, is unchanged.
NOT YET RUN on a real OpenMM / openmm-ml install. Differences from the paper are in README_mlmm.md.
"""
import argparse, os, sys, time
import numpy as np
import openmm as mm
import openmm.app as app
from openmm import unit


def _torchani_compat():
    """NNPOps 0.6 (imported by openmm-ml's MACE and ANI potentials) needs torchani.models.BuiltinModel at import
    time, only as a type annotation of OptimizedTorchANI.__init__. torchani >= 2.7 (required by emle-engine in env
    openmmml-emle) no longer has it. Give it a stand-in so NNPOps imports; MACE uses only NNPOps' neighbour list.
    No-op with torchani 2.2.x (env openmmml-mace) or without torchani. Do not use --model ani2x in openmmml-emle."""
    try:
        import torchani.models as _tm
    except ImportError:
        return
    if not hasattr(_tm, "BuiltinModel"):
        import torch
        _tm.BuiltinModel = torch.nn.Module


_torchani_compat()

K_PER_KCAL_A2 = 418.4        # kJ/mol/nm^2 per (kcal/mol/A^2)
# Position restraints are 0.5*k*dr^2 here; Amber's restraint_wt W means W*dr^2, i.e. k = 2W.
# Paper (SI p. S16): W = 100 for the minimisation, W = 10 for heating and production.
KR_MIN, KR_MD = 200.0, 20.0  # kcal/mol/A^2 in the 0.5*k convention (issue #29: was 100 and 10, half the paper's)
# One-site methane LJ (Rmin/2 in A, epsilon in kcal/mol). The SI says vdW parameters came from manually assigned
# Amber atom types; for a methane carbon that is CT (= GAFF c3). The TraPPE-like values in the prmtop push the
# 3.0 A cup apart (+244 kcal/mol cup-cup LJ, ~0.6 A outward under the production restraint; issue #29).
# "prmtop": keep the prmtop's own methane parameters; required for the all-atom methane cup
# (build_system.sh METHANE=aa: CH4 with hydrogens, GAFF c3/hc = Amber99 CT/HC, as the SI suggests).
CUP_LJ = {"ct": (1.9080, 0.1094), "trappe": (2.0934, 0.2941), "prmtop": None}
# Solute partial charges (e). am1bcc: keep the prmtop's (antechamber AM1-BCC). resp: HF/6-31G* two-stage RESP
# from resp_charges.py (2026-12-13, the paper's charge model; issue #29), rounded to 3 decimals with the
# rounding residue (0.001 e) put on C3 / N1 so each molecule stays neutral.
# "prmtop": keep the prmtop charges (same as am1bcc for the old builds; use it for builds whose prmtop already
# carries RESP charges, build_system.sh RESP_JSON=...).
CHARGES = {"am1bcc": None, "prmtop": None,
           "resp": {"CCN": {"N1": -0.511, "C2": 0.449, "C3": -0.412, "H4": 0.158, "H5": 0.158, "H6": 0.158},
                    "NH3": {"N1": -1.101, "H2": 0.367, "H3": 0.367, "H4": 0.367}}}
KJ_PER_KCAL = 4.184
DEFAULT_DT_FS = {"none": 1.0, "solute": 1.0, "all": 0.5}   # pulls; ML water is flexible -> 0.5 fs


# ------------------------------------------------------------------ building blocks
def make_platform(a):
    if a.platform == "CPU":
        return mm.Platform.getPlatformByName("CPU"), {"Threads": str(a.threads)}
    if a.platform == "CUDA":
        return mm.Platform.getPlatformByName("CUDA"), {"Precision": "mixed"}
    if a.platform == "OpenCL":
        return mm.Platform.getPlatformByName("OpenCL"), {"Precision": "mixed"}
    return mm.Platform.getPlatformByName(a.platform), {}


def build_mm_system(prmtop_file, cutoff_A=8.0, nonbonded=app.PME):
    top = app.AmberPrmtopFile(prmtop_file)
    if top.topology.getPeriodicBoxVectors() is None:
        nonbonded = app.NoCutoff                 # vacuum build (make_vacuum_build.sh): no box, no PME
    if nonbonded == app.NoCutoff:
        # otherwise MACE/ANI see the prmtop box in the topology and run periodic anyway
        top.topology.setPeriodicBoxVectors(None)
    kw = dict(nonbondedMethod=nonbonded, constraints=app.HBonds, rigidWater=True)
    if nonbonded != app.NoCutoff:
        kw["nonbondedCutoff"] = cutoff_A * unit.angstrom
    return top, top.createSystem(**kw)


def classify(topology):
    """Atom indices by residue name. Uses residue and atom NAMES, not elements
    (the one-site methane has no proper element in the prmtop)."""
    d = dict(cap=[], cap_all=[], ccn=[], nh3=[], heavy_dry=[], water=[], water_O=[], nitN=None, ammN=None)
    for res in topology.residues():
        for at in res.atoms():
            if res.name in ("WAT", "HOH"):
                d["water"].append(at.index)
                if at.name.startswith("O"):
                    d["water_O"].append(at.index)
                continue
            if res.name == "CH4":
                # "cap" = methane carbons (restraints, geometry checks); "cap_all" adds the hydrogens of an
                # all-atom methane. For the one-site methane both are the same list.
                d["cap_all"].append(at.index)
                if at.name[0] == "C":
                    d["cap"].append(at.index); d["heavy_dry"].append(at.index)
            elif res.name == "CCN":
                d["ccn"].append(at.index)
                if at.name[0] in "CN": d["heavy_dry"].append(at.index)
                if at.name == "N1": d["nitN"] = at.index
            elif res.name == "NH3":
                d["nh3"].append(at.index)
                if at.name[0] in "CN": d["heavy_dry"].append(at.index)
                if at.name == "N1": d["ammN"] = at.index
            else:
                raise ValueError(f"unexpected residue {res.name} in the topology")
    assert d["cap"] and d["nitN"] is not None and d["ammN"] is not None, \
        "Could not find residues CH4 / CCN / NH3 with atom N1 in the topology"
    d["ml_solute"] = d["ccn"] + d["nh3"]
    d["ml_all"] = sorted(set(range(topology.getNumAtoms())) - set(d["cap_all"]))
    d["aa_cup"] = len(d["cap_all"]) > len(d["cap"])
    return d


def ml_kwargs(model, precision):
    return {"precision": precision} if model.startswith("mace") and precision else {}


def _create_mixed(potential, topology, system, atoms, kw):
    try:
        return potential.createMixedSystem(topology, system, atoms, **kw)
    except ValueError as e:                     # newer openmm-ml asks this for periodic systems
        if "mlLongRange" not in str(e):
            raise
        return potential.createMixedSystem(topology, system, atoms, mlLongRange=False, **kw)


def _add_molecule_bonds(system, topology, atoms):
    """Zero-strength bonds inside the ML region, so the barostat still scales whole molecules
    (openmm-ml removes the bonded terms there). They add no energy and no force."""
    s = set(atoms)
    hb = mm.HarmonicBondForce()
    for b in topology.bonds():
        i, j = b[0].index, b[1].index
        if i in s and j in s:
            hb.addBond(i, j, 0.1, 0.0)
    if hb.getNumBonds():
        system.addForce(hb)


def _cup_lj_force(mm_system, cap, others, cutoff_nm):
    """Lennard-Jones between the cup and every other atom (and cup-cup), with the NonbondedForce parameters
    (already set by set_cup_lj)."""
    nb = [f for f in mm_system.getForces() if isinstance(f, mm.NonbondedForce)]
    assert len(nb) == 1, "expected one NonbondedForce"
    assert not any(isinstance(f, mm.CustomNonbondedForce) for f in mm_system.getForces()), \
        "prmtop has an LJ table (NBFIX); --ml all would need the table copied"
    nb = nb[0]
    f = mm.CustomNonbondedForce("4*eps*((sig/r)^12-(sig/r)^6); sig=0.5*(sig1+sig2); eps=sqrt(eps1*eps2)")
    f.addPerParticleParameter("sig"); f.addPerParticleParameter("eps")
    for i in range(mm_system.getNumParticles()):
        q, sig, eps = nb.getParticleParameters(i)
        f.addParticle([sig.value_in_unit(unit.nanometer), eps.value_in_unit(unit.kilojoule_per_mole)])
    for i in cap:
        assert abs(nb.getParticleParameters(i)[0].value_in_unit(unit.elementary_charge)) < 1e-6, "cup atoms must be uncharged"
    f.setNonbondedMethod(mm.CustomNonbondedForce.CutoffPeriodic)
    f.setCutoffDistance(cutoff_nm)
    f.addInteractionGroup(cap, others)
    f.addInteractionGroup(cap, cap)
    return f


def set_cup_lj(system, cap, choice):
    """Give the one-site methanes the LJ parameters CUP_LJ[choice] (before any ML force is added)."""
    if CUP_LJ[choice] is None:
        return
    rmin_half, eps = CUP_LJ[choice]
    sig = 2 * rmin_half / 2 ** (1 / 6) * unit.angstrom
    nb = [f for f in system.getForces() if isinstance(f, mm.NonbondedForce)][0]
    for i in cap:
        q, _, _ = nb.getParticleParameters(i)
        nb.setParticleParameters(i, q, sig, eps * unit.kilocalorie_per_mole)
    cap_set = set(cap)
    for k in range(nb.getNumExceptions()):   # 1-4 style exceptions never involve the cup (one atom per molecule)
        i, j, _, _, _ = nb.getExceptionParameters(k)
        assert i not in cap_set and j not in cap_set, "unexpected exception involving a cup atom"


def set_charges(system, topology, choice, verbose=True):
    """Replace the CCN / NH3 partial charges by CHARGES[choice] (before any ML force is added).
    Nonbonded exceptions (scaled 1-4 pairs) are rescaled by q_i*q_j(new) / q_i*q_j(old)."""
    table = CHARGES[choice]
    if table is None:
        return
    nb = [f for f in system.getForces() if isinstance(f, mm.NonbondedForce)][0]
    old, new = {}, {}
    for res in topology.residues():
        if res.name not in table:
            continue
        assert sorted(a.name for a in res.atoms()) == sorted(table[res.name]), f"atom names of {res.name} differ"
        for at in res.atoms():
            q, sig, eps = nb.getParticleParameters(at.index)
            old[at.index] = q.value_in_unit(unit.elementary_charge)
            new[at.index] = table[res.name][at.name]
            nb.setParticleParameters(at.index, new[at.index] * unit.elementary_charge, sig, eps)
            if verbose:
                print(f"  --charges {choice}: {res.name} {at.name} {old[at.index]:+.3f} -> {new[at.index]:+.3f}",
                      flush=True)
        assert abs(sum(table[res.name].values())) < 1e-9, f"{res.name} RESP charges are not neutral"
    for k in range(nb.getNumExceptions()):
        i, j, qq, sig, eps = nb.getExceptionParameters(k)
        if (i in new or j in new) and qq.value_in_unit(unit.elementary_charge ** 2) != 0.0:
            qi_o, qj_o = old.get(i, None), old.get(j, None)
            qi_o = qi_o if qi_o is not None else nb.getParticleParameters(i)[0].value_in_unit(unit.elementary_charge)
            qj_o = qj_o if qj_o is not None else nb.getParticleParameters(j)[0].value_in_unit(unit.elementary_charge)
            scale = qq.value_in_unit(unit.elementary_charge ** 2) / (qi_o * qj_o)
            nb.setExceptionParameters(k, i, j, scale * new.get(i, qi_o) * new.get(j, qj_o) * unit.elementary_charge ** 2,
                                      sig, eps)
    assert old, "no CCN / NH3 residues found for --charges"


def build_system(a, nonbonded=app.PME):
    """Return (topology, system, ids) for the Hamiltonian chosen by a.ml and a.model."""
    top, mm_system = build_mm_system(a.prmtop, nonbonded=nonbonded)
    ids = classify(top.topology)
    ids["vacuum"] = not ids["water"] and not mm_system.usesPeriodicBoundaryConditions()
    if ids["vacuum"] and a.ml == "all":
        sys.exit("--ml all is not set up for a vacuum build")
    # --ml none ignores --embed: equil heats with the force field first (a.ml = "none") for every mode
    if getattr(a, "embed", "mechanical") == "electrostatic" and a.ml == "all":
        sys.exit("--embed electrostatic is for --ml solute only")
    if ids["aa_cup"] and a.cup_lj != "prmtop":
        sys.exit("this prmtop has all-atom methanes: use --cup-lj prmtop")
    if ids["aa_cup"] and a.ml == "all":
        sys.exit("--ml all is not set up for the all-atom methane cup (the cup force assumes uncharged one-site methanes)")
    set_cup_lj(mm_system, ids["cap"], a.cup_lj)
    set_charges(mm_system, top.topology, a.charges)
    if a.ml == "none":
        return top, mm_system, ids
    from openmmml import MLPotential
    potential = MLPotential(a.model)
    kw = ml_kwargs(a.model, a.precision)
    if a.ml == "solute":
        atoms = ids["ml_solute"]
        system = _create_mixed(potential, top.topology, mm_system, atoms, kw)
        if getattr(a, "embed", "mechanical") == "electrostatic":
            from emle_embed import add_emle_embedding      # EMLE solute-environment electrostatics (emle_embed.py)
            add_emle_embedding(system, top.topology, atoms, double=(a.precision == "double"),
                               device=getattr(a, "emle_device", None) or ("cuda" if a.platform == "CUDA" else "cpu"))
    else:   # "all"
        # Not createMixedSystem(mm_system, ...): that adds one exception per ML pair (~10^7 here).
        # Start from an empty System, let openmm-ml add the ML force, then add the cup's LJ back.
        atoms = ids["ml_all"]
        empty = mm.System()
        for i in range(mm_system.getNumParticles()):
            empty.addParticle(mm_system.getParticleMass(i))
        empty.setDefaultPeriodicBoxVectors(*mm_system.getDefaultPeriodicBoxVectors())
        system = _create_mixed(potential, top.topology, empty, atoms, kw)
        if nonbonded != app.NoCutoff:
            # the empty System is non-periodic, so only the topology box makes the ML force periodic: check it did
            assert system.usesPeriodicBoundaryConditions(), "ML force is not periodic in --ml all"
        cutoff = [f for f in mm_system.getForces() if isinstance(f, mm.NonbondedForce)][0].getCutoffDistance()
        # added only AFTER _create_mixed: if present before, openmm-ml would add exclusions for every ML pair
        system.addForce(_cup_lj_force(mm_system, ids["cap"], atoms, cutoff.value_in_unit(unit.nanometer)))
        assert system.getNumConstraints() == 0
    _add_molecule_bonds(system, top.topology, atoms)
    return top, system, ids


def add_position_restraint(system, indices, ref_nm, pname):
    f = mm.CustomExternalForce(f"0.5*{pname}*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
    f.addGlobalParameter(pname, 0.0)
    for p in ("x0", "y0", "z0"):
        f.addPerParticleParameter(p)
    for i in indices:
        f.addParticle(i, [float(ref_nm[i][0]), float(ref_nm[i][1]), float(ref_nm[i][2])])
    system.addForce(f)


def add_equil_restraints(system, ids, ref_nm, a):
    """Minimisation/heating/production restraints: all C and N atoms ("kr"); with --cup-k the cup gets its own,
    stiffer restraint ("kc") to the built geometry instead, so large methanes cannot push the 3.0 A cup open."""
    if a.cup_k:
        cap = set(ids["cap"])
        add_position_restraint(system, [i for i in ids["heavy_dry"] if i not in cap], ref_nm, "kr")
        add_position_restraint(system, ids["cap"], ref_nm, "kc")
    else:
        add_position_restraint(system, ids["heavy_dry"], ref_nm, "kr")


def set_equil_restraints(sim, a, kr):
    """kr in kcal/mol/A^2 (0.5*k convention); the cup gets max(kr, --cup-k) when --cup-k is set."""
    sim.context.setParameter("kr", kr * K_PER_KCAL_A2)
    if a.cup_k:
        sim.context.setParameter("kc", max(kr, a.cup_k) * K_PER_KCAL_A2)


def box_lengths_nm(state, ids=None):
    """Box edge lengths; for a vacuum system a huge box, so that min_image changes nothing."""
    if ids is not None and ids.get("vacuum"):
        return np.full(3, 1.0e6)
    bv = state.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.nanometer)
    return np.array([bv[0][0], bv[1][1], bv[2][2]])


def min_image(dv, L):
    return dv - L * np.round(dv / L)


def nn_distance_nm(x, ids, L):
    return float(np.linalg.norm(min_image(x[ids["ammN"]] - x[ids["nitN"]], L)))


def n_water_near(x, ids, L, cut_nm=0.34):
    if not ids["water_O"]:
        return 0
    dv =min_image(x[np.array(ids["water_O"])] - x[ids["nitN"]], L)
    return int(np.sum(np.linalg.norm(dv, axis=1) < cut_nm))


def ns_per_day(steps, dt_ps, seconds):
    return steps * dt_ps / 1000 / (seconds / 86400) if seconds > 0 else float("nan")


def label_forces(system):
    for i, f in enumerate(system.getForces()):
        f.setForceGroup(min(i, 31))


def energy_report(sim, system):
    out = []
    for i, f in enumerate(system.getForces()):
        e = sim.context.getState(getEnergy=True, groups={min(i, 31)}).getPotentialEnergy()
        out.append(f"    {f.__class__.__name__:28s} {e.value_in_unit(unit.kilocalorie_per_mole):14.2f} kcal/mol")
    return "\n".join(out)


def fd_force_check(sim, system, atoms, h_nm=2e-3):
    """Compare the ML forces with a central finite difference of the ML energy, for a few atoms.
    Catches a broken gradient path (e.g. an op without an autograd kernel) that would make MD silently wrong."""
    groups = {min(i, 31) for i, f in enumerate(system.getForces()) if f.__class__.__name__ == "Force"}
    if not groups:
        return "  force check: no ML force found", False
    kj, nm_ = unit.kilojoule_per_mole, unit.nanometer
    st = sim.context.getState(getPositions=True, getForces=True, groups=groups)
    x0 = st.getPositions(asNumpy=True).value_in_unit(nm_)
    F = st.getForces(asNumpy=True).value_in_unit(kj / nm_)
    def energy(x):
        sim.context.setPositions(unit.Quantity(x, nm_))
        return sim.context.getState(getEnergy=True, groups=groups).getPotentialEnergy().value_in_unit(kj)
    lines, ok = ["  force check (ML force vs finite difference, kJ/mol/nm):"], True
    for name, k in atoms:
        fd = np.zeros(3)
        for d in range(3):
            xp = x0.copy(); xp[k, d] += h_nm
            xm = x0.copy(); xm[k, d] -= h_nm
            fd[d] = -(energy(xp) - energy(xm)) / (2 * h_nm)
        diff = float(np.linalg.norm(F[k] - fd)); size = float(np.linalg.norm(fd))
        good = diff <= max(0.10 * size, 50.0)          # loose: float32 noise; a broken gradient is off by ~100%
        ok &= good
        lines.append(f"    {name:12s} |F| {np.linalg.norm(F[k]):9.1f}  |F_fd| {size:9.1f}  |diff| {diff:8.1f}  {'ok' if good else 'MISMATCH'}")
    sim.context.setPositions(unit.Quantity(x0, nm_))
    lines.append("  force check " + ("PASSED" if ok else "FAILED: ML forces do not match the ML energy; do not run MD"))
    return "\n".join(lines), ok


def save_snapshot(path, st, a):
    np.savez(path + ".tmp.npz",
             pos=st.getPositions(asNumpy=True).value_in_unit(unit.nanometer),
             vel=st.getVelocities(asNumpy=True).value_in_unit(unit.nanometer / unit.picosecond),
             box=st.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.nanometer),
             ml=a.ml, model=a.model if a.ml != "none" else "", cup_lj=a.cup_lj, kr_md=KR_MD,
             charges=a.charges, cup_k=a.cup_k, embed=getattr(a, "embed", "mechanical"),
             vacuum=bool(getattr(a, "vacuum", False)))
    os.replace(path + ".tmp.npz", path)      # atomic: a crash never leaves a half-written snapshot


# ------------------------------------------------------------------ stage: check
def cmd_check(a):
    import platform as _pl
    print(f"python {sys.version.split()[0]} on {_pl.node()}")
    print(f"OpenMM {mm.__version__}; platforms: " +
          ", ".join(mm.Platform.getPlatform(i).getName() for i in range(mm.Platform.getNumPlatforms())))
    for mod in ("openmmml", "openmmtorch", "torch", "torchani", "mace", "emle"):
        try:
            m = __import__(mod); print(f"{mod} {getattr(m, '__version__', '?')}")
        except Exception as e:
            print(f"{mod}: NOT importable ({e.__class__.__name__}: {e})")
    try:
        import torch
        print(f"torch.cuda.is_available() = {torch.cuda.is_available()}" +
              (f", device 0 = {torch.cuda.get_device_name(0)}" if torch.cuda.is_available() else ""))
    except Exception:
        pass
    crd = app.AmberInpcrdFile(a.inpcrd)
    for mode in a.modes.split(","):
        a.ml = mode
        print(f"\n=== --ml {mode}" + ("" if mode == "none" else f" --model {a.model}") + " ===")
        try:
            t0 = time.time()
            top, system, ids = build_system(a)
            print(f"  atoms {system.getNumParticles()}, constraints {system.getNumConstraints()}, "
                  f"cup {len(ids['cap'])}, waters {len(ids['water_O'])}, ML atoms "
                  f"{0 if mode == 'none' else len(ids['ml_' + mode])}; built in {time.time()-t0:.1f} s")
            label_forces(system)
            plat, props = make_platform(a)
            dt = DEFAULT_DT_FS[mode] / 1000
            integ = mm.LangevinMiddleIntegrator(300 * unit.kelvin, 6 / unit.picosecond, dt * unit.picoseconds)
            sim = app.Simulation(top.topology, system, integ, plat, props)
            sim.context.setPositions(crd.positions)
            if crd.boxVectors is not None:
                sim.context.setPeriodicBoxVectors(*crd.boxVectors)
            print(f"  platform {sim.context.getPlatform().getName()}")
            print("  energy by force at the tleap coordinates:\n" + energy_report(sim, system))
            if mode != "none":
                pick = [("nitrile N", int(ids["nitN"])), ("ammonia N", int(ids["ammN"]))]
                if mode == "all":
                    pick.append(("water O", int(ids["water_O"][0])))
                print(fd_force_check(sim, system, pick)[0])
            if a.steps > 0:
                sim.minimizeEnergy(maxIterations=200)
                sim.context.setVelocitiesToTemperature(300 * unit.kelvin, 1)
                sim.step(10)                                  # warm-up (kernel compilation, model load)
                t0 = time.time(); sim.step(a.steps)
                st = sim.context.getState(getEnergy=True)     # also waits for the GPU
                el = time.time() - t0
                speed = ns_per_day(a.steps, dt, el)
                T = (2 * st.getKineticEnergy() / (unit.MOLAR_GAS_CONSTANT_R *
                     (3 * system.getNumParticles() - system.getNumConstraints()))).value_in_unit(unit.kelvin)
                print(f"  {a.steps} steps of {dt*1000:.1f} fs in {el:.1f} s -> {speed:.2f} ns/day; T after = {T:.0f} K")
                print(f"  one 200 ps pull would take about {0.2/speed*24:.1f} h; 1 ns about {1/speed*24:.1f} h")
            print("  OK")
        except Exception as e:
            print(f"  FAILED: {e.__class__.__name__}: {e}")


# ------------------------------------------------------------------ stage: scan
def cmd_scan(a):
    """Gas-phase interaction energy of the NH3...NCCH3 pair from the tleap geometry, moved rigidly
    along the N...N line. Everything else in the prmtop is switched off. Rough: unrelaxed geometry, one orientation."""
    crd = app.AmberInpcrdFile(a.inpcrd)
    x0 = np.array(crd.positions.value_in_unit(unit.nanometer))
    rows = {}
    for mode in ("none", "solute"):
        a.ml = mode
        a.emle_device = "cpu"     # the scan's Context below runs on CPU/Reference, never CUDA
        top, system, ids = build_system(a, nonbonded=app.NoCutoff)
        keep = set(ids["ml_solute"])
        nb = [f for f in system.getForces() if isinstance(f, mm.NonbondedForce)][0]
        for i in range(system.getNumParticles()):
            if i not in keep:
                q, s, e = nb.getParticleParameters(i); nb.setParticleParameters(i, 0.0, s, 0.0)
        for k in range(nb.getNumExceptions()):
            i, j, q, s, e = nb.getExceptionParameters(k)
            if i not in keep or j not in keep:
                nb.setExceptionParameters(k, i, j, 0.0, s, 0.0)
        for f in list(system.getForces()):
            if isinstance(f, mm.CustomNonbondedForce):           # cup LJ (only in --ml all; not used here)
                raise RuntimeError("unexpected CustomNonbondedForce")
        integ = mm.VerletIntegrator(0.001)
        ctx = mm.Context(system, integ, mm.Platform.getPlatformByName("Reference" if a.platform == "Reference" else "CPU"))
        u = x0[ids["ammN"]] - x0[ids["nitN"]]; d0 = np.linalg.norm(u); u /= d0
        out = []
        for d in a.distances:
            x = x0.copy(); x[ids["nh3"]] += (d / 10 - d0) * u
            ctx.setPositions(x)
            out.append(ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilocalorie_per_mole))
        rows[mode] = np.array(out) - out[-1]
    label = a.model
    print(f"Gas-phase NH3...NCCH3 interaction energy (kcal/mol), relative to N...N = {a.distances[-1]:.1f} A")
    print(f"{'N...N (A)':>10} {'force field':>12} {label:>18}")
    for i, d in enumerate(a.distances):
        print(f"{d:10.2f} {rows['none'][i]:12.2f} {rows['solute'][i]:18.2f}")
    print("Reference point (paper, note 20): MP2 HCN...NH3 about -1.7 kcal/mol at its optimum (BSSE-corrected).")


def _gas_energies(a, charges, keep, ml_atoms, frames, emle=False):
    """Energies (kcal/mol) of the atoms in `keep` for each frame (positions in nm), everything else switched off.
    ml_atoms: atoms put on the MLIP (all interactions among them from the MLIP), or [] for the force field."""
    top, system = build_mm_system(a.prmtop, nonbonded=app.NoCutoff)
    ids = classify(top.topology)
    set_cup_lj(system, ids["cap"], a.cup_lj)
    set_charges(system, top.topology, charges, verbose=False)
    keep = set(keep)
    nb = [f for f in system.getForces() if isinstance(f, mm.NonbondedForce)][0]
    for i in range(system.getNumParticles()):
        if i not in keep:
            q, sg, e = nb.getParticleParameters(i); nb.setParticleParameters(i, 0.0, sg, 0.0)
    for k in range(nb.getNumExceptions()):
        i, j, q, sg, e = nb.getExceptionParameters(k)
        if i not in keep or j not in keep:
            nb.setExceptionParameters(k, i, j, 0.0, sg, 0.0)
    if ml_atoms:
        from openmmml import MLPotential
        system = _create_mixed(MLPotential(a.model), top.topology, system, sorted(ml_atoms),
                               ml_kwargs(a.model, a.precision))
        if emle:   # zero the ML atoms' charges and embed them in the kept MM charges with EMLE
            from emle_embed import add_emle_embedding
            add_emle_embedding(system, top.topology, sorted(ml_atoms), double=True,
                               device="cpu")     # this gas-phase Context always uses the CPU platform (below)
    ctx = mm.Context(system, mm.VerletIntegrator(0.001), mm.Platform.getPlatformByName("CPU"))
    out = []
    for x in frames:
        ctx.setPositions(x)
        out.append(ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilocalorie_per_mole))
    return np.array(out) - out[-1]


def cmd_hbscan(a):
    """Gas-phase check of the mechanical-embedding balance (docs/results.md, round 6).
    Two rigid scans against the acetonitrile N: (1) NH3...NCCH3 along the tleap N...N line (as `scan`),
    (2) H2O...NCCH3 with a TIP3P water on the nitrile axis, linear N...H-O. Each with the force field
    (AM1-BCC and RESP charges) and with the MLIP on both molecules. In `--ml solute` runs the NH3...nitrile bond
    comes from the MLIP but the water...nitrile bond from the force-field charges."""
    a.precision = "double"
    crd = app.AmberInpcrdFile(a.inpcrd)
    x0 = np.array(crd.positions.value_in_unit(unit.nanometer))
    top = app.AmberPrmtopFile(a.prmtop)
    ids = classify(top.topology)
    nit, ccn = ids["nitN"], ids["ccn"]
    # (1) ammonia, moved rigidly along the N...N line
    u = x0[ids["ammN"]] - x0[nit]; d0 = np.linalg.norm(u); u /= d0
    fr_nh3 = []
    for d in a.distances:
        x = x0.copy(); x[ids["nh3"]] += (d / 10 - d0) * u; fr_nh3.append(x)
    # (2) the first water of the box, rebuilt on the nitrile axis (TIP3P: O-H 0.9572 A, H-O-H 104.52 deg)
    wres = next(r for r in top.topology.residues() if r.name in ("WAT", "HOH"))
    w = {at.name: at.index for at in wres.atoms()}
    iO = next(i for n, i in w.items() if n.startswith("O")); iH1, iH2 = [i for n, i in sorted(w.items()) if n.startswith("H")]
    c2 = next(at.index for at in top.topology.atoms() if at.index in ccn and at.name == "C2")
    ax = x0[nit] - x0[c2]; ax /= np.linalg.norm(ax)
    perp = np.cross(ax, [1.0, 0, 0]); perp = perp if np.linalg.norm(perp) > 0.1 else np.cross(ax, [0, 1.0, 0])
    perp /= np.linalg.norm(perp)
    th = np.radians(104.52); roh = 0.09572
    fr_w = []
    for d in a.distances:                      # d = N...O distance
        x = x0.copy()
        O = x0[nit] + ax * d / 10
        x[iO] = O; x[iH1] = O - ax * roh
        x[iH2] = O + roh * (np.cos(th) * (-ax) + np.sin(th) * perp)
        fr_w.append(x)
    wat = [iO, iH1, iH2]
    res = {}
    for name, partner, frames in (("NH3", ids["nh3"], fr_nh3), ("H2O", wat, fr_w)):
        keep = list(ccn) + list(partner)
        res[name] = {"FF AM1-BCC": _gas_energies(a, "am1bcc", keep, [], frames),
                     "FF RESP": _gas_energies(a, "resp", keep, [], frames),
                     a.model: _gas_energies(a, "am1bcc", keep, keep, frames)}
        if a.embed == "electrostatic" and name == "H2O":
            # acetonitrile on the MLIP, water MM (TIP3P charges), electrostatics from EMLE, LJ from the FF
            res[name]["EMLE"] = _gas_energies(a, "resp", keep, list(ccn), frames, emle=True)
    for name, title in (("NH3", "NH3...NCCH3, N...N (A)"), ("H2O", "H2O...NCCH3, N...O (A), linear N...H-O")):
        cols = list(res[name])
        print(f"\nGas-phase interaction energy, {title}; kcal/mol relative to {a.distances[-1]:.1f} A")
        print(f"{'dist':>6}" + "".join(f"{c:>18}" for c in cols))
        for i, d in enumerate(a.distances):
            print(f"{d:6.2f}" + "".join(f"{res[name][c][i]:18.2f}" for c in cols))
        print(f"{'min':>6}" + "".join(f"{res[name][c].min():18.2f}" for c in cols))
    m = {k: {c: res[k][c].min() for c in res[k]} for k in res}
    print("\nWhat each simulation sees (well depths, kcal/mol):")
    for lbl, nh3c, h2oc in (("--ml none, AM1-BCC", "FF AM1-BCC", "FF AM1-BCC"),
                            ("--ml none, RESP", "FF RESP", "FF RESP"),
                            ("--ml solute, AM1-BCC", a.model, "FF AM1-BCC"),
                            ("--ml solute, RESP", a.model, "FF RESP"),
                            (f"all on {a.model}", a.model, a.model)) + (
                           (("--ml solute, EMLE", a.model, "EMLE"),) if a.embed == "electrostatic" else ()):
        print(f"  {lbl:24s} NH3...N {m['NH3'][nh3c]:6.2f}   H2O...N {m['H2O'][h2oc]:6.2f}"
              f"   ratio NH3/H2O {m['NH3'][nh3c] / m['H2O'][h2oc]:5.2f}")
    print("Rigid monomers, one orientation each: compare the columns, not the absolute numbers.")


# ------------------------------------------------------------------ stage: equil
def _done_snapshots(a):
    """Snapshots already in a.outdir, in order, made with the same --ml and --model."""
    done = []
    for s in range(a.nsnap):
        f = os.path.join(a.outdir, f"snap_{s:02d}.npz")
        if not os.path.exists(f):
            break
        z = np.load(f)
        if str(z["ml"]) != a.ml or (a.ml != "none" and str(z["model"]) != a.model):
            break
        if (str(z["cup_lj"]) if "cup_lj" in z.files else "trappe") != a.cup_lj:
            break
        if (float(z["kr_md"]) if "kr_md" in z.files else 10.0) != KR_MD:   # pre-#32 snapshots used k = 10
            break
        if (str(z["charges"]) if "charges" in z.files else "am1bcc") != a.charges:
            break
        if (float(z["cup_k"]) if "cup_k" in z.files else 0.0) != a.cup_k:
            break
        done.append(f)
    return done


def cmd_equil(a):
    os.makedirs(a.outdir, exist_ok=True)
    crd = app.AmberInpcrdFile(a.inpcrd)
    ref = np.array(crd.positions.value_in_unit(unit.nanometer))
    plat, props = make_platform(a)
    done = _done_snapshots(a) if a.resume else []
    if done:
        return _equil_production(a, ref, plat, props, resume_from=done)

    # 1) minimise and heat with the force field (cheap; same for every --ml mode)
    ml_wanted = a.ml
    a.ml = "none"
    top, system, ids = build_system(a)
    a.vacuum = ids["vacuum"]
    add_equil_restraints(system, ids, ref, a)                       # all C and N atoms, as in the paper
    dt = 0.002
    integ = mm.LangevinMiddleIntegrator(200 * unit.kelvin, 6 / unit.picosecond, dt * unit.picoseconds)
    integ.setRandomNumberSeed(a.seed)
    sim = app.Simulation(top.topology, system, integ, plat, props)
    sim.context.setPositions(crd.positions)
    if crd.boxVectors is not None:
        sim.context.setPeriodicBoxVectors(*crd.boxVectors)
    set_equil_restraints(sim, a, KR_MIN)
    sim.minimizeEnergy(maxIterations=5000)                       # OpenMM L-BFGS (paper: steepest descent)
    sim.context.setVelocitiesToTemperature(200 * unit.kelvin, a.seed)
    set_equil_restraints(sim, a, KR_MD)
    heat1_ps, heat2_ps = (2.0, 2.5) if a.quick else (20.0, 25.0)
    n = 20
    per = int(round(heat1_ps / n / dt))
    for i in range(n):                                           # 200 -> 250 K, constant volume
        integ.setTemperature((200 + 50 * (i + 1) / n) * unit.kelvin)
        sim.step(per)
    if not ids["vacuum"]:
        system.addForce(mm.MonteCarloBarostat(1 * unit.bar, 250 * unit.kelvin, 25))
        sim.context.reinitialize(preserveState=True)
    per = int(round(heat2_ps / n / dt))
    for i in range(n):                                           # 250 -> 300 K, constant pressure (vacuum: NVT)
        T = 250 + 50 * (i + 1) / n
        integ.setTemperature(T * unit.kelvin)
        if not ids["vacuum"]:
            sim.context.setParameter(mm.MonteCarloBarostat.Temperature(), T * unit.kelvin)
        sim.step(per)
    st = sim.context.getState(getPositions=True, getVelocities=True, enforcePeriodicBox=False)
    if ids["vacuum"]:
        print("heated with the force field: vacuum, no box", flush=True)
    else:
        L = box_lengths_nm(st)
        print(f"heated with the force field: box {10*L[0]:.1f} x {10*L[1]:.1f} x {10*L[2]:.1f} A", flush=True)
    a.ml = ml_wanted
    return _equil_production(a, ref, plat, props, heated=(sim, system, ids, integ, st, dt))


def _equil_production(a, ref, plat, props, heated=None, resume_from=()):
    """Switch to the production Hamiltonian (or rebuild it on resume) and write the snapshots."""
    if resume_from:
        top, system, ids = build_system(a)
        a.vacuum = ids["vacuum"]
        add_equil_restraints(system, ids, ref, a)
        if not ids["vacuum"]:
            system.addForce(mm.MonteCarloBarostat(1 * unit.bar, 300 * unit.kelvin, 25))
        dt = 0.002 if a.ml == "none" else (a.dt if a.dt else DEFAULT_DT_FS[a.ml]) / 1000
        integ = mm.LangevinMiddleIntegrator(300 * unit.kelvin, 6 / unit.picosecond, dt * unit.picoseconds)
        integ.setRandomNumberSeed(a.seed + 100 + len(resume_from))
        sim = app.Simulation(top.topology, system, integ, plat, props)
        z = np.load(resume_from[-1])
        if not ids["vacuum"]:
            sim.context.setPeriodicBoxVectors(*z["box"])
        sim.context.setPositions(z["pos"])
        sim.context.setVelocities(z["vel"])
        set_equil_restraints(sim, a, KR_MD)
        print(f"resuming --ml {a.ml} production after {resume_from[-1]} ({len(resume_from)} snapshots kept)", flush=True)
        start = len(resume_from)
        return _equil_snapshots(a, sim, system, ids, dt, start)
    sim, system, ids, integ, st, dt = heated

    # 2) switch to the production Hamiltonian (same as the pulls will use)
    if a.ml != "none":
        print(f"building the --ml {a.ml} system ...", flush=True)
        top, system, ids = build_system(a)
        add_equil_restraints(system, ids, ref, a)
        if not ids["vacuum"]:
            system.addForce(mm.MonteCarloBarostat(1 * unit.bar, 300 * unit.kelvin, 25))
        dt = (a.dt if a.dt else DEFAULT_DT_FS[a.ml]) / 1000
        integ = mm.LangevinMiddleIntegrator(300 * unit.kelvin, 6 / unit.picosecond, dt * unit.picoseconds)
        integ.setRandomNumberSeed(a.seed + 1)
        sim = app.Simulation(top.topology, system, integ, plat, props)
        if not ids["vacuum"]:
            sim.context.setPeriodicBoxVectors(*st.getPeriodicBoxVectors())
        sim.context.setPositions(st.getPositions())
        set_equil_restraints(sim, a, KR_MD)
        print("ML context created; first ML energy ...", flush=True)
        e0 = sim.context.getState(getEnergy=True).getPotentialEnergy()
        print(f"first ML energy {e0.value_in_unit(unit.kilocalorie_per_mole):.1f} kcal/mol; minimising ...", flush=True)
        sim.minimizeEnergy(maxIterations=a.ml_min_iter)            # relax bonds/water to the ML surface
        e1 = sim.context.getState(getEnergy=True).getPotentialEnergy()
        print(f"switched to --ml {a.ml} ({a.model}); minimised {e0.value_in_unit(unit.kilocalorie_per_mole):.1f} -> "
              f"{e1.value_in_unit(unit.kilocalorie_per_mole):.1f} kcal/mol", flush=True)
        sim.context.setVelocitiesToTemperature(300 * unit.kelvin, a.seed + 1)
    else:
        set_equil_restraints(sim, a, KR_MD)

    return _equil_snapshots(a, sim, system, ids, dt, 0)


def _equil_snapshots(a, sim, system, ids, dt, start):
    # 3) production with C and N restrained (KR_MD = 20 kcal/mol/A^2 in the 0.5*k convention), evenly spaced snapshots
    prod_ps = 10.0 if a.quick else a.prod_ps
    discard_ps = 1.0 if a.quick else a.discard_ps
    nsnap = a.nsnap
    t0 = time.time(); steps_done = 0
    if start == 0:
        k = int(round(discard_ps / dt)); sim.step(k); steps_done += k
    per = int(round(prod_ps / nsnap / dt))
    for s in range(start, nsnap):
        sim.step(per); steps_done += per
        st = sim.context.getState(getPositions=True, getVelocities=True, getEnergy=True)
        save_snapshot(os.path.join(a.outdir, f"snap_{s:02d}.npz"), st, a)
        x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer); L = box_lengths_nm(st, ids)
        T = (2 * st.getKineticEnergy() / (unit.MOLAR_GAS_CONSTANT_R *
             (3 * system.getNumParticles() - system.getNumConstraints()))).value_in_unit(unit.kelvin)
        if ids["vacuum"]:
            dens_txt = "vacuum"
        else:
            dens = (sum(system.getParticleMass(i).value_in_unit(unit.dalton) for i in range(system.getNumParticles()))
                    * 1.66054 / np.prod(L * 10))
            dens_txt = f"density {dens:.3f} g/cm3"
        print(f"snapshot {s:02d}: N...N {10*nn_distance_nm(x, ids, L):.2f} A, waters within 3.4 A of nitrile N "
              f"{n_water_near(x, ids, L)}, T {T:.0f} K, {dens_txt}", flush=True)
    el = time.time() - t0
    print(f"production speed: {ns_per_day(steps_done, dt, el):.2f} ns/day ({steps_done*dt:.0f} ps in {el:.0f} s)")


# ------------------------------------------------------------------ stage: pull
def cmd_pull(a):
    snap = np.load(a.snapshot)
    if str(snap["ml"]) != a.ml or (a.ml != "none" and str(snap["model"]) != a.model):
        sys.exit(f"snapshot was made with --ml {snap['ml']} {snap['model']}, but this pull asks for --ml {a.ml} "
                 f"{a.model}. Pull with the Hamiltonian the snapshot was equilibrated with.")
    snap_cup = str(snap["cup_lj"]) if "cup_lj" in snap.files else "trappe"
    if snap_cup != a.cup_lj:
        sys.exit(f"snapshot was equilibrated with --cup-lj {snap_cup}, but this pull asks for --cup-lj {a.cup_lj}")
    snap_q = str(snap["charges"]) if "charges" in snap.files else "am1bcc"
    if snap_q != a.charges:
        sys.exit(f"snapshot was equilibrated with --charges {snap_q}, but this pull asks for --charges {a.charges}")
    snap_em = str(snap["embed"]) if "embed" in snap.files else "mechanical"
    if snap_em != a.embed:
        sys.exit(f"snapshot was equilibrated with --embed {snap_em}, but this pull asks for --embed {a.embed}")
    snap_ck = float(snap["cup_k"]) if "cup_k" in snap.files else 0.0
    if snap_ck != a.cup_k:
        sys.exit(f"snapshot was equilibrated with --cup-k {snap_ck:g}, but this pull asks for --cup-k {a.cup_k:g}")
    top, system, ids = build_system(a)
    snap_vac = bool(snap["vacuum"]) if "vacuum" in snap.files else False
    if snap_vac != ids["vacuum"]:
        sys.exit(f"snapshot was made {'in vacuum' if snap_vac else 'in water'}, but this prmtop is "
                 f"{'a vacuum' if ids['vacuum'] else 'a solvated'} build")
    if ids["vacuum"] and a.pull_npt:
        sys.exit("--npt makes no sense in vacuum (no box); leave it out")
    pos, vel, box = snap["pos"], snap["vel"], snap["box"]
    # binding site held in place by a stiff restraint (not frozen); heavy atoms only, because a 1000 kcal/mol/A^2
    # restraint on the light methyl hydrogens would be a ~7 fs vibration once ML removes their constraints
    fixed = ids["cap"] + [i for i in ids["ccn"] if i in ids["heavy_dry"]]
    add_position_restraint(system, fixed, pos, "kfix")
    r_start, r_end = a.r_start / 10.0, a.r_end / 10.0
    spring = mm.CustomBondForce("0.5*ksmd*(r-r0)^2")
    spring.addGlobalParameter("ksmd", 0.0)        # switched on gradually below
    spring.addGlobalParameter("r0", r_start)
    spring.addBond(ids["ammN"], ids["nitN"], [])
    spring.setUsesPeriodicBoundaryConditions(not ids["vacuum"])
    system.addForce(spring)
    if a.pull_npt:   # SI p. S16: pulls at constant pressure, isotropic scaling (default off: older pulls were NVT)
        system.addForce(mm.MonteCarloBarostat(1 * unit.bar, 300 * unit.kelvin, 25))

    plat, props = make_platform(a)
    dt = (a.dt if a.dt else DEFAULT_DT_FS[a.ml]) / 1000
    # checkpoint next to the output; a rerun of the same command continues from it (e.g. after a GPU crash)
    chk_path = a.out + ".chk.npz"
    chk_key = f"{os.path.abspath(a.snapshot)}|{a.ml}|{a.model}|{a.seed}|{20.0 if a.quick else a.ps}|{a.record_dA}|{a.r_start}|{a.r_end}|{a.k}|{dt}|{a.update_fs}|{a.cup_lj}|{a.charges}" + (f"|cupk{a.cup_k:g}" if a.cup_k else "") + ("|npt" if a.pull_npt else "") + ("|emle" if a.embed == "electrostatic" else "")
    chk = None
    if os.path.exists(chk_path):
        chk = np.load(chk_path)
        if str(chk["key"]) != chk_key:
            sys.exit(f"{chk_path} belongs to a different pull (settings differ); delete it to start afresh")
    integ = mm.LangevinMiddleIntegrator(300 * unit.kelvin, 6 / unit.picosecond, dt * unit.picoseconds)
    integ.setRandomNumberSeed(a.seed + (int(chk["c"]) if chk is not None else 0))
    sim = app.Simulation(top.topology, system, integ, plat, props)
    if not ids["vacuum"]:
        sim.context.setPeriodicBoxVectors(*box)
    sim.context.setPositions(pos)
    sim.context.setVelocities(vel)
    sim.context.setParameter("kfix", 1000 * K_PER_KCAL_A2)

    ps = 20.0 if a.quick else a.ps
    # move the spring centre often: the spring period is ~16 fs, and a jump of r0 held for longer than a
    # fraction of that injects ~0.5*k*dr0^2 of spurious dissipation per jump (issue #5: 3-8 kcal/mol at 50-100 fs)
    chunk = max(1, int(round(a.update_fs / (dt * 1000))))
    nchunks = int(round(ps / dt)) // chunk
    # record on a fixed r0 grid (every a.record_dA angstrom) whatever the pull length, so that the
    # smoothing window in jarzynski.py means the same distance for 200 ps and 1 ns pulls
    record_every = max(1, int(round(nchunks * a.record_dA / abs(a.r_start - a.r_end))))
    k = a.k * K_PER_KCAL_A2

    # Jarzynski needs the start drawn from equilibrium of the t=0 Hamiltonian, which includes the stiff
    # spring at r0 = r_start. The snapshot was made with weak position restraints (N...N spread ~0.3 A),
    # so ramp the spring up gently, then equilibrate with it before any work is counted.
    ramp_ps, hold_ps = (0.2, 0.5) if a.quick else (a.ramp_ps, a.hold_ps)
    n_ramp = 50
    per = max(1, int(round(ramp_ps / dt / n_ramp)))
    if chk is None:
        for i in range(n_ramp):
            sim.context.setParameter("ksmd", k * (i + 1) / n_ramp)
            sim.step(per)
        sim.step(int(round(hold_ps / dt)))
        st = sim.context.getState(getPositions=True)
        x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer)
        print(f"spring equilibrated at r0 = {a.r_start:.2f} A for {ramp_ps}+{hold_ps} ps: "
              f"N...N = {10*nn_distance_nm(x, ids, box_lengths_nm(st, ids)):.3f} A", flush=True)

    W = 0.0                                       # kJ/mol
    rows = []
    t0 = time.time()
    c_start = 0
    chk_every = max(1, int(round(a.chk_ps / (chunk * dt))))
    if chk is not None:                           # resume: state, work and rows exactly as at chunk c_start
        sim.context.setState(mm.XmlSerializer.deserialize(str(chk["state"])))
        c_start, W, rows = int(chk["c"]), float(chk["W"]), [tuple(r) for r in chk["rows"]]
        print(f"resumed from {chk_path} at chunk {c_start}/{nchunks} (r0 = "
              f"{a.r_start + (a.r_end - a.r_start) * c_start / nchunks:.3f} A, W = {W/KJ_PER_KCAL:.2f} kcal/mol)", flush=True)
    for c in range(c_start, nchunks):
        if c > c_start and c % chk_every == 0:
            stc = sim.context.getState(getPositions=True, getVelocities=True, getParameters=True,
                                       enforcePeriodicBox=False)
            np.savez(chk_path + ".tmp.npz", state=mm.XmlSerializer.serialize(stc), c=c, W=W,
                     rows=np.array(rows, dtype=float).reshape(-1, 4), key=chk_key)
            os.replace(chk_path + ".tmp.npz", chk_path)
        r0_old = r_start + (r_end - r_start) * c / nchunks
        r0_new = r_start + (r_end - r_start) * (c + 1) / nchunks
        st = sim.context.getState(getPositions=True)
        x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer); L = box_lengths_nm(st, ids)
        r = nn_distance_nm(x, ids, L)
        if c % record_every == 0:
            rows.append((10 * r0_old, W / KJ_PER_KCAL, 10 * r, n_water_near(x, ids, L)))
        # work of moving the spring centre at fixed configuration (exact protocol work for Jarzynski)
        W += 0.5 * k * ((r - r0_new) ** 2 - (r - r0_old) ** 2)
        sim.context.setParameter("r0", r0_new)
        sim.step(chunk)
    st = sim.context.getState(getPositions=True)
    x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer); L = box_lengths_nm(st, ids)
    rows.append((10 * r_end, W / KJ_PER_KCAL, 10 * nn_distance_nm(x, ids, L), n_water_near(x, ids, L)))
    np.savetxt(a.out, np.array(rows), delimiter=",", header="r0_A,work_kcal,r_A,n_water_3p4A",
               comments="", fmt=["%.4f", "%.4f", "%.4f", "%d"])
    if os.path.exists(chk_path):
        os.remove(chk_path)
    el = time.time() - t0
    lag = max(abs(r_[0] - r_[2]) for r_ in rows)
    print(f"wrote {a.out}: {len(rows)} rows, final work {W/KJ_PER_KCAL:.2f} kcal/mol, "
          f"largest |r - r0| {lag:.3f} A")
    nrun = nchunks - c_start
    print(f"speed: {ns_per_day(nrun*chunk, dt, el):.2f} ns/day ({nrun*chunk*dt:.0f} ps in {el:.0f} s)")


# ------------------------------------------------------------------ command line
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("check", "scan", "hbscan", "equil", "pull"):
        s = sub.add_parser(name)
        s.add_argument("--prmtop", required=True)
        s.add_argument("--platform", default="CUDA", choices=["CUDA", "OpenCL", "CPU", "Reference"])
        s.add_argument("--threads", type=int, default=1, help="CPU platform only")
        s.add_argument("--model", default="mace-off23-small",
                       help="openmm-ml model name, e.g. mace-off23-small (default) or ani2x")
        s.add_argument("--precision", default="single", help="MACE only: single (MD) or double")
        s.add_argument("--cup-lj", dest="cup_lj", default="ct", choices=sorted(CUP_LJ),
                       help="methane cup LJ: ct (Amber CT, default since issue #29) or trappe (the prmtop values)")
        s.add_argument("--embed", default="mechanical", choices=["mechanical", "electrostatic"],
                       help="--ml solute only: solute-environment electrostatics from fixed FF charges (mechanical, "
                            "default) or from EMLE (electrostatic; needs emle-engine, see emle_embed.py)")
        s.add_argument("--charges", default="am1bcc", choices=sorted(CHARGES),
                       help="solute charges: am1bcc (the prmtop's, default) or resp (HF/6-31G* RESP, resp_charges.py)")
        if name in ("equil", "pull"):
            s.add_argument("--ml", default="none", choices=["none", "solute", "all"])
            s.add_argument("--seed", type=int, default=1)
            s.add_argument("--quick", action="store_true", help="short smoke test")
            s.add_argument("--cup-k", dest="cup_k", type=float, default=0.0,
                           help="equil: restrain the cup to its built geometry with this k (kcal/mol/A^2, 0.5*k "
                                "convention; e.g. 1000 = as stiff as in the pulls) instead of the paper's k = 20 "
                                "(0, default). Pulls must give the same value as the snapshot.")
            s.add_argument("--dt", type=float, default=None,
                           help="time step in fs for ML production and pulls (default 1.0; 0.5 for --ml all)")
    c = sub.choices["check"]
    c.add_argument("--inpcrd", required=True)
    c.add_argument("--modes", default="none,solute,all")
    c.add_argument("--steps", type=int, default=500, help="MD steps to time per mode (0: energies only)")
    s = sub.choices["scan"]
    s.add_argument("--inpcrd", required=True)
    s.add_argument("--distances", type=float, nargs="+",
                   default=[2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 4.0, 4.5, 5.0, 6.0, 8.0, 10.0])
    s = sub.choices["hbscan"]
    s.add_argument("--inpcrd", required=True)
    s.add_argument("--distances", type=float, nargs="+",
                   default=[2.6, 2.8, 3.0, 3.1, 3.2, 3.3, 3.4, 3.6, 4.0, 4.5, 5.0, 6.0, 8.0, 10.0])
    e = sub.choices["equil"]
    e.add_argument("--inpcrd", required=True); e.add_argument("--outdir", default="eq")
    e.add_argument("--prod-ps", dest="prod_ps", type=float, default=1000.0, help="paper: 1000")
    e.add_argument("--nsnap", type=int, default=20, help="paper: 20")
    e.add_argument("--discard-ps", dest="discard_ps", type=float, default=0.0,
                   help="production time thrown away before the first snapshot (use ~20 for ML)")
    e.add_argument("--ml-min-iter", dest="ml_min_iter", type=int, default=500)
    e.add_argument("--resume", action="store_true",
                   help="continue production from the last snapshot already in --outdir (same --ml/--model)")
    q = sub.choices["pull"]
    q.add_argument("--snapshot", required=True); q.add_argument("--out", default="work.csv")
    q.add_argument("--ps", type=float, default=200.0, help="pull length in ps (paper: 1000)")
    q.add_argument("--r-start", dest="r_start", type=float, default=7.0)
    q.add_argument("--r-end", dest="r_end", type=float, default=2.5)
    q.add_argument("--k", type=float, default=5000.0, help="kcal/mol/A^2, energy 0.5*k*(r-r0)^2. The paper's 5000 is Amber's rk2 in rk2*(r-r0)^2 (checked with sander 2026-12-16), i.e. --k 10000 here")
    q.add_argument("--ramp-ps", dest="ramp_ps", type=float, default=1.0,
                   help="ps to switch the spring on at r0 = r-start before the pull (no work counted)")
    q.add_argument("--hold-ps", dest="hold_ps", type=float, default=5.0,
                   help="ps of equilibration with the full spring at r0 = r-start before the pull")
    q.add_argument("--npt", dest="pull_npt", action="store_true",
                   help="pull at constant pressure (paper, SI p. S16); default NVT as in all pulls before 2026-12-16")
    q.add_argument("--update-fs", dest="update_fs", type=float, default=2.0,
                   help="fs between spring-centre updates (keep well below the ~16 fs spring period)")
    q.add_argument("--record-dA", dest="record_dA", type=float, default=0.02, help="output spacing in r0 (A)")
    q.add_argument("--chk-ps", dest="chk_ps", type=float, default=5.0,
                   help="ps between checkpoints (OUT.chk.npz); rerunning the same command resumes from it")
    a = p.parse_args()
    if a.cmd in ("check", "hbscan"):
        a.ml = "none"
    {"check": cmd_check, "scan": cmd_scan, "hbscan": cmd_hbscan, "equil": cmd_equil, "pull": cmd_pull}[a.cmd](a)


if __name__ == "__main__":
    main()
