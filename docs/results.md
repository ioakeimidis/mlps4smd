# Results so far (copied from the HPC analysis output; the raw files stay on the cluster)

All profiles come from `jarzynski.py` with 500 half-set bootstraps. "Barrier" means the peak minus the bound
minimum, with the bound minimum searched at r0 ≤ 3.6 Å (the definition used in SI Table S6). Energies are in
kcal/mol relative to r0 = 7.0 Å; kT = 0.60 kcal/mol. The SI reference values (Table S6, 300 K, min/max/barrier)
are R10_100 0.58 / 1.15 / 0.56 (barrier at about 4.0 Å) and R10_080 0.27 / 0.54 / 0.27.

## Round 1: old cup (TraPPE-like CM, half restraints), 10 x 200 ps pulls, 200 ps production (2026-12-11/12)
| system, mode | barrier found | barrier height | position (Å) | bound min | dissipation |
|---|---|---|---|---|---|
| R10_100 none | 44% | 0.11 ± 0.13 | 3.80 ± 0.41 | +0.07 | 0.24 |
| R10_100 solute | 22% | 0.10 ± 0.24 | 4.64 ± 0.95 | −0.54 | 0.64 |
| R10_080 none | 100% | 0.78 ± 0.11 | 5.03 ± 0.12 | −0.33 | 0.42 |
| R10_080 solute | 55% | 0.77 ± 0.70 | 5.58 ± 0.27 | −1.20 | 0.25 |

## Round 2: old cup, paper protocol (1 ns production, 20 x 1 ns pulls), --ml none (`none1ns`)
| system | barrier found | barrier height | position (Å) | bound min | dissipation |
|---|---|---|---|---|---|
| R10_100 | 94% | 0.21 ± 0.06 | 3.80 ± 0.05 | +0.17 | 0.18 |
| R10_080 | 100% | 0.60 ± 0.04 | 5.22 ± 0.09 | −0.23 | 0.04 |

## Cup shape (check_cup.py)
With the old cup, every equilibration expanded the cup: CH4 nearest-neighbour spacing went from 3.01 to
3.41-3.43 Å, with a mean shift of 0.68-0.73 Å. The nitrile N to its 6 nearest CH4 went from 3.18 to 3.52 Å
(R10_100) and from 3.48 to 3.94 Å (R10_080). With the corrected cup (`eq_ct1ns`) the spacing is 3.05 Å, the shift
0.27 Å (thermal), and the pocket 3.27 Å (R10_100) and 3.61 Å (R10_080). The R10_100 `eq_all` run blew up
numerically: its coordinates reached about 10^4-10^8 Å.

## Round 3: corrected cup (Amber CT, k = 20), paper protocol, --ml none (`ct1ns`)
| system | barrier found | barrier height | position (Å) | bound min | peak | dissipation |
|---|---|---|---|---|---|---|
| R10_100 | 96% | 0.20 ± 0.05 | 3.70 ± 0.04 | +0.54 (SI 0.58) | +0.74 (SI 1.15) | 0.07 |
| R10_080 | 100% | 0.43 ± 0.03 | 4.98 ± 0.14 | −0.08 (SI 0.27) | +0.35 (SI 0.54) | 0.04 |

## Gas-phase NH3…NCCH3 scan (rigid tleap geometry, moved along N…N; relative to 10 Å)
| N…N (Å) | 2.6 | 2.8 | 3.0 | 3.2 | 3.4 | 3.6 | 4.0 | 4.5 | 5.0 | 6.0 | 8.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| force field | 9.72 | 0.30 | −1.81 | −2.10 | −1.93 | −1.65 | −1.16 | −0.75 | −0.51 | −0.25 | −0.06 |
| MACE-OFF23 small | 6.40 | 1.55 | −2.27 | −3.35 | −3.01 | −2.68 | −1.62 | −1.04 | −0.40 | −0.00 | −0.00 |

For comparison, the paper (note 20) gives MP2 HCN…NH3 at about −1.7 kcal/mol, BSSE-corrected; that is a
different, smaller pair.

