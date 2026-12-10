# CLAUDE.md: hackathon project handoff (ML potentials in steered MD)

Written at the end of a long session in Claude Science. Read this first. Facts marked VERIFIED were checked against the paper's SI or by running code. Facts marked UNTESTED or UNKNOWN were not.

## Goal
Reproduce, with a classical force field, the water-shielded hydrogen-bond effect of Schmidtke et al., JACS 2011, 133, 18903 (SI file ja207494u_si_001.pdf). Then test whether pretrained ML interatomic potentials (ML/MM in OpenMM via openmm-ml; ANI-2x, MACE-OFF, optionally AIMNet2) change the barrier. Scope for the hackathon: hydrogen bonds only, in the paper's toy model. Halogen bonds and pi-stacking are future work (swap the molecule at the bottom of the cup and the probe).
Do NOT present anything as a result until it has been run. The pitch text uses "will" for all unrun work.

## The model (paper's artificial binding site)
- Acetonitrile (acceptor N) at the bottom of a cup of one-site methane spheres, ammonia probe pulled in through TIP3P water. The cup opens towards the probe. Probe starts 7.0 A from the nitrile N.
- Paper's printed caps (SI Boxes S1-S3, pp. 14-15) VERIFIED: R5_100 has 15 methanes, R7_100 has 17, R10_100 has 18; nearest-neighbour spacing 2.97-3.05 A. Methane is listed as a single atom (C1). Whether the authors' methane really had no hydrogens is not confirmed (the SI also mentions RESP charges for methane). Working assumption: united atom.
- SI targets (VERIFIED p. S23): barrier rarely above 0.7 kcal/mol for the flat 10 A cup, up to 1.5 kcal/mol for the 5 A cup; barrier position about 4.0 A (R10_100), 4.3 A (R7_100), 5.0 A (R5_100). A barrier appears when dA < 0 and 2 < A0 < 10 A^2. Do not confuse "dA = -1.5" (a surface-area parameter in Fig. 1 of the main paper) with a 1.5 kcal/mol energy.
- Exposed vs buried is set by the nitrile offset (Table S5). R10_080 means the nitrile protrudes 2 A towards the sphere centre (offset=+2.0 in our code). Only R5_100, R7_100, R10_100 have printed coordinates; the other 20 Table S5 variants are unchecked.
- Planned contrast pair: R5_100 (buried, tight cup) vs R10_080 (exposed, flat cup).
- Paper's SMD protocol (SI p. S16): minimise (restraint 100 kcal/mol/A^2 on C and N), 20 ps heating 200->250 K NVT, 25 ps to 300 K NPT, 1 ns production (restraint 10), 20 snapshots, then 20 pulls 7.0 -> 2.5 A over 1 ns on the N...N distance, spring 5000 kcal/mol/A^2, Langevin gamma 6, Jarzynski average. Bootstrap in the SI: 500 random half-sets.

## Repo layout (read this before the file list below)
All scripts and inputs listed below live together, flat, in `toy_model/`, exactly as in the original hackathon_smd_bundle.tar.gz plus smd_openmm.py and README_smd.txt. Keep them flat: the scripts call each other with relative paths (place_molecules.py imports cap_builder; run_work_test.sh calls ../check_work.py; build_system.sh makes build_TAG/ and copies ../system_XXX.pdb). Example outputs are in `toy_model/examples/`. The paper and SI PDFs are in `references/` (git-ignored on purpose: copyrighted). `docs/` holds the progress summary and the raw Claude Science records. Work on a branch per agent and merge by pull request; never commit trajectories, restart files or credentials.

