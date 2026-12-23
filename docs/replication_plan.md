# Replicating Schmidtke et al. exactly: diagnosis and plan (2026-12-16)

Read docs/paper_protocol_notes.md first (what the paper and SI say). This file says what we think went wrong,
what was tested locally today, and which runs come next.

## Where we stand

60 RESP pulls of 1 ns (OpenMM, one-site Amber-CT methane, paper protocol) against SI Table S6 at 300 K:

| kcal/mol | R10_100 ours | paper | R10_080 ours | paper |
|---|---|---|---|---|
| bound min | 0.69 | 0.58 | 0.24 | 0.27 |
| top (min + barrier) | 1.08 | 1.15 | 0.55 | 0.54 |
| barrier | 0.39 +/- 0.03 | 0.56 | 0.31 +/- 0.02 | 0.27 |
| contrast | 0.08 +/- 0.04 | 0.29 | | |

Five of the six numbers are within 0.1 of the paper, which is about the paper's own noise (Table S6 jumps by
0.1 between neighbouring temperatures). What does not match is the shielding contrast: our buried pocket is not
buried enough. Large rigid one-site methanes overshoot it (0.66). So the cup is the prime suspect.

## Run A result (2026-12-17): Amber, all-atom methane, RESP incl. CH4, c1 epsilon 0.086

pmemd.cuda (module amber/26, RTX 3080, toy_model/slurm_amber.sh full), paper protocol, 20 x 1 ns pulls per
system, jarzynski.py (500 half-set bootstraps). Dissipation 0.15 (R10_100) and 0.10 (R10_080), well below kT.

| kcal/mol, A | R10_100 run A | OpenMM one-site (60) | paper | R10_080 run A | OpenMM one-site (60) | paper |
|---|---|---|---|---|---|---|
| bound min | 0.87 at 3.12 | 0.69 | 0.58 | 0.30 at 3.20 | 0.24 | 0.27 |
| barrier | **0.55 +/- 0.06** | 0.39 +/- 0.03 | **0.56** | 0.37 +/- 0.03 | 0.31 +/- 0.02 | 0.27 |
| position | 3.73 +/- 0.04 | 3.68 | ~4.0 | 4.25 +/- 0.21 | 4.44 | |
| top (min + barrier) | 1.42 | 1.08 | 1.15 | 0.67 | 0.55 | 0.54 |
| contrast (100 - 080) | **0.18 +/- 0.07** | 0.08 +/- 0.04 | **0.29** | | | |