## Round 4: corrected cup, force field vs MACE on the hydrogen bond (`nonect200` vs `solutect200`; 2026-12-13)
Each mode has 20 pulls of 200 ps. `none` starts from the `eq_ct1ns` snapshots; `solute` from its own 1 ns
equilibration, `eq_solute_ct1ns`, whose cup is also intact (nn 3.06-3.07 Å).

| system, mode | barrier found | barrier height (all samples) | where found | position (Å) | bound min | end (2.5 Å) | dissipation |
|---|---|---|---|---|---|---|---|
| R10_100 none | 100% | 0.36 ± 0.06 | 0.36 | 3.85 ± 0.07 | +0.23 | 11.84 | 0.39 |
| R10_100 solute | 88% | 0.36 ± 0.29 | 0.42 | 5.48 ± 0.26 | −0.02 | 9.32 | 0.52 |
| R10_080 none | 90% | 0.42 ± 0.15 | 0.47 | 4.76 ± 0.27 | −0.21 | 12.02 | 0.35 |
| R10_080 solute | 68% | 0.80 ± 0.57 | 1.18 | 5.58 ± 0.25 | −0.98 | 5.53 | 0.33 |

Readings (Claude, 2026-12-13):
- **MACE deepens the bound state.** It goes down by 0.25 kcal/mol (R10_100) and 0.77 (R10_080), the same direction as the gas-phase scan (−3.35 vs −2.10 at 3.2 Å).
- **The barrier heights are not distinguishable with 20 pulls.** In solute mode the uncertainty is ±0.3 to ±0.6.
- **The barrier moves outward with MACE,** to about 5.5 Å in both systems. A possible reason, NOT tested: MACE's NH3…NCCH3 attraction vanishes beyond about 5 Å, while the force field still attracts out to 6-8 Å.
- **MACE is much softer at short range.** At 2.5 Å the free energy is 9.3 vs 11.8 and 5.5 vs 12.0; the gas phase gives 6.4 vs 9.7 at 2.6 Å.
- **Protocol bias.** For `none` with the same snapshots, 200 ps pulls give bound +0.23 / barrier 0.36 (R10_100), while 1 ns gives +0.54 / 0.20. Finite-sampling bias at 200 ps is therefore about 0.3 kcal/mol in absolute values. none vs solute is compared at the same speed; compare only differences.

## Round 5: RESP charges, force field, paper protocol (`resp1ns`; 2026-12-13)
Corrected cup with HF/6-31G* RESP charges for CCN and NH3 (`--charges resp`; nitrile N −0.511 instead of −0.376),
1 ns production with 20 snapshots, then 20 pulls of 1 ns. The cup stays intact (nn 3.05 Å, dr 0.26-0.28 Å).

| system | charges | bound min | barrier (all samples) | found | position (Å) | peak = min + barrier | dissipation |
|---|---|---|---|---|---|---|---|
| R10_100 | AM1-BCC (ct1ns) | +0.54 | 0.20 ± 0.05 | 96% | 3.70 ± 0.04 | 0.74 | 0.07 |
| R10_100 | RESP (resp1ns) | +0.69 | 0.43 ± 0.05 | 100% | 3.70 ± 0.03 | 1.12 | 0.13 |
| R10_100 | SI Table S6 | 0.58 | 0.56 | | ~4.0 | 1.15 | |
| R10_080 | AM1-BCC (ct1ns) | −0.08 | 0.43 ± 0.03 | 100% | 4.98 ± 0.14 | 0.35 | 0.04 |
| R10_080 | RESP (resp1ns) | +0.24 | 0.36 ± 0.03 | 100% | 4.65 ± 0.27 | 0.60 | 0.10 |
| R10_080 | SI Table S6 | 0.27 | 0.27 | | | 0.54 | |

