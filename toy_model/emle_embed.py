"""Electrostatic embedding of the ML solute with EMLE (emle-engine, Zinovjev et al., JCTC 2024,
doi 10.1021/acs.jctc.4c00248), for smd_openmm.py --ml solute --embed electrostatic.

Mechanical embedding (the default, as in all runs before 2026-12-16): the MLIP gives the solute's own energy,
and the solute talks to water and cup through fixed force-field charges (RESP or AM1-BCC) plus Lennard-Jones.
Electrostatic embedding (this file): the MLIP still gives the solute's own energy, but the solute-environment
electrostatics come from EMLE, a model trained on QM/MM embedding energies. It predicts the solute's charge
density from its geometry (static term) and lets the water's point charges polarise it (induced term).
Lennard-Jones between solute and environment stays as in the force field.

How it is put into the OpenMM System:
  1. the solute's charges in the NonbondedForce are set to 0 (removes the force-field solute-environment
     Coulomb; solute-solute pairs are already excluded by openmm-ml),
  2. a TorchForce adds E_static + E_induced from emle.models.EMLE, with every non-ML atom as an MM point
     charge, minimum-image wrapped and smoothly switched off at `cutoff_A` (EMLE's own preprocessing).
EMLE's default model covers H, C, N, O, S. The MLIP itself still sees only the solute: water enters through
EMLE's electrostatics, not through MACE (that would need --ml all).

UNTESTED in MD as of 2026-12-16 (written without torch/openmm at hand). Run `smd_openmm.py check` and
`hbscan --embed electrostatic` on the cluster first: forces must match finite differences.
"""
from typing import Optional

import numpy as np
import torch

HARTREE_TO_KJ = 2625.4996394799


class EMLEEmbedding(torch.nn.Module):
    def __init__(self, ml_idx, mm_idx, atomic_numbers, mm_charges, cutoff_A, periodic, dtype=torch.float32,
                 device="cpu"):
        super().__init__()
        from emle.models import EMLE
        dev = torch.device(device)
        # EMLE caches its device and creates tensors on it inside forward(); OpenMM-Torch moves a scripted module
        # to the GPU without refreshing that cache, so build it on the device it will run on.
        self.emle = EMLE(method="electrostatic", cutoff=cutoff_A if periodic else None, dtype=dtype, device=dev)
        self.register_buffer("ml_idx", torch.tensor(ml_idx, dtype=torch.long, device=dev))
        self.register_buffer("mm_idx", torch.tensor(mm_idx, dtype=torch.long, device=dev))
        self.register_buffer("Z", torch.tensor(atomic_numbers, dtype=torch.long, device=dev))
        self.register_buffer("q_mm", torch.tensor(mm_charges, dtype=dtype, device=dev))
        self.periodic = periodic
        # constants live on the module: TorchScript cannot read Python globals such as HARTREE_TO_KJ
        self.hartree_to_kj = float(HARTREE_TO_KJ)

    def forward(self, positions: torch.Tensor, boxvectors: Optional[torch.Tensor] = None) -> torch.Tensor:
        # Compute on the device EMLE was built on, whatever device OpenMM hands the positions on (e.g. the
        # minimiser's CPU fallback context with a GPU-built module), and give the energy back on the caller's.
        dev = self.q_mm.device
        x = positions.to(device=dev, dtype=self.q_mm.dtype) * 10.0     # nm -> Angstrom
        xyz_qm = x.index_select(0, self.ml_idx)
        xyz_mm = x.index_select(0, self.mm_idx)
        if self.periodic and boxvectors is not None:
            cell = boxvectors.to(device=dev, dtype=self.q_mm.dtype) * 10.0
            e = self.emle(self.Z, self.q_mm, xyz_qm, xyz_mm, cell, 0, None, True, True)
        else:
            e = self.emle(self.Z, self.q_mm, xyz_qm, xyz_mm, None, 0, None, False, False)
        return e.sum().to(device=positions.device, dtype=positions.dtype) * self.hartree_to_kj


def add_emle_embedding(system, topology, ml_atoms, cutoff_A=12.0, double=False, device=None):
    """Switch the NonbondedForce charges of `ml_atoms` off and add the EMLE TorchForce. Call after openmm-ml
    has built the mixed system. Returns the TorchForce."""
    import openmm as mm
    from openmm import unit
    from openmmtorch import TorchForce
    nb = [f for f in system.getForces() if isinstance(f, mm.NonbondedForce)]
    assert len(nb) == 1, "expected one NonbondedForce"
    nb = nb[0]
    ml = sorted(ml_atoms); mls = set(ml)
    mm_idx = [i for i in range(system.getNumParticles()) if i not in mls]
    q = [nb.getParticleParameters(i)[0].value_in_unit(unit.elementary_charge) for i in mm_idx]
    for i in ml:
        _, sig, eps = nb.getParticleParameters(i)
        nb.setParticleParameters(i, 0.0, sig, eps)
    for k in range(nb.getNumExceptions()):                     # e.g. scaled 1-4 pairs that touch the ML region
        i, j, qq, sig, eps = nb.getExceptionParameters(k)
        if (i in mls or j in mls) and qq.value_in_unit(unit.elementary_charge ** 2) != 0.0:
            nb.setExceptionParameters(k, i, j, 0.0, sig, eps)
    Z = [a.element.atomic_number for a in topology.atoms() if a.index in mls]
    assert set(Z) <= {1, 6, 7, 8, 16}, f"EMLE's default model has no parameters for elements {set(Z)}"
    periodic = system.usesPeriodicBoundaryConditions()
    if device is None:
        device = "cuda" if torch.cuda.is_available() else "cpu"
    module = EMLEEmbedding(ml, mm_idx, Z, q, cutoff_A, periodic, torch.float64 if double else torch.float32, device)
    f = TorchForce(torch.jit.script(module))
    f.setUsesPeriodicBoundaryConditions(periodic)
    system.addForce(f)
    return f
