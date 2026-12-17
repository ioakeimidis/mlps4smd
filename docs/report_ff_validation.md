# Reproducing the force-field steered-MD results of Schmidtke et al. (2011)

2026-12-17 · Georgios Ioakeimidis

(Copy of the shared report doc, https://claude.ai/artifact/PybEtPpTSL9EhkKfN8WDLQ, saved 2026-12-17.)

## Summary

The force-field steered-MD results of Schmidtke et al. (JACS 2011, 133, 18903) are reproduced within the paper's own noise of about 0.1 kcal/mol. The decisive changes were RESP charges, all-atom methane in the cup, and a heavy cup restraint during the pulls.

- With Amber, all-atom methane, RESP charges and a cup restraint of 500 kcal/mol/Å², both barriers and the exposed bound minimum match SI Table S6 within 0.06 kcal/mol.
- The buried-minus-exposed barrier difference, the shielding signal the paper is about, is 0.25 ± 0.08 kcal/mol against the paper's 0.29. With the earlier one-site methane it was 0.08 ± 0.04.
- OpenMM on the same topology agrees with Amber within 0.05 kcal/mol for the buried system, so OpenMM is a valid force-field reference for the ML runs.
- The paper's first author confirmed the two key assumptions: the methanes had hydrogens, and the cup was held by heavy restraints during the pulls.

The protocol is now validated for the force field. The MACE-OFF23 runs (ML/MM) start from it.

## Aim and model

The aim is a validated force-field baseline for testing machine-learned interatomic potentials on water-shielded hydrogen bonds. Before any ML result can be trusted, the force-field numbers of the original paper must be reproduced.

The paper's toy model is an artificial binding site:

- an acetonitrile molecule (the hydrogen-bond acceptor, its nitrile N) at the bottom of a half-sphere cup of 18 methane molecules, radius 10 Å;
- an ammonia molecule (the donor) that is pulled from 7.0 to 2.5 Å (N···N distance) towards the nitrile, through TIP3P water;
- two variants that differ only in how deep the nitrile sits: R10_100 (nitrile in line with the cup wall, buried) and R10_080 (nitrile protruding 2 Å towards the sphere centre, exposed).

The paper's finding is that the buried hydrogen bond is protected by a larger free-energy barrier, because water must be stripped from it first. The target numbers are the 300 K values of SI Table S6: bound minimum, barrier and barrier top for both systems.

## Protocol as run

The validated protocol follows SI p. S16 step by step. Amber restraint weights w are in Amber's convention, energy = w·Δr².

**System.** Cup coordinates from the paper's Box S3 (one C per methane); tleap adds the methane hydrogens. GAFF parameters, with the 2006 (Amber 9) Lennard-Jones depth for the nitrile carbon (ε = 0.086 kcal/mol). RESP charges (HF/6-31G*) for all three molecules. TIP3P water, 10 Å margin, about 3,850 atoms.

| molecule | RESP charges (e) |
| --- | --- |
| acetonitrile | N −0.511, C(nitrile) +0.450, C(methyl) −0.411, H +0.158 |
| ammonia | N −1.102, H +0.368 |
| methane | C −0.457, H +0.114 |

**Run.**

1. Minimisation: 5000 steps of steepest descent, C and N atoms restrained at w = 100.
2. Heating 200 → 250 K, 20 ps, constant volume, w = 10 on C and N.
3. Heating to 300 K, 25 ps, constant pressure, w = 10.
4. Production: 1 ns at 300 K, w = 10; 20 equally spaced snapshots.
5. Pulls: from each snapshot, the ammonia N is pulled 7.0 → 2.5 Å in 1 ns (Amber jar=1, rk2 = 5000), constant pressure, Langevin thermostat (γ = 6 ps⁻¹). The cup and acetonitrile are restrained to their starting positions at w = 500 (all atoms).
6. Analysis: Jarzynski average of the 20 work curves on a 0.02 Å grid, 500 half-set bootstraps; barrier = highest interior peak minus the bound minimum (searched at r ≤ 3.6 Å).

Engine: Amber 26 pmemd.cuda on one RTX 3080 (about 3–4 h per system). The paper used Amber 9.

## Changes from the first setup

The charges and the all-atom methane mattered most; the cup restraint during the pulls fine-tuned the shielding signal. The first setup used one-site methane with TraPPE-like parameters, AM1-BCC charges and 200 ps pulls in OpenMM.

| change | from → to | effect |
| --- | --- | --- |
| methane size (one-site) | TraPPE-like → Amber CT | the cup no longer pushes itself open (C–C spacing 3.42 → 3.05 Å) |
| restraint convention | half the paper's weights → the paper's | part of the line above |
| run length | 200 ps pulls → 1 ns production + 20 × 1 ns pulls | the buried barrier became robust (found in 94–96% of bootstraps) |
| solute charges | AM1-BCC → RESP (HF/6-31G*) | all four Table S6 numbers within ~0.1; barrier order now as in the paper |
| methane model | one-site → all-atom CH₄ with RESP charges | buried barrier 0.39 → 0.55 (paper 0.56); contrast 0.08 → 0.18 |
| nitrile carbon LJ depth | 0.21 (GAFF since 2007) → 0.086 (Amber 9) | changed together with the methane; not tested alone |
| engine | OpenMM → Amber pmemd.cuda | no effect in R10_100 (see Engine check) |
| cup restraint in the pulls | w = 100 → 500 (author: "quite heavy") | contrast 0.18 → 0.25 |
| Amber input details | invalid atom mask fixed; steepest descent only; constant pressure in the pulls | inputs now match SI p. S16 |

The methane model, the nitrile LJ depth and the engine changed in one step (run A); the OpenMM run on the same topology (run B) separates the engine from the model.

## Results against SI Table S6

With all-atom methane and a cup restraint of w = 500, the shielding contrast is 0.25 ± 0.08 kcal/mol, within one standard deviation of the paper's 0.29.

![Shielding contrast by setup](figures/fig4_contrast_vs_si.png)

*Jarzynski analysis of 20 × 1 ns pulls per system (60 for one-site); paper value from SI Table S6, 300 K.*

The energy levels behind the contrast (kcal/mol, 300 K; the bound minimum and the barrier top are relative to the unbound state):

| setup | R10_100 min | R10_100 barrier | R10_100 top | R10_080 min | R10_080 barrier | R10_080 top |
| --- | --- | --- | --- | --- | --- | --- |
| **paper (SI Table S6)** | **0.58** | **0.56** | **1.15** | **0.27** | **0.27** | **0.54** |
| one-site methane, OpenMM, 60 pulls | 0.69 | 0.39 ± 0.03 | 1.08 | 0.24 | 0.31 ± 0.02 | 0.55 |
| all-atom, Amber, w = 100 | 0.87 | 0.55 ± 0.06 | 1.42 | 0.30 | 0.37 ± 0.03 | 0.67 |
| all-atom, Amber, w = 200 | 0.69 | 0.62 ± 0.05 | 1.31 | 0.26 | 0.38 ± 0.04 | 0.64 |
| all-atom, Amber, w = 500 (adopted) | 0.77 | 0.55 ± 0.07 | 1.32 | 0.33 | 0.30 ± 0.03 | 0.63 |

Barrier positions: 3.70–3.79 Å for R10_100 and 4.08–4.25 Å for R10_080 in the all-atom runs (paper: about 4.0 Å for R10_100). The bound states sit at 3.1–3.2 Å. Dissipated work is 0.07–0.21 kcal/mol, below kT (0.60), so the pulls are slow enough for the Jarzynski estimate.

## Engine check: OpenMM against Amber

OpenMM on the same all-atom topology reproduces Amber within 0.05 kcal/mol for R10_100; for R10_080 the barrier agrees within noise, but the bound minimum is 0.22 kcal/mol lower. The MACE runs must use OpenMM, so this check decides whether OpenMM can serve as their force-field reference.

OpenMM settings: the Amber prmtop's own charges and LJ parameters, paper spring (rk2 5000, written as k = 10000 in OpenMM's ½ k convention), constant pressure during the pulls. The cup carbons and nitrile C/N are restrained at the equivalent of w = 500; unlike Amber, the methane hydrogens are free.

