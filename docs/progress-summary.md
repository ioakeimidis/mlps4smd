# Progress summary (to 2026-12-10)

## Goal
Test pretrained ML interatomic potentials in the steered-MD protocol of Schmidtke et al. 2011 for water-shielded H-bonds. Hydrogen bonds only, paper's toy model: acetonitrile (acceptor N) at the bottom of a cup of one-site methane spheres, ammonia probe pulled in from 7.0 to 2.5 A through TIP3P water, Jarzynski free-energy profile.

## Done
- Scope narrowed to H-bonds in the toy model. ML/MM approach chosen: the methane cup stays classical; MACE-OFF is the main candidate and ANI-2x the baseline.
- `cap_builder.py`: repulsion-method caps with tuned point counts, about 3.0 A neighbour spacing at r = 5, 7, 10. Checked against the SI's three printed caps (RMSD about 0.3-1.0 A, best at r = 10). Methane count matches the paper in 6/10 (r=5), 9/10 (r=7), 5/10 (r=10) seeds; always print the count and choose a matching seed.
- `place_molecules.py` and PDBs for R5_100, R10_100, R10_080.
- Amber/sander baseline inputs and scripts (min, heat1, heat2, prod, pull, run_equil, run_pull, qsub_pull for Grid Engine, run_work_test, check_work, dump2csv, jarzynski with 500-half-set bootstrap). Tested only with a fake sander stub and synthetic data.
- `smd_openmm.py`: OpenMM SMD script, untested, kept for the ML/MM step.
- Handoff note `CLAUDE.md`.
- Pitch: three-paragraph draft (see known defects below).

## Not done
- No real run of the Amber pipeline. `build_system.sh` has had only a syntax check and a test of its extraction step.
- Known deviations from the paper: AM1-BCC instead of RESP, AmberTools26 instead of Amber 9, minimiser switches to CG after 2500 steps (use ncyc=5000), heating restrains only C and N, restraint instead of frozen binding site, 8 A cut-off, 1-2 fs time steps.
- Compute: HPC runs Grid Engine; OpenMM 8.5.2, openmm-ml and torchani are in conda env `openmm` but only CPU platforms were seen on the login node `portal03` (do not run heavy jobs there). A GPU is said to exist but is unverified.
- Pitch fixes still needed: barrier wording should follow SI p. S23 ("up to about 1.5 kcal/mol" for the tight 5 A cup, no clear barrier for an exposed nitrile in a flat cup); drop "we have rebuilt the toy model"; say "will show whether ... confirm, enlarge or shrink"; name ML/MM; restore the uncertainty line; use "will" for unrun work.

## Next steps
1. Get `toy_model/` onto a compute node (qrsh); check tleap, antechamber, sqm, sander.
2. `bash build_system.sh system_R10_100.pdb R10_100`; read leap.log (total charge near 0).
3. `STOP_AFTER=heat2 bash run_equil.sh`; check TEMP and density.
4. `bash run_work_test.sh heat2.rst7` BEFORE any pulls: it settles what sander's work column means (cumulative or per step, sign, k versus k/2). A wrong reading flips barriers into wells or scales energies by about 2.
5. Equilibrate, run the 20 pulls (consider 200 ps), then dump2csv.py and jarzynski.py. Repeat for R5_100 and R10_080.
6. Only then add the ML region via openmm-ml.

## Decisions made in the most recent chat
- Collaboration: a shared GitHub repo (ioakeimidis/mlps4smd) so Claude and Gemini can both work on it. The org blocks the Claude GitHub connector, so the user commits and pushes from their own machine; agents work on separate branches and merge by pull request.
- New task: reproduce the SMD protocol for the toy systems with Amber force fields plus MLIPs via openmm-ml. Clarifying questions come first (MLIP, ML region, CPU or GPU, pull length), then a short plan of files to touch, then implementation and verification.
