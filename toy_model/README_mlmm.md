# ML/MM steered MD of the toy binding site: how to run it on the HPC

Status: written 2026-12-10, **not yet run anywhere**. Nothing here is a result.

What this does: the SMD protocol of Schmidtke et al. 2011 (SI p. S16) for two systems, run three ways with one
script (`smd_openmm.py`), all at the same pulling speed so that they can be compared:

| `--ml`   | ML potential (MACE-OFF23 small) computes            | stays on the Amber force field          |
|----------|-----------------------------------------------------|-----------------------------------------|
| `none`   | nothing (force-field baseline)                      | everything                              |
| `solute` | acetonitrile + ammonia (the H-bond itself)          | all water, cup                          |
| `all`    | acetonitrile + ammonia + all water                  | methane cup only (LJ spheres, no charge)|

Systems: **R10_100** (nitrile in line with the cup, A0 = 3.8 A^2, the paper's "buried" case) and **R10_080**
(nitrile 2 A towards the sphere centre, A0 = 29 A^2, "exposed"). They are the pair of SI Table S6, so we have the
paper's numbers at 300 K: barrier above the bound state 0.56 kcal/mol (R10_100) and 0.27 kcal/mol (R10_080).
Barrier position for R10_100: about 4.0 A (SI p. S23).

Protocol per system and mode: force-field minimisation and heating (as the paper), switch to the chosen
Hamiltonian, 20 ps discarded + 200 ps production with C and N restrained, 10 snapshots, then 10 pulls of 200 ps
from 7.0 to 2.5 A (paper: 20 pulls of 1 ns), spring 5000 kcal/mol/A^2, Jarzynski with 500 half-set bootstraps.
Each pull first switches the spring on at 7.0 A (1 ps) and equilibrates with it (5 ps) without counting work:
Jarzynski needs the starting points to be in equilibrium with the spring, and the snapshots are not.
The spring centre moves every 2 fs (`--update-fs`). Moving it in larger jumps adds false dissipation, because the
5000 kcal/mol/A^2 spring oscillates with a ~16 fs period (issue #5: 8.6 kcal/mol of fake free energy at 100 fs updates).

All commands below are typed on the cluster. Lines starting with `#` are comments.

## 0. Get the code onto the cluster (once)

```bash
cd ~                                     # or wherever you keep projects
git clone https://github.com/ioakeimidis/mlps4smd.git     # private repo: needs your GitHub login or a token
cd mlps4smd/toy_model                    # stays on main (has slurm_openmm_gpu.sh and the built systems)
```
If you already cloned earlier, update with `cd ~/mlps4smd && git checkout main && git pull`.
If `git clone` asks for a password and fails, copy the folder from your Mac instead (run both on the Mac):
`ssh portal03 mkdir -p /g21people/YOURUSER/mlps4smd && scp -r toy_model portal03:/g21people/YOURUSER/mlps4smd/`

**Paths on the cluster.** The project lives in `/g21people/$USER/mlps4smd`, not under `~` (`$HOME` is
`/home/...`). Every cluster command below uses `$TM`; set it first in each new shell:
`TM=/g21people/$USER/mlps4smd/toy_model`. On 2026-12-11 a `cd ~/mlps4smd/...` silently failed inside a
submit loop and the jobs started in the wrong folder (FAILED after 4 s); loops now use `cd ... || break`.

## 1. The two systems are already built (nothing to do)

`build_R10_100/` and `build_R10_080/` already contain `system.prmtop`, `system.inpcrd`, `system_solvated.pdb` and
`leap.log`, built by Claude on 2026-12-10 with AmberTools 26 (conda-forge) using `build_system.sh`. Checked:
tleap 0 errors / 0 warnings, total charge 0.000, 18 methanes (type CM, carbon, uncharged), acetonitrile and ammonia
each net 0, N...N = 7.000 A, 1220 (R10_100) and 1224 (R10_080) TIP3P waters, 3688 and 3700 atoms.
To rebuild them yourself (needs AmberTools; interactive CPU session, not on portal03):
```bash
srun -p iqtc09.q --qos=iqtc09_g21 -n 1 --pty bash
cd $TM
bash build_system.sh system_R10_100.pdb R10_100
bash build_system.sh system_R10_080.pdb R10_080
```

## 2. Check job on the GPU (about 10 minutes). Send me its output.

The cluster uses Slurm. `slurm_openmm_gpu.sh` asks for one GPU on partition `iqtc10_g1819.q` with QOS
`iqtc10_g1819_g21`, loads `module load anaconda/2025.06` and activates the conda env `openmmml-mace` (a clone of your `openmmml`
plus `mace-torch` 0.3.4, installed 2026-12-10 with `$CONDA_PREFIX/bin/python -m pip install mace-torch --only-binary=:all:`). Nothing to activate by hand. If the partition is full (`squeue -p iqtc10_g1819.q`),
change both after `sbatch`, e.g. `sbatch -p iqtc13_g1819.q --qos=iqtc13_g1819_g21 ...`. All GPU partitions your account may use
(iqtc10_g1819.q, iqtc13_g1819.q, iqtc10.q, iqtc09_gpu.q, qchem.q, fartor.q) are listed, with their QOS, as
switched-off `##SBATCH` lines at the top of `slurm_openmm_gpu.sh`. To use another env, put `CONDA_ENV=thatname` in front of `sbatch`.

Measured by the check job on 2026-12-10 (R10_100, MACE-OFF23 small, RTX 3090): `--ml solute` 6.1 ns/day
(one 200 ps pull about 0.8 h), `--ml all` 0.42 ns/day at 0.5 fs (one 200 ps pull about 11 h; the step-3
equilibration about 12 h). `--ml none` takes minutes. The check also compares the ML forces with a finite
difference of the ML energy and must print `force check PASSED` for both ML modes before any real run. Run that force check with `--steps 0 --precision double`: in
float32 the `all` total (about 1.2 million kJ/mol) is rounded too coarsely for a finite difference and the check fails
falsely (seen 2026-12-11: diffs 104-171 in float32, 21-47 in float64, same forces to 0.1 kJ/mol/nm in both). The
remaining 3-5 % is finite-difference truncation at the strained tleap geometry (same in both modes). MD uses float32.

```bash
cd $TM/build_R10_100
sbatch -J check ../slurm_openmm_gpu.sh check --prmtop system.prmtop --inpcrd system.inpcrd
squeue -u $USER                          # wait until the job disappears from the list
cat check_*.out                          # paste the whole output back to Claude
```
Expected: `platforms: ... CUDA`, `torch.cuda.is_available() = True`, then for each of `none`, `solute`, `all`
an energy table, a speed in ns/day, a time per 200 ps pull, and `OK`. Any `FAILED` line: stop and send it.
If the compute node has no internet, the MACE model download fails: run this once on `portal03` (seconds,
energies only) to download the weights into `~/.cache`, then resubmit the `sbatch` job above:
```bash
. /etc/profile; module load anaconda/2025.06
source "$(conda info --base)/etc/profile.d/conda.sh" && conda activate openmmml-mace
cd $TM/build_R10_100
"$CONDA_PREFIX/bin/python" ../smd_openmm.py check --prmtop system.prmtop --inpcrd system.inpcrd --platform CPU --modes solute --steps 0
```

Optional, cheap (CPU, seconds; after activating `openmmml-mace` as above) - gas-phase H-bond strength of each Hamiltonian:
```bash
"$CONDA_PREFIX/bin/python" ../smd_openmm.py scan --prmtop system.prmtop --inpcrd system.inpcrd --platform CPU
```

## 3. Equilibrate (one job per system and mode, six in total)

```bash
for SYS in R10_100 R10_080; do
  cd $TM/build_$SYS || break
  for ML in none solute all; do
    sbatch -J eq_${ML}_$SYS ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd \
         --ml $ML --prod-ps 200 --nsnap 10 --discard-ps 20 --outdir eq_$ML
  done
done
```
Check when done (`cat eq_all_R10_100_*.out`): 10 snapshot lines, N...N close to 7.0 A, T close to 300 K,
density near 1.0 g/cm3 for `none` and `solute` (for `all`, the ML water may settle at a somewhat different density;
note the value). 1-3 waters within 3.4 A of the nitrile N is normal for the exposed system; fewer for the buried one.

## 4. Pull (one array job of 10 per system and mode)

```bash
for SYS in R10_100 R10_080; do
  cd $TM/build_$SYS || break
  for ML in none solute all; do
    sbatch -J pull_${ML}_$SYS --array=0-9 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml $ML \
         --snapshot eq_$ML/snap_SNAP.npz --out work_${ML}_SNAP.csv --seed 1SNAP --ps 200
  done
done
```
Each task first prints `spring equilibrated at r0 = 7.00 A ...: N...N = 7.0xx A`, and ends with `wrote work_..._NN.csv: 227 rows, final work ... kcal/mol, largest |r - r0| ... A`.
`largest |r - r0|` should be below about 0.1 A (the spring is stiff); much larger means something pulled apart.

Start step 4 for a system and mode only after its step-3 job has finished (`squeue -u $USER`).

## 5. Analyse (seconds; inside an interactive session: `srun -p iqtc09.q --qos=iqtc09_g21 -n 1 --pty bash`,
then `. /etc/profile; module load anaconda/2025.06; source "$(conda info --base)/etc/profile.d/conda.sh"; conda activate openmmml-mace`)

```bash
cd $TM/build_R10_100
for ML in none solute all; do
  "$CONDA_PREFIX/bin/python" ../jarzynski.py work_${ML}_*.csv --out profile_${ML} --label "R10_100 --ml $ML"
done
```
Repeat in `build_R10_080`. Send back the printed lines and the `profile_*.png` files. What we look for:
a barrier found in most bootstraps for R10_100 and in few for R10_080 with `none` (the paper's pattern), then
whether `solute` and `all` keep, enlarge or remove it. Mean dissipated work well above ~0.6 kcal/mol means the
200 ps pulls are too fast for that case.

## 6. Current protocol (since 2026-12-12; supersedes the run commands in steps 3-5)

Steps 3-5 above were the first round (old cup, 10 x 200 ps). Since issue #29 the cup uses Amber CT LJ (`--cup-lj ct`,
the default) and the paper's restraint strengths. Do everything as batch jobs, from these folders:
`TM=/g21people/$USER/mlps4smd/toy_model`.

Force-field baseline, paper protocol (1 ns production, 20 snapshots, 20 pulls of 1 ns). The pulls wait for their
equilibration (`--dependency`):
```bash
for SYS in R10_100 R10_080; do
  cd $TM/build_$SYS || break
  EQ=$(sbatch --parsable -J eqct_$SYS ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd \
       --ml none --prod-ps 1000 --nsnap 20 --outdir eq_ct1ns)
  sbatch --dependency=afterok:$EQ -J pullct_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml none \
       --snapshot eq_ct1ns/snap_SNAP.npz --out work_ct1ns_SNAP.csv --seed 3SNAP --ps 1000
done
```

Force field vs MACE on the hydrogen bond (20 pulls of 200 ps each; solute equilibration about 5 h, pulls about 1 h):
```bash
for SYS in R10_100 R10_080; do
  cd $TM/build_$SYS || break
  sbatch -J pnone_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml none \
       --snapshot eq_ct1ns/snap_SNAP.npz --out work_nonect200_SNAP.csv --seed 4SNAP --ps 200
  EQ=$(sbatch --parsable -J eqsol_$SYS ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd \
       --ml solute --prod-ps 1000 --nsnap 20 --outdir eq_solute_ct1ns)
  sbatch --dependency=afterok:$EQ -J psol_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml solute \
       --snapshot eq_solute_ct1ns/snap_SNAP.npz --out work_solutect200_SNAP.csv --seed 5SNAP --ps 200
done
```

RESP charges for acetonitrile and ammonia (2026-12-13, issue #29; values from `resp_charges.py`, built into
`smd_openmm.py` as `--charges resp`): the force-field baseline again, paper protocol, labels `resp1ns`:
```bash
for SYS in R10_100 R10_080; do
  cd $TM/build_$SYS || break
  EQ=$(sbatch --parsable -J eqresp_$SYS ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd \
       --ml none --charges resp --prod-ps 1000 --nsnap 20 --outdir eq_resp1ns)
  sbatch --dependency=afterok:$EQ -J presp_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml none \
       --charges resp --snapshot eq_resp1ns/snap_SNAP.npz --out work_resp1ns_SNAP.csv --seed 6SNAP --ps 1000
done
```
Then `sbatch slurm_analyse.sh ct1ns resp1ns`. Pulls refuse a snapshot made with other `--charges`.

Round 6 (2026-12-13, as submitted): force field vs MACE on the solute with RESP, 20 × 200 ps each. `nonresp200`
pulls start from the same `eq_resp1ns` snapshots as `resp1ns`, so `resp1ns` vs `nonresp200` is the RESP pull-speed
check (`docs/fig3_pull_speed_resp.png`); `soluteresp200` needs its own `--ml solute` equilibration:
```bash
for SYS in R10_100 R10_080; do cd $TM/build_$SYS || break; sbatch -J pnoner_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml none --charges resp --snapshot eq_resp1ns/snap_SNAP.npz --out work_nonresp200_SNAP.csv --seed 7SNAP --ps 200; EQ=$(sbatch --parsable -J eqsolr_$SYS ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd --ml solute --charges resp --prod-ps 1000 --nsnap 20 --outdir eq_solute_resp1ns); sbatch --dependency=afterok:$EQ -J psolr_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml solute --charges resp --snapshot eq_solute_resp1ns/snap_SNAP.npz --out work_soluteresp200_SNAP.csv --seed 8SNAP --ps 200; done
```
Then `sbatch slurm_analyse.sh resp1ns nonresp200 soluteresp200`.

More RESP pulls (2026-12-14), to test whether the barrier difference R10_100 − R10_080 (0.07 ± 0.06 with 20
pulls; SI 0.29) is real. Two more independent equilibrations per system (equilibration seeds 2 and 3, labels
`resp1nsb` and `resp1nsc`), each with 20 × 1 ns pulls: 60 pulls per system in all, from three independent
1 ns productions. Same protocol as `resp1ns`; `smd_openmm.py` is unchanged. One line, from anywhere:
```bash
TM=/g21people/g21georgios/mlps4smd/toy_model; for SYS in R10_100 R10_080; do for B in b c; do if [ $B = b ]; then S=2; else S=3; fi; cd $TM/build_$SYS && EQ=$(sbatch --parsable -J eqresp${B}_$SYS ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd --ml none --charges resp --prod-ps 1000 --nsnap 20 --seed $S --outdir eq_resp1ns$B) && sbatch --dependency=afterok:$EQ -J presp${B}_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml none --charges resp --snapshot eq_resp1ns$B/snap_SNAP.npz --out work_resp1ns${B}_SNAP.csv --seed $((S+5))SNAP --ps 1000; done; done
```
Analysis: each batch alone (the spread between them shows how much the result depends on the equilibration),
then all 60 pooled (a label joined with `+` pools its parts):
```bash
cd /g21people/g21georgios/mlps4smd/toy_model && sbatch slurm_analyse.sh resp1ns resp1nsb resp1nsc resp1ns+resp1nsb+resp1nsc
```

Large methanes in an intact cup (2026-12-14, test of why the shielding contrast is too small: SI 0.29, ours
0.07 ± 0.06). The TraPPE-like methanes (the prmtop's) open the 3.0 Å cup under the paper's weak production
restraint (k = 20). If the authors' cup was effectively frozen, they could have used such methanes: a tighter, more
hydrophobic pocket. `--cup-k 1000` restrains the cup to its built geometry during equilibration as stiffly as in
the pulls. RESP charges, otherwise the `resp1ns` protocol; label `resptrappek`. One line:
```bash
TM=/g21people/g21georgios/mlps4smd/toy_model; for SYS in R10_100 R10_080; do cd $TM/build_$SYS && EQ=$(sbatch --parsable -J eqtrk_$SYS ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd --ml none --charges resp --cup-lj trappe --cup-k 1000 --prod-ps 1000 --nsnap 20 --outdir eq_resp_trappek) && sbatch --dependency=afterok:$EQ -J ptrk_$SYS --array=0-19 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml none --charges resp --cup-lj trappe --cup-k 1000 --snapshot eq_resp_trappek/snap_SNAP.npz --out work_resptrappek_SNAP.csv --seed 9SNAP --ps 1000; done
```
Then `cd $TM && sbatch slurm_analyse.sh resp1ns resptrappek`; check_cup.py in the same output should show
`eq_resp_trappek` with nn about 3.0 Å and dr below 0.1 Å (cup intact). Pulls refuse a snapshot with another `--cup-k`.

Analysis, cup check and gas-phase scan, as one job (about a minute). The arguments are the labels in `work_LABEL_NN.csv`:
```bash
cd $TM && sbatch slurm_analyse.sh ct1ns nonect200 solutect200
ls -t $TM/analyse_*.out | head -1 | xargs cat
```
Cluster notes: iqtc09.q nodes cannot see /g21people (exit 0:53); fartor.q has no anaconda module; `--ml all` needs
24 GB GPUs and is shelved. A crashed pull continues from its checkpoint when the same command is resubmitted.

## Differences from the paper (say so in any write-up)
- Engine OpenMM 8.5 (paper: Amber 9). Force field GAFF + AM1-BCC (paper: RESP, hand-assigned vdW types);
  one-site methane with TraPPE-like LJ values still to be verified; TIP3P as in the paper.
- 10 pulls of 200 ps (paper: 20 of 1 ns) from a 200 ps production (paper: 1 ns); snapshots 20 ps apart.
- Binding site held by a 1000 kcal/mol/A^2 restraint on its heavy atoms, not frozen; pulls at constant volume (paper: NPT).
- Spring energy 0.5*k*(r-r0)^2 with k = 5000 kcal/mol/A^2. Amber writes restraints as rk2*(r-r0)^2, so if the
  paper's 5000 was Amber's rk2 the spring was twice as stiff. Both are far into the stiff-spring regime, so the
  profile should not depend on it.
- Barrier = peak minus bound minimum (Table S6 definition); the bound minimum is searched at r0 <= 3.6 A
  (`jarzynski.py --bound-max`), because the bound state can lie above the unbound one.
- Minimiser L-BFGS (paper: steepest descent); time step 1 fs in pulls (0.5 fs with ML water, which is flexible).
- 8 A cut-off with PME for the force field (paper: not stated).
- ML/MM uses mechanical embedding: ML atoms feel the force-field atoms only through force-field charges and LJ.
  With `--ml all` this only concerns the uncharged cup (LJ only), so it is not an approximation for electrostatics.
- `--ml all` water is MACE-OFF water, not TIP3P: its structure and density differ from TIP3P, which is part of
  what is being tested, not a bug.