| kcal/mol | R10_100 OpenMM | R10_100 Amber w 500 | R10_080 OpenMM | R10_080 Amber w 500 |
| --- | --- | --- | --- | --- |
| bound minimum | 0.73 | 0.77 | 0.11 | 0.33 |
| barrier | 0.54 ± 0.05 | 0.55 ± 0.07 | 0.36 ± 0.03 | 0.30 ± 0.03 |
| barrier position (Å) | 3.71 | 3.70 | 4.46 | 4.16 |
| top | 1.27 | 1.32 | 0.47 | 0.63 |

The paper's R10_080 minimum (0.27) lies between the two engines. Candidate causes of the R10_080 gap: the free methane hydrogens in OpenMM, the different barostats (Monte Carlo vs Berendsen), and noise in the minimum, which is not bootstrapped. The gap is small next to the 0.5–1 kcal/mol changes MACE produced in earlier rounds, so OpenMM is accepted as the reference.

In OpenMM equilibration the all-atom cup opens slightly: carbon spacing 3.01 → 3.27 Å, mean methane shift 0.50 Å, nitrile N to its six nearest carbons 3.18 → 3.41 Å (R10_100). The same opening (3.27 Å) appears in an Amber minimisation, so both engines relax the overlapping hydrogens the same way.

## Remaining differences and caveats

