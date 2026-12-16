# Schmidtke et al. 2011: protocol notes for the toy model

Paper: P. Schmidtke, F. J. Luque, J. B. Murray, X. Barril, "Shielded hydrogen bonds as structural determinants
of binding kinetics: application in drug design", J. Am. Chem. Soc. 2011, 133, 18903-18910,
DOI 10.1021/ja207494u (SI: ja207494u_si_001.pdf, same page). The PDFs are copyrighted and are NOT in this
repository; get them through the DOI with institutional access. These notes are a paraphrase, with page
numbers, of everything in the paper and SI that matters for the artificial binding-site simulations, plus a
comparison with our OpenMM setup (toy_model/smd_openmm.py). Written 2026-12-16 after a full read of both files.

## 1. System (SI p. S13-S15, main text p. 18904)

- Cup: points spread uniformly on spheres of radius 5, 7 and 10 A with Paul Bourke's program, ~3.0 A between
  neighbours. One point becomes the nitrile N; the two layers of points around it (within 7 A) become methanes.
- Exposure is changed by sliding acetonitrile along the sphere-centre -> N-point vector: in line, or 0.25-2 A
  inside (towards the centre, more exposed) or outside (buried). 23 systems in all (Table S5).
- Ammonia is placed on the same vector, 7 A from the nitrile N.
- Charges: RESP for ammonia, acetonitrile AND methane (p. S14). van der Waals: Amber atom types assigned by hand.
- Force field: Amber 99 (main text, Methods). Engine: Amber 9 (Leap, sander or pmemd not stated).
- Solvation: TIP3P, periodic box 10 A beyond the solute.
- Coordinates printed for R5_100, R7_100, R10_100 only (Boxes S1-S3). Methanes appear as one C1 atom per
  residue CH4; ammonia as N1 only; acetonitrile with its hydrogens.

### Table S5 values we use

| System | N position | dA | A0 (A^2) |
|---|---|---|---|
| R10_080 | 2.00 A inside | +2.59 | 28.98 |
| R10_090 | 1.00 A inside | +1.04 | 13.67 |
| R10_100 | in line | -1.47 | 3.83 |

The R5 rows list dA = -A0 in every line, which looks like a typing error.

## 2. Simulation protocol (SI p. S16)

1. Minimisation: hydrogens and water only, steepest descent, at most 5000 steps, all C and N atoms restrained
   with weight 100 kcal/mol/A^2. Non-bonded terms start scaled down "to avoid huge steric collisions" and are
   switched back on gradually.
2. Langevin thermostat, collision frequency 6 ps^-1, in every MD step.
3. Heating 1: 20 ps, NVT, 200 -> 250 K, methane cup, acetonitrile and ammonia restrained at 10 kcal/mol/A^2.
4. Heating 2: 25 ps, NPT, up to 300 K (restraints not stated).
5. Production: 1 ns, all C and N atoms restrained at 10 kcal/mol/A^2; 20 equally spaced snapshots.
6. Pulls: from each snapshot, ammonia pulled 7.0 -> 2.5 A in 1 ns on the N...N distance, spring
   5000 kcal/mol/A^2; the whole binding site "constrained", water and ammonia free (apart from the pulled
   distance); NPT with isotropic position scaling; work Boltzmann-averaged with Jarzynski's relation.
7. Temperature series (the source of Table S6): R10_100 and R10_080 at 7 temperatures, 280-340 K,
   **100 pulls per temperature**. Barrier = maximum between bound and unbound minus the bound minimum;
   unbound = 0.
8. Bootstrap (stated for the Hsp90 runs, p. S20): Jarzynski on 500 random half-sets, mean and SD.

## 3. Target numbers (SI Table S6, kcal/mol, relative to unbound)

| T (K) | R10_100 min | max | barrier | R10_080 min | max | barrier |
|---|---|---|---|---|---|---|
| 280 | 0.63 | 1.29 | 0.66 | 0.18 | 0.44 | 0.27 |
| 290 | 0.46 | 1.09 | 0.63 | 0.26 | 0.51 | 0.25 |
| 300 | 0.58 | 1.15 | 0.56 | 0.27 | 0.54 | 0.27 |
| 310 | 0.57 | 1.09 | 0.53 | 0.30 | 0.55 | 0.25 |
| 320 | 0.55 | 1.04 | 0.49 | 0.32 | 0.59 | 0.27 |
| 330 | 0.56 | 1.00 | 0.44 | 0.34 | 0.62 | 0.28 |
| 340 | 0.50 | 0.92 | 0.42 | 0.40 | 0.67 | 0.27 |

Readings:
- The R10_100 bound minimum jumps 0.46 -> 0.58 between 290 and 300 K, so even with 100 pulls the paper's
  numbers carry roughly +/-0.1 kcal/mol of noise.