Readings (Claude, 2026-12-17):
- The buried barrier now matches the paper (0.55 vs 0.56) and the contrast doubles towards the paper's value
  (0.18 +/- 0.07 vs 0.29, 1.6 SD apart; the paper's own contrast moves 0.39 -> 0.15 between 280 and 340 K).
- Not everything improved: the R10_100 levels moved up by ~0.3 (min 0.87 vs 0.58, top 1.42 vs 1.15), the
  R10_080 barrier is 0.1 high. Bound states sit at the same distance (3.1-3.2 A).
- Several things changed at once vs the OpenMM one-site runs: methane model, c1 epsilon, engine (pmemd.cuda,
  Berendsen barostat during pulls, no spring pre-equilibration), restraint details. Run B (OpenMM on these
  exact prmtops) separates the model from the engine; if B matches A, the methane model is the cause and
  OpenMM is fine for the MACE runs.

## Answer from the first author (2026-12-17, personal communication)

- Methanes were all-atom ("real methanes with hydrogens"): confirms the all-atom build.
- The cup was held by "quite heavy" positional restraints during the pulls (not frozen). He remembers a 5 or a
  2 in the weight but not the zeros (so 500 / 50 or 200 / 20; "heavy" suggests 500 or 200). Our run A used 100.
- "The signal was sensitive to these factors." Everything else: SI p. S16.
- Test: same run A equilibration, pulls again with the cup restraint at 500 and at 200
  (PULL_WT=500 sbatch ../slurm_amber.sh rewt), results in build_R10_*_aa_w500 / _w200.

## Cup restraint during the pulls (2026-12-17, Amber pmemd.cuda, same run A snapshots, 20 x 1 ns each)

Restraint on all cup + nitrile atoms (H included), Amber weight w (E = w*dr^2), reference = pull start.

| w | R10_100 min | barrier | top | R10_080 min | barrier | top | contrast |
|---|---|---|---|---|---|---|---|
| 100 (run A) | 0.87 | 0.55 +/- 0.06 | 1.42 | 0.30 | 0.37 +/- 0.03 | 0.67 | 0.18 +/- 0.07 |
| 200 | 0.69 | 0.62 +/- 0.05 | 1.31 | 0.26 | 0.38 +/- 0.04 | 0.64 | 0.24 +/- 0.06 |
| 500 | 0.77 | 0.55 +/- 0.07 | 1.32 | 0.33 | 0.30 +/- 0.03 | 0.63 | 0.25 +/- 0.08 |
| SI Table S6 | 0.58 | 0.56 | 1.15 | 0.27 | 0.27 | 0.54 | 0.29 |

Positions: R10_100 3.70-3.79, R10_080 4.08-4.25. Dissipation 0.07-0.21, below kT.

Readings (Claude, 2026-12-17):
- With all-atom methane and a heavy restraint (w = 500, the author's "5"), the force-field protocol reproduces
  Table S6 within the paper's own noise (~0.1; Table S6 moves 0.1 between neighbouring temperatures): R10_080
  0.33/0.30 vs 0.27/0.27, R10_100 barrier 0.55 vs 0.56, contrast 0.25 +/- 0.08 vs 0.29. Only the R10_100 levels
  stay ~0.2 high (min 0.77 vs 0.58, top 1.32 vs 1.15).
- Differences between w = 100, 200 and 500 are at the noise level except the contrast trend (0.18 -> 0.25);
  the all-atom methane was the main change (one-site contrast 0.08).
- Protocol adopted as the force-field reference: all-atom methane, RESP (CCN, NH3, CH4), w = 500.
- NOTE for run B: smd_openmm.py pulls restrain the cup CARBONS and nitrile C/N with k = 1000 (0.5*k), i.e.
  Amber w = 500 on heavy atoms only; methane H are free. So B compares with the w = 500 column, not run A.

## Run B result (2026-12-17): OpenMM on the same all-atom prmtops, 20 x 1 ns

`--ml none --cup-lj prmtop --charges prmtop --k 10000 --npt --ps 1000`; cup carbons + nitrile C/N restrained at
k = 1000 (0.5*k) = Amber w 500, methane H free. Compared with Amber w = 500 (same restraint on heavy atoms).

| kcal/mol, A | R10_100 OpenMM | Amber w500 | paper | R10_080 OpenMM | Amber w500 | paper |
|---|---|---|---|---|---|---|
| bound min | 0.73 at 3.12 | 0.77 | 0.58 | 0.11 at 3.20 | 0.33 | 0.27 |
| barrier | 0.54 +/- 0.05 | 0.55 +/- 0.07 | 0.56 | 0.36 +/- 0.03 | 0.30 +/- 0.03 | 0.27 |
| position | 3.71 +/- 0.02 | 3.70 | ~4.0 | 4.46 +/- 0.38 | 4.16 | |
| top | 1.27 | 1.32 | 1.15 | 0.47 | 0.63 | 0.54 |
| contrast | 0.18 +/- 0.06 | 0.25 +/- 0.08 | 0.29 | | | |

Dissipation 0.19 (R10_100), 0.12 (R10_080).

Readings (Claude, 2026-12-17):
- R10_100: OpenMM and Amber agree within 0.05 everywhere. The engine is not an issue there.
- R10_080: barrier within 1.5 SD (0.36 vs 0.30), but the bound minimum is 0.22 lower in OpenMM, and the paper
  lies between the two. Candidates: free methane H in OpenMM (restrained in Amber), Monte Carlo vs Berendsen
  barostat, noise in the minimum (not bootstrapped). Not resolved; small compared with the ML effects seen so
  far (0.5-1 kcal/mol).
- Conclusion: OpenMM on the all-atom prmtop is an acceptable force-field reference for the MACE runs (C, D), which
  run in OpenMM with exactly these settings, so C - B isolates the MLIP.

## Run C result (2026-12-19): MACE-OFF23 small on the solute, mechanical embedding, same prmtops as run B

10 x 1 ns pulls per system (even snapshots of eq_aa_solute), --k 10000 --npt, RESP from the prmtop;
analysis `SUFFIX=_aa sbatch slurm_analyse.sh aa aasolute`; profiles in docs/profiles/*/profile_aasolute.csv.
Values read from the profile CSVs (dG relative to 7.0 A; waters within 3.4 A of the nitrile N in brackets):

| | well | barrier top | top - well | dissipation |
|---|---|---|---|---|
| R10_100 FF (run B) | 0.67 at 3.1 A (0 waters) | 1.29 at 3.7 A | 0.62 (jarzynski.py 0.54 +/- 0.05) | 0.19 |
| R10_100 MACE | -0.51 at 4.4 A (0.9 waters) | 0.29 at 5.5 A | 0.80 +/- ~0.1 | 0.27 |
| R10_080 FF (run B) | 0.09 at 3.2 A (1.0) | 0.47 at 4.1 A | 0.38 (jarzynski.py 0.36 +/- 0.03) | 0.12 |
| R10_080 MACE | -0.53 at 3.7 A (1.5 waters) | 0.36 at 5.5 A | 0.89 (jarzynski.py 0.85 +/- 0.10) | 0.06 |

Readings:
- The 200 ps result (round 6) holds with slow pulls and low dissipation (0.27 < kT): with MACE the buried
  pocket has no contact well; contact at 3.2-3.5 A sits at +0.6 kcal/mol. jarzynski.py reports "no barrier"
  for R10_100 MACE only because it searches the bound state at r0 <= 3.6 A; the well is at 4.4 A.
- With MACE both pockets look alike: a top at ~5.5 A in both, then a well of about -0.5 at 3.7-4.4 A with
  the nitrile water still present (water-bridged or shared). Top minus well: 0.80 vs 0.89, so the shielding
  contrast is about -0.1 +/- 0.15 (FF 0.18 +/- 0.06, SI 0.29): MACE in mechanical embedding erases it.
- Gas phase (same job): MACE binds NH3...N more strongly than the FF at 4.0-4.5 A (-1.62/-1.04 vs
  -1.16/-0.75) and at 3.2 A, is softer at 2.6 A (6.4 vs 9.7) and is zero beyond 6 A. The extra attraction at
  4-4.5 A acts through the water that sits on the nitrile, which the MLIP does not see (mechanical
  embedding): a candidate cause of the water-bridged well (hypothesis). Run D (EMLE) and --ml all test it.
- 10 pulls (not 20); uncertainties from the profile SD, ~0.1 kcal/mol per point.

## What was checked on 2026-12-16 (no cluster needed)

1. **Analysis is not the cause.** Reading min and max off the raw (unsmoothed) RESP profile instead of the
   smoothed one raises both barriers by ~0.05 (R10_100 0.43 -> 0.50, R10_080 0.35 -> 0.39); the contrast stays
   at ~0.1.
2. **Methane probably had hydrogens.** Building the paper's own way (PDB with one C1 per methane, tleap
   loads a CH4 template with hydrogens) makes tleap add 72 H itself, with H...H contacts down to 1.30 A: the
   "huge steric collisions" the SI's soft-start minimisation was written for. Together with the RESP charges
   fitted for methane, this is the most literal reading of the SI.
3. **The all-atom cup sits between our two one-site cups.** Minimised in sander under the paper's restraints
   (100 on C/N with only H and water moving, then 10 on C/N with everything moving): nearest C-C 3.01 -> 3.27 A,
   mean methane shift 0.38 A (CT one-site: ~0.13; TraPPE one-site: ~0.6), nitrile N to its 6 nearest
   carbons 3.18 -> 3.36 A, nearest methane H 2.6 A from the nitrile N. The hydrogens also cover the N: A0 with
   all-atom methane is ~1.5-2 A^2 instead of 3.5 (docs/check_a0.py), i.e. more buried, which is the
   direction needed for a larger R10_100 barrier.
4. **Nitrile carbon LJ.** GAFF c1 epsilon is 0.21 since 11/2007; Amber 9 (2006) GAFF and Amber99 type C have
   0.086. The paper-like build now uses 0.086.
5. **sander conventions, checked with real sander:** the DUMPAVE force column is -2*rk2*(r-r0), so the energy
   is rk2*(r-r0)^2 and the paper's 5000 equals --k 10000 in smd_openmm.py (0.5*k convention); the work column
   is cumulative from 0. sander jar=1 switches the full spring on at step 0 with no pre-equilibration (we
   pre-equilibrate in OpenMM). The old Amber inputs had an atom mask (`@C*,N*`) that real sander rejects;
   fixed to `(:CH4,CCN,NH3)&!@H=` (22 atoms with 18 methanes).
6. **sander speed on the user's Mac:** 19 ns/day serial at 2 fs (3,847 atoms), so a 1 ns pull at 1 fs is
   ~2.8 h per core and the whole protocol for one system ~60 core-hours. The full chain
   (run_amber_protocol.sh, QUICK=1) ran end to end today.

Smaller differences kept in mind: pulls at constant pressure in the paper (OpenMM pulls now have --npt),
restraint reference coordinates (we use the built structure; unknown for the paper), Amber 9's fixed default
random seed (ig=71277) if they never changed it.

## Runs, in order (all 1 ns pulls, 20 per system, R10_100 and R10_080)

| Run | Engine | Hamiltonian | Purpose | Cost |
|---|---|---|---|---|
| A | sander | all-atom methane + RESP (CCN, NH3, CH4), c1 eps 0.086 | the literal replica | ~60 core-h per system |
| B | OpenMM | the same prmtop: --cup-lj prmtop --charges prmtop --k 10000 --npt | engine check: B must match A | ~1 GPU-h per system |
| C | OpenMM | B + --ml solute (MACE, mechanical) | ML baseline on the validated system | ~4 GPU-h per pull |
| D | OpenMM | B + --ml solute --embed electrostatic (MACE + EMLE) | MACE solute with polarisable, QM-trained electrostatics | ~4+ GPU-h per pull |

A and B give the validation: if A matches Table S6, the protocol is reproduced; if B matches A, OpenMM is a
faithful engine and every ML run is comparable. If A still misses, the questions below decide the next change.
C and D at 20 pulls x 2 systems are ~160 GPU-h each; start with 10 pulls per system.

## Electrostatic embedding (run D): what it is and is not

Mechanical embedding (all our ML runs so far): MACE gives acetonitrile + ammonia; their electrostatics with
water come from fixed force-field charges. Electrostatic embedding with EMLE (emle-engine; Zinovjev et al.,
JCTC 2024): MACE still gives the solute's own energy, but the solute-water electrostatics come from a model
trained on QM/MM energies, which predicts the solute's charge density and lets the water polarise it. It does
NOT make MACE itself see the water (only --ml all does that). Implemented in toy_model/emle_embed.py,
switched on with --embed electrostatic; untested until the check below runs on the cluster. EMLE's default
model covers H, C, N, O, S.


EMLE checks on the cluster (2026-12-20, env openmmml-emle; fixes: NNPOps/torchani stand-in in smd_openmm.py,
TorchScript constant and device placement in emle_embed.py). emle_debug.py: CPU/GPU, eager/scripted all agree
(-5.71 kJ/mol). `check --embed electrostatic`: force check PASSED, 3.35 ns/day on an RTX 3080 (1 ns pull ~7 h).
hbscan with EMLE (job of 2026-12-20): H2O...N well -3.94 kcal/mol at 3.0 A (FF RESP -4.75, all-MACE -4.94,
FF AM1-BCC -3.76), with a force-field-like long-range tail (-0.46 at 6 A). NH3/H2O balance 0.85, close to the
AM1-BCC mechanical case (0.89) rather than all-MACE (0.68): MACE+EMLE is not balanced either. EMLE at 2.6 A reads
0.00 (FF RESP -2.73), unexplained. A QM reference (qm_hbond.py) is needed to say which water well is right.

## Questions for the corresponding author

1. Methane: all-atom CH4 (C plus 4 H) with RESP charges? Which atom types (CT/HC?) and charge values?
2. Which atom types were assigned to the nitrile C and N and to ammonia ("manually assigned")?
3. RESP details: Gaussian HF/6-31G* on optimised geometries, one conformation, standard two-stage fit?
4. During the pulls the binding site was "constrained": belly (ibelly) or positional restraints? If
   restraints, what weight, and referenced to the built structure or to each snapshot?
5. Restraint reference coordinates during heating and production: the built structure or the previous stage?
6. sander or pmemd; time step and SHAKE; non-bonded cut-off?
7. jar=1 with rk2 = 5000 straight from each snapshot (no spring equilibration)? Random seed (ig)?
8. Analysis: were dG_min and dG_max read off the raw Jarzynski profile or a smoothed / bootstrap-averaged
   one? What is the "maximum" for R10_080, which the SI also describes as having no transition state?
9. Could they share the inputs for R10_100 and R10_080 (prmtop/inpcrd, mdin files, DISANG)?

## Commands

Step 0, RESP for methane (on phoenix, where resp_charges.py ran before; seconds):

    python resp_charges.py

It now also fits CH4 and writes resp_charges.json with CCN, NH3 and CH4. Copy resp_charges.json into
toy_model/ on the Mac.

Step 1, build both paper-like systems (Mac, conda env mlps4smd-amber):

    cd ~/mlps4smd/toy_model && conda activate mlps4smd-amber && METHANE=aa RESP_JSON=resp_charges.json bash build_system.sh system_R10_100.pdb R10_100_aa && METHANE=aa RESP_JSON=resp_charges.json bash build_system.sh system_R10_080.pdb R10_080_aa

Step 2, run A (sander), one system at a time on the Mac (or on cluster CPUs with an AmberTools env):

    cd ~/mlps4smd/toy_model && conda activate mlps4smd-amber && NPAR=6 bash run_amber_protocol.sh build_R10_100_aa

Step 3, run B (OpenMM), from inside build_R10_100_aa on the cluster (same for R10_080_aa):

    sbatch -J eq_aa ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd --ml none --cup-lj prmtop --charges prmtop --outdir eq_aa
    sbatch -J pull_aa --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml none --cup-lj prmtop --charges prmtop --k 10000 --npt --ps 1000 --snapshot eq_aa/snap_SNAP.npz --out work_aa_SNAP.csv --seed 1SNAP

Step 4, EMLE environment and checks (cluster; a clone, so the working envs stay as they are). Envs are built on a
compute node, not on portal03: first `srun -p iqtc10_g1819.q --qos=iqtc10_g1819_g21 --gres=gpu:1 -c 4 --mem=16G -t 2:00:00 --pty bash`, then:

    . /etc/profile; module load anaconda/2025.06; conda create -y -n openmmml-emle --clone openmmml-mace && conda activate openmmml-emle && $CONDA_PREFIX/bin/python -m pip install --no-deps "git+https://github.com/chemle/emle-engine.git" && $CONDA_PREFIX/bin/python -c "import torch, openmm; from emle.models import EMLE; EMLE(); print('torch', torch.__version__, 'openmm', openmm.__version__, 'EMLE OK')"

(emle-engine is not on PyPI: install from GitHub; --no-deps keeps torch 2.5.1. A missing dependency shows up in the import test.)
Then `$CONDA_PREFIX/bin/python -m pip install "torchani==2.8.6" loguru --only-binary=:all:` (emle-engine master needs
torchani >= 2.7 for torchani.aev.ANIRadial; 2.8.6 keeps torch 2.5.1). Done 2026-12-20 on nodeg16: import test printed
`torch 2.5.1.post303 cuda True openmm 8.2 EMLE OK` (EMLE downloads its 7 MB model on first use). The setuptools<81 warning is harmless.

Then, from inside the existing build_R10_100 folder (the one-site build: the gas-phase checks do not involve
the cup, and there the hbscan column labels are right):

    CONDA_ENV=openmmml-emle sbatch -J chk_emle ../slurm_openmm_gpu.sh check --prmtop system.prmtop --inpcrd system.inpcrd --modes solute --embed electrostatic --charges resp
    CONDA_ENV=openmmml-emle sbatch -J hb_emle ../slurm_openmm_gpu.sh hbscan --prmtop system.prmtop --inpcrd system.inpcrd --embed electrostatic

The check must print "force check PASSED"; hbscan prints the water...nitrile well with EMLE next to
all-MACE (-4.94) and FF RESP (-4.75).

## Run V: the same pulls in vacuum (set up 2026-12-20)

Suggested by the PI: compare force field and MACE without water. With mechanical embedding the suspect is the
coupling between the MLIP solute and the force-field water; in vacuum there is no water, so the MACE-vs-FF
difference is the ammonia-nitrile interaction itself (with flexibility and orientation, unlike the rigid hbscan).
Water minus vacuum then gives the part due to water and embedding.

- Builds: `bash make_vacuum_build.sh R10_100_aa` (and R10_080_aa) copies the mol2/frcmod of the all-atom RESP
  build and reruns tleap without solvateBox: 100 atoms, no box. Checked 2026-12-20: charges, atom types, masses
  and LJ identical to the solvated builds for these 100 atoms. Committed: build_R10_*_aa_vac/.
- smd_openmm.py: a prmtop without a box runs with NoCutoff, no barostat, non-periodic spring; snapshots store
  `vacuum`, pulls refuse a water/vacuum mismatch and `--npt`. Solvated runs unchanged (same code path).
  NOT YET RUN on OpenMM (no OpenMM on the Mac): the cluster --quick test below is the first real test.
- Protocol as run B/C: equil 1 ns, 20 snapshots, pulls 7.0 -> 2.5 A, --k 10000, 1 ns, NVT.
  Speed UNMEASURED: the FF should be fast; MACE on 10 atoms was overhead-bound at ~6 ns/day in water and may
  not be much faster in vacuum, so a MACE pull may still take hours.
- Analysis: `SUFFIX=_aa_vac sbatch slurm_analyse.sh vacnone vacsolute`.

### Run V result, force field (2026-12-21, analyse_273469, 20 x 1 ns per cup)
| cup | bound minimum | barrier | end (2.5 A) | dissipation |
|---|---|---|---|---|
| R10_100 vacuum | -2.56 at 3.12 A | none (0% of bootstraps) | 8.86 | 0.02 |
| R10_080 vacuum | -2.35 at 3.16 A | none (0%) | 9.56 | 0.02 |
| R10_100 water (run B) | +0.73 at 3.12 A | 0.54 at 3.71 A | | 0.19 |
| R10_080 water (run B) | +0.11 at 3.20 A | 0.36 at 4.46 A | | 0.12 |

Without water the profile runs downhill all the way to contact: both barriers come entirely from the water.
Water costs +3.3 kcal/mol at the buried contact and +2.5 at the exposed one, so the buried-vs-exposed
difference (~0.8) is a solvent effect too; in vacuum the buried cup even binds slightly more (-0.2, extra
cup contacts). Dissipation 0.02: converged. Vacuum well (-2.4/-2.6) is deeper than the rigid gas scan
(-2.10 at 3.2 A) because the cup also attracts the ammonia and the molecules can orient. MACE vacuum
(vacsolute) still to run: it separates MACE's own NH3...N interaction from its coupling to the water.

### Run V (MACE) and run D (EMLE) results (2026-12-23, analyse_276672/276673)
Profiles: docs/profiles/R10_*/profile_{vacsolute,aaemle}.csv. kcal/mol; waters = waters within 3.4 A of the nitrile N.

| | FF water (B, 20) | MACE water (C, 10) | MACE+EMLE water (D, 10) | FF vacuum (20) | MACE vacuum (10) |
|---|---|---|---|---|---|
| R10_100 well | +0.67 at 3.1 (0 w) | -0.49 at 4.5 (0.9 w) | none: rises to +3.5 at 3.1 (0.1-0.6 w kept to 3.25 A) | -2.61 at 3.1 | -2.48 at 3.25 |
| R10_100 top | 1.28 at 3.75 | 0.29 at 5.5 | (plateau 0.5 at 5.5-6, then steady rise) | none | none |
| R10_080 well | +0.09 at 3.25 | -0.50 at 3.75 | -1.18 at 3.1 (1.8-2.0 w stay) | -2.39 at 3.1 | -1.96 at 3.25 |
| R10_080 top | 0.45 at 4.5 | 0.36 at 5.5 | 0.95 at 4.0 (plateau 0.7 from 5.5 A) | none | none |
| dissipation 100/080 | 0.19/0.12 | 0.27/0.06 | 0.10/0.58 | 0.02/0.02 | 0.08/0.02 |

Readings (Claude, 2026-12-23):
- Vacuum: MACE behaves like the FF inside the cup (no barrier, well -2.5/-2.0 vs FF -2.6/-2.4); the deeper
  rigid gas-phase MACE dimer well (-3.35 vs -2.10) does not survive in the cup. So run C's changes (water-holding
  well at 4.4 A, vanished contrast) come from the MACE solute's coupling to the water, not from NH3...N itself.
- EMLE: in the exposed pocket the nitrile holds MORE water (1.7-2.4 along the whole pull vs 1.2-1.7 for MACE
  mechanical). In the buried pocket the water count is the SAME as MACE mechanical (matched-pull figure fig6; my
  first reading, "more water in both pockets", compared with the FF and was wrong for R10_100): there the
  water is held at a higher free-energy cost, not in larger number, and the free energy rises all the way to
  contact (+3.5), no bound well. Exposed pocket:
  the ammonia binds next to the waters without displacing them, deep well -1.2. Read as shielding, EMLE makes
  the buried-vs-exposed difference much LARGER than the FF (paper's effect amplified, not erased as in run C).
- NOT yet trusted: R10_080 dissipation 0.58 ~ kT (bias near contact, sd 0.2-0.3 there); EMLE's default model is
  not validated for this system; hbscan EMLE dimer well (-3.94) is WEAKER than the FF one (-4.75), so the tighter
  water binding must come from many-body polarisation in solution. Also: EMLE's contact wall differs strongly
  between pockets (2.8 A: +6.7 buried vs -0.2 exposed), larger than any other model.
- Checks proposed: 10 more EMLE pulls in R10_080 (odd snapshots); compare water structure around the nitrile N in
  eq_aa_emle vs eq_aa (counts at 7 A: R10_080 2.4 vs 1.4); an EMLE-vs-QM check of nitrile-water clusters.

Matched-pull figures (2026-12-23, toy_model/plot_matched.py, 10 pulls from the even snapshots for every curve;
data/work/ holds the copied work files, not in git): docs/figures/fig5_vacuum_ff_vs_mace.png (FF vacuum cut
from 20 to 10 pulls: wells -2.57/-2.32, unchanged within 0.03) and fig6_mace_mechanical_vs_emle.png.