## Files (all small; originally one archive, hackathon_smd_bundle.tar.gz)
Cap and system:
- cap_builder.py (v3): build_cap(r, method, seed, offset, ...) returns (methanes, central, probe, axis). Default method "repulsion" (equal charges on a sphere, our own implementation of the idea on Paul Bourke's sphere-points page; his random-then-nudge C code is available as method "bourke" but gives irregular caps, do not use it). Point counts TUNED_N = {5: 34, 7: 70, 10: 144} give ~3.0 A spacing; the plain area formula overestimates. offset > 0 moves the nitrile N towards the sphere centre (more exposed); offset < 0 buries it.
- check_cap.py: tests cap_builder over seeds 0-9 at r = 5, 7, 10. VERIFIED to pass. Methane count equals the paper's in 6/10 seeds at r=5, 9/10 at r=7, 5/10 at r=10. Seeds matching the paper: r=5 seeds 2,3,4,5,6,8; r=7 all except 2; r=10 seeds 0,3,4,5,9. Always print the count and pick a matching seed. Rerun check_cap.py if numpy or the code changes.
- place_molecules.py: writes a PDB (united-atom methane CH4, acetonitrile CCN, ammonia NH3). Example: python3 place_molecules.py --r 10 --seed 0 --offset 0 --out system_R10_100.pdb. Ammonia hydrogens are our assumption (the SI lists only N1). Bond lengths and angles are ideal values, so minimise before MD.
Amber (the paper's engine family; user has AmberTools26 only: sander, tleap, antechamber, NO pmemd):
- build_system.sh: VERIFIED 2026-12-10 with AmberTools 26 from conda-forge on the user's Mac (conda env mlps4smd-amber); two bugs fixed then (methane mol2 lacked @<TRIPOS>BOND, tleap did not know type CM -> addAtomTypes). Built systems are committed in toy_model/build_R10_100 and build_R10_080. antechamber (GAFF types, AM1-BCC charges), one-site methane atom type CM with TraPPE-UA-like LJ values (sigma 3.73 A, eps 148 K as remembered; NOT checked against the source, verify), tleap TIP3P box with 10 A margin. 
- min.in, heat1.in, heat2.in, prod.in (50 ps segment, run 20x = 1 ns), pull.in (jar=1), run_equil.sh (STOP_AFTER=heat2 stops after heating), run_pull.sh (writes dist.RST per pull), qsub_pull.sh (Grid Engine array job 1-20; OBSOLETE, the cluster is Slurm), run_work_test.sh + check_work.py, dump2csv.py, jarzynski.py. Tested only with a fake sander stub and synthetic data. NEVER run through real sander.
- jarzynski.py: Jarzynski profile with 500-half-set bootstrap, barrier counted only if there is a real interior peak (prominence 0.15 kcal/mol) above the bound minimum searched at r0 <= 3.6 A (--bound-max), prints the percentage of bootstraps with a peak and the mean dissipated work. VERIFIED on synthetic data (recovers a known profile; plain slope gives 0% barrier). Barrier position is more reliable than barrier height. If mean dissipation is much above kT (about 0.6 kcal/mol) the estimate is biased.
OpenMM / ML-MM SMD (smd_openmm.py, slurm_openmm_gpu.sh, README_mlmm.md, test_smd_1d.py): the main pipeline since 2026-12-10, see Decisions and Current task below. Not yet run on OpenMM.

## Differences from the paper (say so in any write-up)
AM1-BCC/GAFF instead of RESP and hand-assigned vdW types; one-site methane with literature LJ values; AmberTools26 sander instead of Amber 9; minimiser switches to conjugate gradient after 2500 steps (paper: steepest descent only; set ncyc=5000 to match); heating restrains only C and N atoms (the SI wording for heating restrains the cup, nitrile and ammonia); binding site held by a restraint (weight 100) in the pulls, not frozen; 1 fs step in pulls; 8 A cut-off; caps match the paper's three printed caps to ~0.3-0.5 A average (best seeds), not atom for atom. Not yet set up: the ammonium/chloride runs and the 7-temperature series (100 pulls each at 280-340 K).

## Open questions (resolve before trusting any profile)
1. What does sander's work column in work.dat mean (cumulative or per step, sign, and is the energy rk2*(r-r0)^2 or 0.5*rk2*...)? Run run_work_test.sh heat2.rst7 and read the printed R2 lines; if the paper's 5000 means a 0.5k spring, set rk2=2500. dump2csv.py assumes column 4 is cumulative work starting near 0.
2. Methane LJ parameters: verify against the TraPPE source.
3. Exact jar/DISANG keywords (nstep1/nstep2, r1a..r4a) for the user's Amber version: compare dist.RST and pull.in with Amber tutorial 26 (ambermd.org/tutorials/advanced/tutorial26).
4. Methane hydrogens in the authors' simulation (ask the corresponding authors for their Amber input files; this is the surest way to an exact match).

## Compute environment (as reported by the user)
- Their HPC uses SLURM (VERIFIED 2026-12-10 from sinfo/sacctmgr output; the earlier note saying Grid Engine was wrong). Account g21. Interactive CPU session: srun -p iqtc09.q --qos=iqtc09_g21 -n 1 --pty bash; batch with sbatch. Login node "portal03" (do not run long jobs there).
- Partitions g21 may use (sacctmgr): fartor.q (GTX 1070, 1-day limit), g1819work.q, iqtc09.q (CPU), iqtc09_gpu.q, iqtc10.q, iqtc10_g1819.q (6 GPU nodes nodeg[11-16], chosen default), iqtc13_g1819.q, qchem.q. GPUs are GeForce RTX models (exact names truncated in sinfo); no partition time limit except fartor.q.
- Conda on the HPC: `. /etc/profile; module load anaconda/2025.06`, env "openmmml" (from the user's working ethanol_ani Slurm job; partition iqtc10_g1819.q needs --qos=iqtc10_g1819_g21; call python as $CONDA_PREFIX/bin/python). An older note named the env "openmm": OpenMM 8.5.2, openmm-ml, torchani 2.8.4; VERIFIED 2026-12-10 by the check job: openmmml has OpenMM 8.2, openmm-ml 1.2, openmm-torch 1.5, torch 2.5.1 (CUDA 12.0), NNPOps 0.6, torchani 2.2.4, no mace. MACE lives in env openmmml-mace (clone of openmmml + pip mace-torch 0.3.4 via $CONDA_PREFIX/bin/python -m pip install mace-torch --only-binary=:all:; the module's own pip is python 3.13 and compiles with gcc 4.8.5, so never use bare pip). Check job timings (RTX 3090, R10_100): --ml solute 6.1 ns/day, --ml all 0.42 ns/day at 0.5 fs (200 ps pull ~11 h); --mem 8G was OOM-killed, now 32G. Finite-difference ML force check PASSED 2026-12-11 for --ml solute and --ml all with --precision double (float32 check fails falsely in --ml all from energy rounding; forces agree float32 vs float64). Next: README step 3 (equil) for both systems. On portal03 OpenMM shows only Reference and CPU, and torch.cuda.is_available() is False (expected on a login node; GPU nodes unchecked).
- The user says a GPU exists but its model and access are unknown. No GPU is confirmed.
- A separate server "felicia" holds /alexandria1/xexterns/<user>/hackathon (with the three cap/place scripts) and a subfolder smd/ with 14 files; tleap/sander/antechamber were not found on its default PATH, cores and GPU unchecked.
- Timing (all UNMEASURED guesses, about 3x uncertain): serial sander perhaps 1-4 ns/day for the ~3,000-5,000-atom box; one 1 ns pull perhaps 12-48 h on one core; 20 pulls of one system 240-960 core-hours. Measure first: wall time at the end of work_test/pull.out times 2500 = one full pull. If time is short use 200 ps pulls and ~10 repeats per system, and compare ML and force-field runs only at the same pulling speed.

## ML/MM plan (later, only after the force-field baseline shows the pattern: barrier when buried, none when exposed)
- ML region: acetonitrile, ammonia and about 6-10 nearby waters (number undecided). The methane cup and bulk water stay on the force field (the one-site methane is not a molecule the ML models know; explicit CH4 hydrogens clash at 3 A spacing). Waters crossing the ML/MM boundary are the main artefact risk; optional all-ML control: acetonitrile, NH3 and about 30-50 waters, no cup.
- Models: MACE-OFF small (main), ANI-2x (baseline, least accurate in recent benchmarks), AIMNet2 optional; UMA/OrbMol only for re-scoring saved snapshots (needs a GPU). All ML-region atoms are neutral C/H/N/O, so ANI-2x and MACE-OFF cover them. Do a gas-phase NH3...acetonitrile (+1-2 waters) distance scan against a QM reference first. Nothing here has been run.

## Next steps, in order
1. Put the bundle in one working folder on the HPC compute node (qrsh). Check which tleap antechamber sqm sander.
2. bash build_system.sh system_R10_100.pdb R10_100; copy system.prmtop, system.inpcrd, system_solvated.pdb up one level; read leap.log for warnings and a total charge near 0; look at system_solvated.pdb in a viewer.
3. STOP_AFTER=heat2 bash run_equil.sh; then grep TEMP and Density in heat2.out (about 300 K and about 1 g/cm3).
4. bash run_work_test.sh heat2.rst7; settle open question 1; fix dump2csv.py to match.
5. Full equilibration as a batch job, then qsub qsub_pull.sh (consider shortened pulls), then dump2csv.py and jarzynski.py. Repeat for R5_100 and R10_080.
6. Compare the pattern and the barrier position with the SI targets. Report the percentage of bootstraps with a peak and the dissipation, not just one curve.

## How to work with this user
- They are new to running code on a cluster and to ML. Give literal, step-by-step instructions (what to type, where, expected output). Keep explanations short, plain, mostly prose, few bullets.
- They question installs and tools that are not clearly needed. Say plainly what something is for and whether a lighter route exists before asking to install anything.
- They want to run things themselves with guidance. Offer checks they can run instead of asking them to trust you.
- Before telling them an expected output or a line count, run it. Verify numbers, geometry and artifact ids by code or against the SI.
- Mistakes already made and fixed in this project, so do not repeat them: the probe was first placed on the outside of the cup; the paper's cap was wrongly called irregular (it is regular, spacing ~3.0 A); a wrong line count for cap_builder.py (it is 50 lines); a 1.5 kcal/mol barrier was stated too exactly (SI says "up to 1.5" for the 5 A cup); an OpenMM script was written when the user asked for AmberTools.
- Never put passwords, keys or personal data in this file or in commands. The pitch draft discloses that Claude helped write the scripts; keep that disclosure and check the hackathon's AI-use rules.

## Decisions of 2026-12-10 (ML/MM step; user-confirmed)
- Engine: OpenMM for both the force-field baseline and ML/MM (one script, toy_model/smd_openmm.py, flag --ml none|solute|all), reading the tleap prmtop. The sander scripts remain an optional cross-check.
- One MLIP is enough: MACE-OFF23 small (--model; ani2x only as a fallback if MACE fails). SO3LR (the user wrote "SOL3R") has no openmm-ml interface; future work only.
- ML regions, in this order: solute (acetonitrile + NH3), then all (everything except the methane cup; cup = uncharged LJ spheres). A fixed "nearby waters" region was rejected: waters exchange during the pull, which is the effect under study. --ml all is NOT built with createMixedSystem on the full MM system (that adds one exception per ML atom pair, ~10^7); see build_system() in smd_openmm.py.
- Systems: R10_100 vs R10_080 (same cup, SI Table S6 gives both at 300 K: barrier 0.56 vs 0.27 kcal/mol). R5_100 has A0 = 1.09 A^2, outside the SI's own 2-10 A^2 rule, and the R5 rows of Table S5 look mis-typed (A0 = -dA); keep R5 for later.
- Protocol: 10 pulls of 200 ps per system and mode, same speed for FF and ML. GPU queue: iqtc10g1819 (exact name unchecked; user edits the #$ -q line if wrong).
- No local installs on the user's Mac. Verification happens through the `check` job on the HPC, whose output the user pastes back.
- Collaboration: Claude and Antigravity work autonomously through GitHub issues and pull-request comments on ioakeimidis/mlps4smd; the user does not want to relay messages. The user runs jobs on the HPC and reports results.
- Run instructions: toy_model/README_mlmm.md.

## Current task (set 2026-12-10)
Reproduce the SMD protocol for the toy systems with Amber force fields plus MLIPs through openmm-ml. Status at the end of 2026-12-10:
- DONE (merged to main, PRs #1, #6, #7): smd_openmm.py with --ml none|solute|all (MACE-OFF23 small), check/scan/equil/pull stages; slurm_openmm_gpu.sh (replaced the Grid Engine qsub_openmm_gpu.sh); README_mlmm.md (HPC commands, step by step); test_smd_1d.py (independent 1D Langevin test of the pull bookkeeping + jarzynski.py; numpy/scipy/matplotlib, no OpenMM; ~11 s, all pass).
- Bugs found in review and fixed before any run: no spring pre-equilibration before the pull (start ensemble violated Jarzynski); spring centre moved every 100 steps (8.6 kcal/mol of fake free energy on a flat 1D profile, #5; now every 2 fs); jarzynski.py took the global minimum as the bound state, missing every barrier when dG_bound > 0 as in SI Table S6 (#4).
- NOT RUN on OpenMM/openmm-ml/CUDA yet. Next: the user follows README_mlmm.md steps 0-2 (build R10_100 and R10_080, then the `check` job on the GPU queue) and pastes the output. Expect to adjust the queue line, conda activation and possibly the MACE model download (no internet on compute nodes).
