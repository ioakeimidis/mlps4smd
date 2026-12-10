"""Steered MD of the acetonitrile / NH3 methane-cup model, following Schmidtke et al. 2011 (SI pp. S14-S16).

Two stages, run in this order:

  python smd_openmm.py equil --prmtop system.prmtop --inpcrd system.inpcrd --outdir eq --platform CPU --threads 8
  python smd_openmm.py pull  --prmtop system.prmtop --snapshot eq/snap_00.npz --seed 1 --out work_00.csv --platform CPU --threads 8

Add --quick to either stage for a short smoke test that prints the speed in ns/day.

NOT TESTED against a real OpenMM install. Differences from the paper are listed in README_smd.txt.
"""
import argparse, time, os
import numpy as np
import openmm as mm
import openmm.app as app
from openmm import unit

K_PER_KCAL_A2 = 418.4        # kJ/mol/nm^2 per (kcal/mol/A^2)
KJ_PER_KCAL = 4.184
KB_KJ = 0.0083144626         # kJ/mol/K


def make_platform(a):
    if a.platform == "CPU":
        return mm.Platform.getPlatformByName("CPU"), {"Threads": str(a.threads)}
    if a.platform == "CUDA":
        return mm.Platform.getPlatformByName("CUDA"), {"Precision": "mixed"}
    return mm.Platform.getPlatformByName(a.platform), {}


def build_system(prmtop_file, cutoff_A=8.0):
    top = app.AmberPrmtopFile(prmtop_file)
    system = top.createSystem(nonbondedMethod=app.PME,
                              nonbondedCutoff=cutoff_A * unit.angstrom,
                              constraints=app.HBonds, rigidWater=True)
    return top, system


def classify(topology):
    """Atom indices by residue name. Uses residue and atom NAMES, not elements."""
    d = dict(cap=[], ccn=[], nh3=[], heavy_dry=[], water_O=[], nitN=None, ammN=None)
    for res in topology.residues():
        for at in res.atoms():
            if res.name in ("WAT", "HOH"):
                if at.name.startswith("O"):
                    d["water_O"].append(at.index)
                continue
            if res.name == "CH4":
                d["cap"].append(at.index); d["heavy_dry"].append(at.index)
            elif res.name == "CCN":
                d["ccn"].append(at.index)
                if at.name[0] in "CN": d["heavy_dry"].append(at.index)
                if at.name == "N1": d["nitN"] = at.index
            elif res.name == "NH3":
                d["nh3"].append(at.index)
                if at.name[0] in "CN": d["heavy_dry"].append(at.index)
                if at.name == "N1": d["ammN"] = at.index
    assert len(d["cap"]) > 0 and d["nitN"] is not None and d["ammN"] is not None, \
        "Could not find residues CH4 / CCN / NH3 with atom N1 in the topology"
    return d


def add_position_restraint(system, indices, ref_nm, pname):
    f = mm.CustomExternalForce(f"0.5*{pname}*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
    f.addGlobalParameter(pname, 0.0)
    for p in ("x0", "y0", "z0"):
        f.addPerParticleParameter(p)
    for i in indices:
        f.addParticle(i, [float(ref_nm[i][0]), float(ref_nm[i][1]), float(ref_nm[i][2])])
    system.addForce(f)


def box_lengths_nm(state):
    bv = state.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.nanometer)
    return np.array([bv[0][0], bv[1][1], bv[2][2]])


def min_image(dv, L):
    return dv - L * np.round(dv / L)