Readings (Claude, 2026-12-13):
- **RESP brings all four Table S6 numbers to within about 0.1 kcal/mol.** With AM1-BCC they were off by up to 0.4. Under RESP the bound minimum is 0.69 / 0.24 (SI 0.58 / 0.27) and the peak is 1.12 / 0.60 (SI 1.15 / 0.54).
- **The barrier order now matches the SI: R10_100 > R10_080.** The barrier difference is 0.07 ± 0.06, so the order of the heights alone is only weakly resolved. The bound states are clearly ordered: 0.69 vs 0.24.
- **The R10_100 barrier is still 0.13 lower than the SI's, and 0.3 Å closer in.** R10_080's is 0.09 higher.
- **Charges were the main cause of the earlier mismatch,** as estimated in #29. The cup LJ fix and RESP together give a force-field baseline that reproduces SI Table S6 semi-quantitatively.
- **Round 4 (none vs MACE solute) used AM1-BCC charges.** The solute–water coupling in `--ml solute` uses these charges, so a RESP version of round 4 would be the consistent comparison.
- The gas-phase scan in `slurm_analyse.sh` still uses AM1-BCC charges for the force-field column.

## Round 6: force field vs MACE with RESP charges (`nonresp200` vs `soluteresp200`; 2026-12-13)
Same as round 4, but with `--charges resp`. `none` starts from the eq_resp1ns snapshots; `solute` from its own
1 ns equilibration (eq_solute_resp1ns; cup intact, nn 3.06 Å). 20 pulls of 200 ps each.

| system, mode | bound min (r0 ≤ 3.6) | barrier (all samples) | found | position (Å) | end (2.5 Å) | dissipation |
|---|---|---|---|---|---|---|
| R10_100 none | +0.57 at 3.14 | 0.45 ± 0.13 | 100% | 3.78 ± 0.11 | 11.46 | 0.50 |
| R10_100 solute | +0.66 at 3.58 (edge: no contact well) | −0.14 ± 0.18 | 34% | 5.32 ± 0.06 | 9.74 | **0.95 > kT** |
| R10_080 none | +0.04 at 3.22 | 0.41 ± 0.06 | 100% | 4.26 ± 0.35 | 11.95 | 0.23 |
| R10_080 solute | −0.44 at 3.58 (edge) | 0.58 ± 0.24 | 89% | 5.59 ± 0.16 | 5.75 | 0.38 |

Profile values (kcal/mol, every 0.3 Å) show the shape behind these numbers:
- **R10_100 solute** has its free-energy minimum at about 4.3 Å (−0.19 ± 0.15), not at contact. The contact region at 3.1 Å is +1.05 ± 0.25, so there is no contact well. The water count at the nitrile N stays higher than with the force field down to about 3.3 Å.
- **R10_080 solute** has a broad well from 4.6 to 3.4 Å at −0.3 to −0.5. Water stays on the nitrile N (1.3-1.4) where the force field strips it to 0.8-1.1.

Readings (Claude, 2026-12-13):
- **With RESP, the MACE result changes qualitatively in the buried pocket.** With AM1-BCC charges MACE deepened the contact well; with RESP it removes it, and the ammonia prefers about 4.3 Å, probably water-bridged. This is a hypothesis; the structures have not been checked.
- **A likely reason is the mechanical-embedding imbalance.** In `--ml solute`, the CCN-NH3 hydrogen bond comes from MACE, which is independent of the force-field charges, while the CCN/NH3-water interactions come from the force-field charges. RESP makes the nitrile N more negative (−0.511 vs −0.376), which strengthens the water-nitrile hydrogen bond but not the ammonia-nitrile one. Water then wins the competition for the nitrile N. In the pure force field both bonds get stronger together.
- **So the ML/MM result depends on the MM charges at the level of 0.5-1 kcal/mol,** as large as the effect under study. With mechanical embedding, "MACE on the solute" is not a clean test of a better hydrogen bond. Cleaner tests: `--ml all` (water on MACE too), or charges for the solute–water terms that are consistent with MACE.
- **R10_100 solute dissipation is 0.95 kcal/mol, above kT.** The contact region (r0 < 3.5 Å) is therefore biased upward and the "no contact well" reading is uncertain there. The outer well at about 4.3 Å comes before most of the dissipation.
- The force field alone with RESP at 200 ps (none) agrees with resp1ns within the expected about 0.1-0.3 speed bias.

## Gas-phase hydrogen-bond balance (`hbscan`, job 263382; 2026-12-13)
Rigid monomers, one orientation each, well depths in kcal/mol. The AM1-BCC and MACE NH3 columns reproduce the earlier `scan` (−2.10, −3.35).

