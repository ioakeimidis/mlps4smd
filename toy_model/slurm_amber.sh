#!/bin/bash
# Slurm job for the paper's protocol in Amber (run A of docs/replication_plan.md), with the cluster's
# module amber/26 (found 2026-12-17 on nodeg16 of iqtc10_g1819.q). Engine: pmemd.cuda on one GPU (default),
# or SANDER=sander for serial CPU sander. Submit from inside build_TAG/ (inputs and scripts are in toy_model/).
#
#   sbatch -J am_full ../slurm_amber.sh full                     whole protocol in ONE job, pulls one after another
#                       (pmemd.cuda on an RTX 3080, 2026-12-17: 20 ps pull ~10 s, so ~3-4 h per system)
#   PULL_WT=500 sbatch -J am_w500 ../slurm_amber.sh rewt          pulls again from the same prod_*.rst7 with the cup
#                       restraint at 500 instead of 100, in ../build_TAG_w500 (Schmidtke, 2026-12-17: "quite heavy")
#   sbatch -J am_quick ../slurm_amber.sh quick                   5-min plumbing test in ../quick_TAG (numbers mean nothing)
#   sbatch -J am_eq ../slurm_amber.sh equil                  minimise, heat, 1 ns production -> prod_01..20.rst7
#   sbatch -J am_pull --array=1-20 ../slurm_amber.sh pull    one 1 ns pull per task, from prod_NN.rst7
#   sbatch -J am_ana ../slurm_amber.sh analyse               work CSVs + Jarzynski profile -> analyse_amber.out
#
# All three at once, each waiting for the previous one (one line, from inside build_TAG/):
#   E=$(sbatch --parsable -J am_eq ../slurm_amber.sh equil) && P=$(sbatch --parsable -J am_pull --array=1-20 --dependency=afterok:$E ../slurm_amber.sh pull) && sbatch -J am_ana --dependency=afterok:$P ../slurm_amber.sh analyse
#
# Partition: the GPU nodes have the amber modules and see /g21people. Override with  sbatch -p PARTITION --qos=QOS ...
# Analysis uses python3 from the anaconda module (numpy, scipy, matplotlib).
# Expected time (UNMEASURED): pmemd.cuda minutes per ns; serial sander ~1.3 h per ns at 2 fs on the user's Mac.
#SBATCH --partition=iqtc10_g1819.q
#SBATCH --qos=iqtc10_g1819_g21
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=1-00:00:00
#SBATCH --output=%x_%A_%a.out

. /etc/profile
module load "${AMBER_MODULE:-amber/26}" || { echo "ERROR: cannot load module ${AMBER_MODULE:-amber/26}" >&2; exit 1; }
module load anaconda/2025.06 || { echo "ERROR: cannot load module anaconda/2025.06" >&2; exit 1; }
export SANDER=${SANDER:-pmemd.cuda}
command -v "$SANDER" >/dev/null || { echo "ERROR: $SANDER not found after module load" >&2; exit 1; }
set -e
export OMP_NUM_THREADS=1
TM=$(cd .. && pwd)
[ -f system.prmtop ] || { echo "ERROR: run this from inside a build_TAG folder (no system.prmtop here)" >&2; exit 1; }
echo "$(date) host $(hostname) stage ${1:-?} in $PWD; engine: $(command -v $SANDER); python3: $(command -v python3)"
[ "$SANDER" = "pmemd.cuda" ] && nvidia-smi --query-gpu=name --format=csv,noheader

case "$1" in
  full)
    B=$(basename "$PWD"); cd "$TM" && NPAR=1 bash run_amber_protocol.sh "$B" ;;
  rewt)   # same equilibration, pulls again with another cup restraint: PULL_WT=500 sbatch ../slurm_amber.sh rewt
    W=${PULL_WT:?set PULL_WT, e.g. PULL_WT=500 sbatch ../slurm_amber.sh rewt}
    ls prod_20.rst7 >/dev/null || { echo "ERROR: no prod_*.rst7 here: run full first" >&2; exit 1; }
    R=$(basename "$PWD")_w$W; rm -rf "../$R"; mkdir "../$R"
    cp system.prmtop system.inpcrd system_solvated.pdb prod_??.rst7 "../$R/"
    cd "$TM" && SKIP_EQUIL=1 NPAR=1 bash run_amber_protocol.sh "$R" ;;
  quick)
    Q=quick_$(basename "$PWD"); rm -rf "../$Q"; mkdir "../$Q"; cp system.prmtop system.inpcrd system_solvated.pdb "../$Q/"
    cd "$TM" && QUICK=1 NPAR=1 bash run_amber_protocol.sh "$Q" ;;
  equil)
    cp "$TM"/{min.in,heat1.in,heat2.in,prod.in,pull.in,run_equil.sh,run_pull.sh} .
    bash run_equil.sh ;;
  pull)
    N=${SLURM_ARRAY_TASK_ID:?submit pulls as an array job: --array=1-20}
    bash run_pull.sh "$N" ;;
  analyse)
    python3 "$TM"/dump2csv.py pull_*/work.dat
    python3 "$TM"/jarzynski.py pull_*/work.dat.csv --out profile_amber --label "$(basename "$PWD") sander" | tee analyse_amber.out ;;
  *) echo "usage: sbatch ../slurm_amber.sh full|rewt|quick|equil|pull|analyse" >&2; exit 1 ;;
esac
echo "$(date) done"