# ------------------------------------------------------------------ stage 1
def cmd_equil(a):
    os.makedirs(a.outdir, exist_ok=True)
    top, system = build_system(a.prmtop)
    crd = app.AmberInpcrdFile(a.inpcrd)
    ids = classify(top.topology)
    ref = np.array(crd.positions.value_in_unit(unit.nanometer))
    add_position_restraint(system, ids["heavy_dry"], ref, "kr")      # all C and N atoms, as in the paper
    plat, props = make_platform(a)
    dt = 0.002
    integ = mm.LangevinMiddleIntegrator(200 * unit.kelvin, 6 / unit.picosecond, dt * unit.picoseconds)
    integ.setRandomNumberSeed(a.seed)
    sim = app.Simulation(top.topology, system, integ, plat, props)
    sim.context.setPositions(crd.positions)
    if crd.boxVectors is not None:
        sim.context.setPeriodicBoxVectors(*crd.boxVectors)

    # minimisation, restraint 100 kcal/mol/A^2 (OpenMM L-BFGS instead of Amber steepest descent)
    sim.context.setParameter("kr", 100 * K_PER_KCAL_A2)
    sim.minimizeEnergy(maxIterations=5000)
    sim.context.setVelocitiesToTemperature(200 * unit.kelvin, a.seed)
    sim.context.setParameter("kr", 10 * K_PER_KCAL_A2)

    heat1_ps, heat2_ps = (2.0, 2.5) if a.quick else (20.0, 25.0)
    prod_ps = 10.0 if a.quick else 1000.0
    t0 = time.time(); steps_done = 0

    n = 20                                            # 200 -> 250 K, constant volume
    per = int(round(heat1_ps / n / dt))
    for i in range(n):
        integ.setTemperature((200 + 50 * (i + 1) / n) * unit.kelvin)
        sim.step(per); steps_done += per

    system.addForce(mm.MonteCarloBarostat(1 * unit.bar, 250 * unit.kelvin, 25))   # isotropic by default
    sim.context.reinitialize(preserveState=True)
    sim.context.setParameter("kr", 10 * K_PER_KCAL_A2)
    per = int(round(heat2_ps / n / dt))
    for i in range(n):                                # 250 -> 300 K, constant pressure
        T = 250 + 50 * (i + 1) / n
        integ.setTemperature(T * unit.kelvin)
        sim.context.setParameter(mm.MonteCarloBarostat.Temperature(), T * unit.kelvin)
        sim.step(per); steps_done += per

    nsnap = 20                                        # production, 20 evenly spaced snapshots
    per = int(round(prod_ps / nsnap / dt))
    for k in range(nsnap):
        sim.step(per); steps_done += per
        st = sim.context.getState(getPositions=True, getVelocities=True)
        np.savez(os.path.join(a.outdir, f"snap_{k:02d}.npz"),
                 pos=st.getPositions(asNumpy=True).value_in_unit(unit.nanometer),
                 vel=st.getVelocities(asNumpy=True).value_in_unit(unit.nanometer / unit.picosecond),
                 box=st.getPeriodicBoxVectors(asNumpy=True).value_in_unit(unit.nanometer))
        d = (np.array(st.getPositions(asNumpy=True).value_in_unit(unit.nanometer))[ids["ammN"]]
             - np.array(st.getPositions(asNumpy=True).value_in_unit(unit.nanometer))[ids["nitN"]])
        print(f"snapshot {k:02d}: N...N = {10*np.linalg.norm(d):.2f} A", flush=True)
    el = time.time() - t0
    print(f"speed: {steps_done*dt/1000/(el/86400):.1f} ns/day  ({steps_done*dt:.0f} ps in {el:.0f} s)")


