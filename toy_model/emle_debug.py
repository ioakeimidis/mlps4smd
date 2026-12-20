"""Test the EMLE embedding module (emle_embed.py) on its own, outside OpenMM, so that an error shows as a Python
traceback instead of a segfault inside OpenMM-Torch. Each case runs in its own process, so one crash does not
hide the others. Energies in kJ/mol; forces from autograd. Needs env openmmml-emle and a GPU node.

Run from a build folder (one line, on portal03):
  cd build_R10_100 && sbatch -p iqtc10_g1819.q --qos=iqtc10_g1819_g21 --gres=gpu:1 -c 2 --mem=16G -t 0:30:00 --exclude=nodeg15 -J emle_dbg -o emle_dbg_%j.out --wrap '. /etc/profile; module load anaconda/2025.06; source "$(conda info --base)/etc/profile.d/conda.sh"; conda activate openmmml-emle; $CONDA_PREFIX/bin/python ../emle_debug.py'
or inside an srun session, from the build folder:  $CONDA_PREFIX/bin/python ../emle_debug.py
"""
import os, subprocess, sys

CASES = ["cpu-eager", "cpu-script", "cuda-eager", "cuda-script", "mixed-script"]   # mixed: GPU module, CPU positions


def run_case(case):
    import torch
    import openmm.app as app
    from openmm import unit
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from emle_embed import EMLEEmbedding
    prm = app.AmberPrmtopFile("system.prmtop")
    crd = app.AmberInpcrdFile("system.inpcrd")
    system = prm.createSystem(nonbondedMethod=app.PME, nonbondedCutoff=0.8 * unit.nanometer)
    nb = [f for f in system.getForces() if f.__class__.__name__ == "NonbondedForce"][0]
    ml = [a.index for a in prm.topology.atoms() if a.residue.name in ("CCN", "NH3")]
    mls = set(ml)
    mm_idx = [i for i in range(system.getNumParticles()) if i not in mls]
    q = [nb.getParticleParameters(i)[0].value_in_unit(unit.elementary_charge) for i in mm_idx]
    Z = [a.element.atomic_number for a in prm.topology.atoms() if a.index in mls]
    dev, mode = case.split("-")
    pos_dev = dev
    if dev == "mixed":                       # as in OpenMM's minimiser CPU fallback: module on GPU, positions on CPU
        dev, pos_dev = "cuda", "cpu"
    if dev == "cuda" and not torch.cuda.is_available():
        print(f"{case}: skipped (no CUDA)"); return
    module = EMLEEmbedding(ml, mm_idx, Z, q, 12.0, True, torch.float32, dev)
    if mode == "script":
        module = torch.jit.script(module)
    pos = torch.tensor(crd.positions.value_in_unit(unit.nanometer), dtype=torch.float32, device=pos_dev,
                       requires_grad=True)
    box = torch.tensor(crd.boxVectors.value_in_unit(unit.nanometer), dtype=torch.float32, device=pos_dev)
    e = module(pos, box)
    e.backward()
    f = -pos.grad
    fml = f[ml].norm(dim=1)
    print(f"{case}: E = {e.item():.3f} kJ/mol, ML atoms {len(ml)}, MM atoms {len(mm_idx)}, "
          f"max |F| on ML atoms {fml.max().item():.1f} kJ/mol/nm, finite {bool(torch.isfinite(f).all())}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_case(sys.argv[1])
        sys.exit(0)
    for c in CASES:
        r = subprocess.run([sys.executable, os.path.abspath(__file__), c], capture_output=True, text=True)
        out = [l for l in (r.stdout + r.stderr).splitlines() if "Warning" not in l and "warn" not in l]
        status = "OK" if r.returncode == 0 else f"FAILED (exit {r.returncode}, negative = signal)"
        print(f"=== {c}: {status}")
        print("\n".join(out[-12:]))