| setup (what the simulation sees) | NH3···N≡C | H2O···N≡C | ratio NH3/H2O |
|---|---|---|---|
| `--ml none`, AM1-BCC | −2.10 | −3.76 | 0.56 |
| `--ml none`, RESP | −2.86 | −4.75 | 0.60 |
| `--ml solute`, AM1-BCC (round 4) | −3.35 (MACE) | −3.76 (FF) | **0.89** |
| `--ml solute`, RESP (round 6) | −3.35 (MACE) | −4.75 (FF) | 0.70 |
| everything on MACE (reference) | −3.35 | −4.94 | 0.68 |

Readings (Claude, 2026-12-13). These correct the round-6 reading above:
- **Round 4 (AM1-BCC + MACE solute) was the imbalanced setup.** Ammonia was favoured over water by 0.89, against 0.68 if everything were on MACE. This likely exaggerated the MACE wells in round 4.
- **Round 6 (RESP + MACE solute) is balanced like all-MACE (0.70 vs 0.68), at least for this crude measure.** RESP charges make mechanical embedding consistent with MACE's own water–nitrile bond (−4.75 vs −4.94). Round 6 is therefore the more trustworthy ML/MM comparison.
- **The simple two-bond balance does NOT explain the lost contact well in R10_100.** By the ratio, round 6 should favour ammonia slightly more than the RESP force field (0.70 vs 0.60), yet it loses the contact well. R10_080 behaves as the ratio predicts (MACE deeper by about 0.5).
- **Remaining candidates for R10_100:**
  1. Sampling bias: the dissipation is 0.95 > kT, and the bias pushes the contact region up.
  2. The shape of MACE's NH3···NCCH3 curve. It is more repulsive at 2.8 Å (+1.55 vs −0.88 RESP), and it has no attraction beyond about 5.5 Å (0.00 vs −0.32 at 6 Å), which the force field still provides while the probe desolvates in the pocket.
  Slower MACE pulls in R10_100 would separate (1) from (2).

## Round 7: 60 RESP pulls and large rigid methanes (`resp1ns+resp1nsb+resp1nsc`, `resptrappek`; analysed 2026-12-15)
Force field, RESP charges, paper protocol (1 ns production, 20 x 1 ns pulls per set). `resp1nsb`/`resp1nsc` are independent equilibrations (seeds 2/3) of the corrected cup; `resptrappek` uses the old TraPPE-like methane LJ with the cup held at 1000 kcal/mol/A^2 in equilibration too (`--cup-lj trappe --cup-k 1000`). kcal/mol, A.

| run | system | bound min | barrier | position | top | dissipation |
|---|---|---|---|---|---|---|
| resp1ns | R10_100 | 0.69 | 0.43 +/- 0.05 | 3.70 | 1.12 | 0.13 |
| resp1nsb | R10_100 | 0.65 | 0.36 +/- 0.06 | 3.65 | 1.01 | 0.07 |
| resp1nsc | R10_100 | 0.71 | 0.39 +/- 0.05 | 3.70 | 1.10 | 0.10 |
| **pooled 60** | R10_100 | **0.69** | **0.39 +/- 0.03** | **3.68** | **1.08** | 0.10 |
| resptrappek | R10_100 | 0.41 | 1.14 +/- 0.07 | 4.00 | 1.55 | 0.18 |
| SI Table S6 | R10_100 | 0.58 | 0.56 | ~4.0 | 1.15 | |
| resp1ns | R10_080 | 0.24 | 0.36 +/- 0.03 | 4.65 | 0.60 | 0.10 |
| resp1nsb | R10_080 | 0.22 | 0.28 +/- 0.04 | 4.41 | 0.50 | 0.04 |
| resp1nsc | R10_080 | 0.27 | 0.31 +/- 0.04 | 4.41 | 0.58 | 0.10 |
| **pooled 60** | R10_080 | **0.24** | **0.31 +/- 0.02** | **4.44** | **0.55** | 0.08 |
| resptrappek | R10_080 | -0.09 | 0.48 +/- 0.06 | 4.99 | 0.39 | 0.13 |
| SI Table S6 | R10_080 | 0.27 | 0.27 | | 0.54 | |

