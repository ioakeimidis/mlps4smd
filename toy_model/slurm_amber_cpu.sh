#!/bin/bash
# Slurm job for the paper's protocol in sander (run A of docs/replication_plan.md), on ONE CPU core.
# Submit from inside build_TAG/ (the Amber inputs and scripts are one level up, in toy_model/).
#
#   sbatch -J am_eq ../slurm_amber_cpu.sh equil                  minimise, heat, 1 ns production -> prod_01..20.rst7
#   sbatch -J am_pull --array=1-20 ../slurm_amber_cpu.sh pull    one 1 ns pull per task, from prod_NN.rst7
#   sbatch -J am_ana ../slurm_amber_cpu.sh analyse               work CSVs + Jarzynski profile -> analyse_amber.out
#
# All three at once, each waiting for the previous one (one line, from inside build_TAG/):
#   E=$(sbatch --parsable -J am_eq ../slurm_amber_cpu.sh equil) && P=$(sbatch --parsable -J am_pull --array=1-20 --dependency=afterok:$E ../slurm_amber_cpu.sh pull) && sbatch -J am_ana --dependency=afterok:$P ../slurm_amber_cpu.sh analyse
#
# CPU-only job on a GPU partition (no --gres): those nodes see /g21people and have the anaconda module,
# the CPU partition iqtc09.q does not see /g21people. Override with  sbatch -p PARTITION --qos=QOS ...
# Needs conda env mlps4smd-amber on the cluster (AmberTools from conda-forge + numpy, scipy, matplotlib).
# Expected time (UNMEASURED on the cluster; the Mac does 19 ns/day at 2 fs): equil ~1.5-4 h, each pull ~3-6 h.
#SBATCH --partition=iqtc10_g1819.q
#SBATCH --qos=iqtc10_g1819_g21
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=1-00:00:00
#SBATCH --output=%x_%A_%a.out

. /etc/profile
module load anaconda/2025.06 || { echo "ERROR: cannot load module anaconda/2025.06" >&2; exit 1; }
source "$(conda info --base)/etc/profile.d/conda.sh" || { echo "ERROR: cannot source conda.sh" >&2; exit 1; }
conda activate "${CONDA_ENV:-mlps4smd-amber}" || { echo "ERROR: cannot activate conda env" >&2; exit 1; }
set -e
export OMP_NUM_THREADS=1
TM=$(cd .. && pwd)
[ -f system.prmtop ] || { echo "ERROR: run this from inside a build_TAG folder (no system.prmtop here)" >&2; exit 1; }
echo "$(date) host $(hostname) stage ${1:-?} in $PWD; sander: $(which sander)"

case "$1" in
  equil)
    cp "$TM"/{min.in,heat1.in,heat2.in,prod.in,pull.in,run_equil.sh,run_pull.sh} .
    bash run_equil.sh ;;
  pull)
    N=${SLURM_ARRAY_TASK_ID:?submit pulls as an array job: --array=1-20}
    bash run_pull.sh "$N" ;;
  analyse)
    python3 "$TM"/dump2csv.py pull_*/work.dat
    python3 "$TM"/jarzynski.py pull_*/work.dat.csv --out profile_amber --label "$(basename "$PWD") sander" | tee analyse_amber.out ;;
  *) echo "usage: sbatch ../slurm_amber_cpu.sh equil|pull|analyse" >&2; exit 1 ;;
esac
echo "$(date) done"
