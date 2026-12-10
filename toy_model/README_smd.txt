README_smd.txt  (UNTESTED against a real OpenMM install; only syntax and the analysis maths were tested)

Order of work
  1. place_molecules.py  -> system_R10_100.pdb            (done earlier)
  2. build_system.sh     -> system.prmtop / system.inpcrd (Amber tools, antechamber + tleap)
  3. smd_openmm.py equil -> eq/snap_00.npz ... snap_19.npz
  4. smd_openmm.py pull  -> work_XX.csv (one per snapshot)
  5. jarzynski.py        -> profile.csv / profile.png

Smoke test first (about a minute on CPUs, prints ns/day):
  python smd_openmm.py equil --prmtop system.prmtop --inpcrd system.inpcrd --outdir eq_test --quick --platform CPU --threads 8
  python smd_openmm.py pull  --prmtop system.prmtop --snapshot eq_test/snap_00.npz --out work_test.csv --quick --platform CPU --threads 8

Paper protocol (SI p. S16) and what this code does
  same : minimise (restraint 100 kcal/mol/A^2 on C and N), 20 ps heating 200->250 K (NVT), 25 ps heating to 300 K (NPT),
         1 ns production with C and N restrained at 10, 20 snapshots, then 20 pulls from 7.0 to 2.5 A on the N...N distance,
         spring 5000 kcal/mol/A^2, Langevin collision frequency 6 /ps, TIP3P water.
  differs (deliberate or forced):
   - Engine OpenMM, not Amber 9. Check the force field with a one-point energy comparison against sander before trusting results.
   - Minimiser is OpenMM L-BFGS, not Amber steepest descent.
   - Charges AM1-BCC and GAFF types (paper: RESP, hand-assigned vdW types). Methane is a one-site sphere, LJ values to be verified.
   - The binding site (methanes + acetonitrile) is held by a stiff restraint (1000 kcal/mol/A^2), not frozen.
   - The pulls run at constant volume (NVT) from the equilibrated box; the paper used NPT.
   - Time step 1 fs in the pulls (the 5000 kcal/mol/A^2 spring is very stiff); 2 fs in equilibration.
   - Nonbonded cutoff 8 A with PME (the paper does not state it).
   - Profiles are plotted against the spring centre r0, not the measured distance (equal for a stiff spring).
Targets from the SI (p. S23) to compare with: barrier position about 4.0 A (R10_100), 4.3 A (R7_100), 5.0 A (R5_100);
  barrier rarely above 0.7 kcal/mol for the flat 10 A cap, up to 1.5 kcal/mol for R5. These are values from a force field
  that differs from ours, so look for the pattern (barrier present when buried, absent when exposed), not exact numbers.