Cup shape (check_cup): eq_resp_trappek nn 3.05 A, mean shift 0.05 A, pocket in6 3.22 (R10_100) / 3.46 (R10_080) vs built 3.18 / 3.48: rigid and intact. eq_resp1nsb/c match eq_resp1ns (nn 3.05-3.07, shift 0.27).

Readings (Claude, 2026-12-15):
- **Statistics are not the reason for the small shielding contrast.** Batch-to-batch spread (0.36-0.43 buried, 0.28-0.36 exposed) matches the bootstrap SDs. Pooled contrast (buried minus exposed barrier) is 0.08 +/- 0.04, about 2 SD above zero but well below the SI's 0.29. Energy levels (bound minima, barrier tops) stay within about 0.1 of the SI.
- **The contrast is set by the cup methanes.** Larger methanes held rigid give a contrast of 0.66 +/- 0.09, overshooting the SI, with the R10_100 barrier at exactly the SI position (4.00 A) but twice the SI height (1.14 vs 0.56), and bound states 0.3 lower. The SI's values lie between our two cup models. Two things changed at once (LJ size/depth and rigidity in equilibration), so the run does not say which matters; pull restraints on the cup are the same (1000) in both.
- Consequence for the talk: the force field reproduces the SI's levels and the sign of the contrast; its size depends on methane parameters the SI does not fully specify. Cheap next test: an intermediate methane LJ, or ask the authors for their input files.

## ANI-2x gas-phase hydrogen-bond scan (`hbscan --model ani2x`, job 266904; 2026-12-14)
Same rigid geometries as the MACE hbscan. Well depths, kcal/mol:

| | NH3···N≡C | H2O···N≡C | ratio |
|---|---|---|---|
| FF RESP | -2.86 (3.1 A) | -4.75 (3.0 A) | 0.60 |
| all MACE-OFF23 small | -3.35 (3.2 A) | -4.94 | 0.68 |
| all ANI-2x | -2.43 (3.3 A) | -4.81 (3.1 A) | 0.51 |
| `--ml solute` ANI-2x + RESP | -2.43 | -4.75 | 0.51 |

Readings (Claude, 2026-12-15):
- **The two MLIPs agree on the water-nitrile bond (-4.81 vs -4.94) but disagree on the ammonia-nitrile bond by 0.9 kcal/mol (-2.43 vs -3.35)**, on opposite sides of the RESP force field (-2.86). That is larger than every effect in the SMD profiles, so ML/MM results here are only as good as the MLIP's NH3···NCCH3 curve. A QM reference (toy_model/qm_hbond.py) would decide between them.
- ANI-2x is more repulsive at short range (+2.87 at 2.8 A vs MACE +1.55, FF -0.88) and its interaction vanishes by 5 A (MACE by 6 A).
- With ANI on the solute and RESP charges the balance ratio (0.51) equals all-ANI, so an ANI `--ml solute` run would be balanced in this measure.

## Figures (docs/figures, made by `python docs/plot_profiles.py` from docs/profiles/, the profile CSVs copied from the cluster)
Shaded bands are ±1 SD over the 500 half-set bootstraps.
- `fig1_ff_vs_mace.png`: round 6, force field vs MACE on the solute with RESP charges, with the smoothed water count at the nitrile N.
- `fig1b_ff_vs_mace_am1bcc.png`: the same comparison with AM1-BCC charges (round 4).
- `fig2_cup_fix_vs_si.png`: force-field baseline with the paper protocol, old vs corrected cup, with the SI Table S6 bound minimum and barrier top.
- `fig3_pull_speed.png`: force field on the corrected cup, 1 ns vs 200 ps pulls (the ~0.3 kcal/mol speed bias).
- `fig4_contrast_cup.png`: barrier heights, buried vs exposed, for the SI, our standard cup (60 RESP pulls) and the larger rigid methanes (made by `python docs/plot_slides.py` from the numbers above).
- `fig5_hbond_ff_mace_ani.png`: gas-phase NH3···NCCH3 curves, force field (RESP) vs MACE-OFF23 small vs ANI-2x (same script).