The R10_100 energy levels stay about 0.2 kcal/mol above the paper (minimum 0.77 vs 0.58, top 1.32 vs 1.15), although its barrier height matches. This is about the size of the paper's own scatter: its R10_100 minimum moves from 0.46 to 0.58 between 290 and 300 K.

- **Statistics.** We ran 20 pulls per system; the paper's Table S6 used 100 per temperature. Our contrast carries ±0.08.
- **Changes made together.** Methane model, nitrile LJ depth and engine changed in one step. The engine check separates the engine; the nitrile LJ depth was not tested on its own.
- **Restraint weight.** The SI gives no weight for the pulls ("constrained"). The first author recalled "quite heavy" restraints with a 5 or a 2 in the number; 200 and 500 give nearly the same contrast (0.24, 0.25).
- **SI inconsistency.** The SI text says R10_080 shows no transition state, yet Table S6 lists a barrier of 0.27 for it. We compare with the table.
- **Engine and version.** Amber 26 pmemd.cuda instead of Amber 9 sander; the same force field and algorithms, different code and random numbers.

Author's input (Peter Schmidtke, first author, by message on 2026-12-17): the methanes were "real methanes with hydrogens"; the cup atoms were restrained with "quite heavy restraints"; "the signal was sensitive to these factors".

## Next steps: MACE-OFF23 on the validated protocol

The ML runs reuse the validated systems and protocol in OpenMM, so their difference from the force-field run (B) isolates the ML potential.

| run | what changes from B | status |
| --- | --- | --- |
| C: mechanical embedding | MACE-OFF23 small computes acetonitrile and ammonia; their interaction with water stays with the RESP point charges | equilibration running; then 10 × 1 ns pulls per system (about 80 GPU-h) |
| D: electrostatic embedding | as C, but the solute–water electrostatics come from EMLE, a model trained on quantum chemistry, and the water polarises the solute | code written, not yet tested; needs a force check and a gas-phase H-bond scan before any MD |

In neither run does MACE compute the water itself; that would need water on the ML potential (`--ml all`), shelved for its cost (about 220 GPU-h for 10 pulls × 2 systems).

An earlier round with the old one-site cup showed that, with mechanical embedding, the ML/MM result depends on the MM charges at the level of 0.5–1 kcal/mol. Runs C and D test this on the validated cup.

## Files, scripts and sources

All inputs, scripts and analysed numbers are in the project repository (private), branch `claude/paper-replication`, [pull request #57](https://github.com/ioakeimidis/mlps4smd/pull/57). Trajectories and raw work files stay on the cluster.

| file | what it holds |
| --- | --- |
| `docs/replication_plan.md` | all runs and readings in this report, with dates |
| `docs/paper_protocol_notes.md` | what the paper and SI specify, with page numbers |
| `toy_model/build_system.sh` | builds the systems (`METHANE=aa RESP_JSON=resp_charges.json`) |
| `toy_model/resp_charges.py`, `resp_charges.json` | RESP fit and charges |
| `toy_model/slurm_amber.sh`, `run_amber_protocol.sh` | the Amber protocol on the cluster (`full`, `rewt` with `PULL_WT`) |
| `toy_model/smd_openmm.py` | OpenMM and ML/MM pipeline |
| `toy_model/jarzynski.py` | Jarzynski profile and bootstrap |

Reference: P. Schmidtke, F. J. Luque, J. B. Murray, X. Barril, "Shielded hydrogen bonds as structural determinants of binding kinetics", [J. Am. Chem. Soc. 2011, 133, 18903](https://doi.org/10.1021/ja207494u), and its Supporting Information.

AI use: the scripts, analyses and this report were written with help from Claude (Anthropic). All simulations were run on the group's cluster, and every number here comes from those runs.