- Contrast (R10_100 barrier minus R10_080 barrier) falls smoothly from 0.39 at 280 K to 0.15 at 340 K;
  0.29 at 300 K is consistent with that trend.
- Other targets (p. S23): barrier position about 4.0 A (R10_100), 4.3 A (R7_100), 5.0 A (R5_100); R10_080
  bound state at about 3.2 A; flat-cup barriers "rarely" above 0.7, up to 1.5 for R5. Rules for a barrier:
  dA < 0 and 2 < A0 < 10 A^2.

## 4. Points that are easy to miss

- **The SI contradicts itself on R10_080.** p. S16 calls it the exposed system "not showing a transition
  state", and its A0 (29) and dA (+2.6) break both barrier rules, yet Table S6 gives it a 0.27 "barrier".
  Its 0.27 is probably max minus min over a shallow bump, not a clear barrier.
- **The exposed example in main-text Fig. 1 and SI Fig. S2 is R10_090** (A0 13.7, dA +1.0), not R10_080.
  "dA = -1.5" in Fig. 1 is the R10_100 surface parameter, not an energy.
- **Methane probably had hydrogens in MD.** Clues: RESP charges fitted for methane (a one-site methane has
  no charge to fit); the minimisation moved "the hydrogen atoms of the system"; non-bonded terms had to be
  switched on slowly (all-atom methanes 3.0 A apart clash); the PDB boxes omit hydrogens that must have
  existed (ammonia is N1 only), so tleap probably added hydrogens to CH4 and NH3 from residue templates.
  Not proven; only the authors' input files would settle it.
- **A0 was computed on bare carbons.** docs/check_a0.py recomputes Table S5 A0 on the Box S3 coordinates:
  bare carbon (r 1.7) reproduces all 7 R10 offsets (0.05-0.96 A^2 low), one-site r 1.9-2.1 and all-atom
  methane come out far too low (e.g. R10_100: 1.0-2.0 vs 3.83). This confirms our geometry and offset sign
  (offset > 0 = inside = exposed), but says nothing about the methane used in MD.
- **Hsp90 part (not our scope):** pulls 2.5 -> 5.0 A in 0.5 or 1 ns, water contacts within 3.4 A
  Boltzmann-weighted (Eqs. 7-8), van't Hoff over three temperatures.
- **Reference 20 (main text):** MP2/6-311++G(d,p) BSSE-corrected interaction energies, formonitrile...ammonia
  -1.7 and formonitrile...water -3.5 kcal/mol (nitrile is a weaker acceptor than water).

## 5. Our setup vs the paper (as of 2026-12-16)

| Item | Paper | Ours | Matters? |
|---|---|---|---|
| Engine, FF | Amber 9, Amber 99 | OpenMM 8.2, GAFF types from antechamber | LJ identical for n1/c3/hc/n3/hn vs Amber N, CT, HC, N3, H (checked in gaff.dat/parm99.dat); **except the nitrile C**: GAFF c1 epsilon 0.21 (changed in 11/2007) vs 0.086 for Amber C and for GAFF in Amber 9 (2006). Small, buried atom; minor |
| Solute charges | RESP | RESP (resp_charges.py, --charges resp) | done; was the main cause of the early mismatch |
| Methane | probably all-atom CH4 with RESP charges (see above) | one-site, uncharged; CT LJ (default) or TraPPE LJ | **main open difference**; contrast 0.08 (CT) vs 0.66 (TraPPE, rigid) |
| Cup geometry | Bourke points, 3.0 A | own repulsion algorithm, 3.0 A, matches Boxes S1-S3 to ~0.3-0.5 A | A0 check passes |
| Minimisation | H + water only, steepest descent, soft start | OpenMM minimiser, restraint k = 2 x 100 | minor (needed if methane gets hydrogens) |
| Restraints | Amber weights 100 / 10 (E = W dr^2) | k = 200 / 20 in 0.5 k dr^2 | same |
| Production | 1 ns, 20 snapshots | same | same |
| Pull | 1 ns, 7.0 -> 2.5 A, 5000, site constrained, NPT | same, site held at k = 1000, **NVT** (no barostat in pulls) | NVT vs NPT probably negligible |
| Statistics | 100 pulls per T for Table S6 | 60 pulls (3 x 20) for RESP/CT | fine |

## 6. Next steps for validation

1. Ask the corresponding author (X. Barril, Facultat de Farmacia, Universitat de Barcelona) for the Amber
   inputs and the methane residue/charges. This is the surest way to settle the methane question.
2. Meanwhile: an all-atom methane cup (Amber 99 CT/HC, RESP charges for CH4), soft-start minimisation, paper
   restraints, 20 x 1 ns RESP pulls per system, force field only; check cup deformation with check_cup.py.
   Validation target: contrast ~0.29 +/- 0.1, R10_100 barrier near 4.0 A.