# ------------------------------------------------------------------ stage 2
def cmd_pull(a):
    top, system = build_system(a.prmtop)
    ids = classify(top.topology)
    snap = np.load(a.snapshot)
    pos, vel, box = snap["pos"], snap["vel"], snap["box"]
    fixed = ids["cap"] + ids["ccn"]                   # binding site held in place (stiff restraint, not mass 0)
    add_position_restraint(system, fixed, pos, "kfix")
    r_start, r_end = a.r_start / 10.0, a.r_end / 10.0
    spring = mm.CustomBondForce("0.5*ksmd*(r-r0)^2")
    spring.addGlobalParameter("ksmd", a.k * K_PER_KCAL_A2)
    spring.addGlobalParameter("r0", r_start)
    spring.addBond(ids["ammN"], ids["nitN"], [])
    system.addForce(spring)

    plat, props = make_platform(a)
    integ = mm.LangevinMiddleIntegrator(300 * unit.kelvin, 6 / unit.picosecond, a.dt * unit.picoseconds)
    integ.setRandomNumberSeed(a.seed)
    sim = app.Simulation(top.topology, system, integ, plat, props)
    sim.context.setPeriodicBoxVectors(*box)
    sim.context.setPositions(pos)
    sim.context.setVelocities(vel)
    sim.context.setParameter("kfix", 1000 * K_PER_KCAL_A2)

    ps = 20.0 if a.quick else a.ps
    nsteps = int(round(ps / a.dt))
    chunk = a.chunk
    nchunks = nsteps // chunk
    k = a.k * K_PER_KCAL_A2
    W = 0.0                                           # kJ/mol
    rows = []
    wO = np.array(ids["water_O"])
    t0 = time.time()
    for c in range(nchunks):
        r0_old = r_start + (r_end - r_start) * c / nchunks
        r0_new = r_start + (r_end - r_start) * (c + 1) / nchunks
        st = sim.context.getState(getPositions=True)
        x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer)
        r = np.linalg.norm(x[ids["ammN"]] - x[ids["nitN"]])
        # work of moving the spring centre at fixed configuration (exact for Jarzynski)
        W += 0.5 * k * ((r - r0_new) ** 2 - (r - r0_old) ** 2)
        sim.context.setParameter("r0", r0_new)
        if c % a.record_every == 0:
            L = box_lengths_nm(st)
            dv = min_image(x[wO] - x[ids["nitN"]], L)
            nwat = int(np.sum(np.linalg.norm(dv, axis=1) < 0.34))
            rows.append((10 * r0_old, W / KJ_PER_KCAL, 10 * r, nwat))
        sim.step(chunk)
    st = sim.context.getState(getPositions=True)
    x = st.getPositions(asNumpy=True).value_in_unit(unit.nanometer)
    r = np.linalg.norm(x[ids["ammN"]] - x[ids["nitN"]])
    rows.append((10 * r_end, W / KJ_PER_KCAL, 10 * r, -1))
    np.savetxt(a.out, np.array(rows), delimiter=",", header="r0_A,work_kcal,r_A,n_water_3p4A",
               comments="", fmt=["%.4f", "%.4f", "%.4f", "%d"])
    el = time.time() - t0
    print(f"wrote {a.out}: {len(rows)} rows, final work {W/KJ_PER_KCAL:.2f} kcal/mol")
    print(f"speed: {nchunks*chunk*a.dt/1000/(el/86400):.1f} ns/day  ({nchunks*chunk*a.dt:.0f} ps in {el:.0f} s)")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("equil", "pull"):
        s = sub.add_parser(name)
        s.add_argument("--prmtop", required=True)
        s.add_argument("--platform", default="CPU", choices=["CPU", "CUDA", "OpenCL", "Reference"])
        s.add_argument("--threads", type=int, default=8)
        s.add_argument("--seed", type=int, default=1)
        s.add_argument("--quick", action="store_true", help="short smoke test")
    e = sub.choices["equil"]
    e.add_argument("--inpcrd", required=True); e.add_argument("--outdir", default="eq")
    q = sub.choices["pull"]
    q.add_argument("--snapshot", required=True); q.add_argument("--out", default="work.csv")
    q.add_argument("--ps", type=float, default=1000.0, help="pull length in ps (paper: 1000)")
    q.add_argument("--r-start", dest="r_start", type=float, default=7.0)
    q.add_argument("--r-end", dest="r_end", type=float, default=2.5)
    q.add_argument("--k", type=float, default=5000.0, help="kcal/mol/A^2 (paper: 5000)")
    q.add_argument("--dt", type=float, default=0.001, help="ps; 1 fs because the spring is very stiff")
    q.add_argument("--chunk", type=int, default=100, help="MD steps between spring-centre updates")
    q.add_argument("--record-every", dest="record_every", type=int, default=10)
    a = p.parse_args()
    {"equil": cmd_equil, "pull": cmd_pull}[a.cmd](a)


if __name__ == "__main__":
    main()
