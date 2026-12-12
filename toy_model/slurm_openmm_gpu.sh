#!/bin/bash
# Slurm job for one smd_openmm.py stage on one GPU. Everything after the script name is passed to
# smd_openmm.py. Submit from inside build_TAG/ (the script expects smd_openmm.py one level up).
# In an array job (sbatch --array=0-9) the text SNAP in the arguments becomes the task number,
# zero-padded (task 0 -> 00, task 9 -> 09).
#
#   sbatch -J check  ../slurm_openmm_gpu.sh check --prmtop system.prmtop --inpcrd system.inpcrd
#   sbatch -J eq_all ../slurm_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd --ml all ...
#   sbatch -J pull_all --array=0-9 ../slurm_openmm_gpu.sh pull --prmtop system.prmtop --ml all \
#          --snapshot eq_all/snap_SNAP.npz --out work_all_SNAP.csv --seed 1SNAP
#
# ---- GPU partition + QOS: exactly ONE pair active (lines starting '#SBATCH'); the others are switched off
# ('##SBATCH' is ignored by Slurm). To switch: add a '#' to the active pair, remove one '#' from the pair you
# want. Or leave the file alone and override at submission:  sbatch -p PARTITION --qos=QOS ...
# Partitions and QOS are the ones account g21 may use (sacctmgr, 2026-12-10); GPU names from sinfo, some
# truncated there ("..."); see them in full with  sinfo -p PARTITION -o "%P %N %50G".
#
# iqtc10_g1819.q : 6 nodes nodeg[11-16], GeForce RTX ..., no time limit. DEFAULT (used by the ethanol_ani job)
#SBATCH --partition=iqtc10_g1819.q
#SBATCH --qos=iqtc10_g1819_g21
#
# iqtc13_g1819.q : 2 nodes merry[01-02], GeForce RTX ..., no time limit
##SBATCH --partition=iqtc13_g1819.q
##SBATCH --qos=iqtc13_g1819_g21
#
# iqtc10.q       : 4 nodes nodeg[1-3,5], GeForce RTX ..., no time limit
##SBATCH --partition=iqtc10.q
##SBATCH --qos=iqtc10_g21
#
# iqtc09_gpu.q   : 1 node g9noder25o, GeForce RTX ..., no time limit
##SBATCH --partition=iqtc09_gpu.q
##SBATCH --qos=iqtc09_gpu
#
# qchem.q        : 1 node g9noder25, GeForce RTX ..., no time limit
##SBATCH --partition=qchem.q
##SBATCH --qos=normal
#
# fartor.q       : 2 nodes g18gpu01, g19gpu01, GeForce GTX 1070 (oldest GPU), 1-DAY LIMIT: also lower --time below
##SBATCH --partition=fartor.q
##SBATCH --qos=fartor
#
# Not open to account g21 (sinfo lists them, sacctmgr does not): g3gpu.q (Tesla K40m / P100), g4gpu.q
# (RTX PRO 6000), g6gpu03.q (RTX 2080), g16gpu.q, iqtc09_g1112.q, iqtc13.q. g1819work.q is open to g21 but
# not in sinfo output (no GPU info).
# ---------------------------------------------------------------------------------------------------------
#SBATCH --gres=gpu:1
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G                     # 8G was killed (out of memory) with --ml all
#SBATCH --time=1-00:00:00             # QOS max wall time (2-00:00:00 was refused: QOSMaxWallDurationPerJobLimit)
#SBATCH --output=%x_%j.out

# conda setup as in the user's working ethanol_ani job
# Enable set -e after sourcing /etc/profile and conda hooks so benign non-zero tests inside them cannot abort the job.
. /etc/profile
module load anaconda/2025.06 || { echo "ERROR: cannot load module anaconda/2025.06" >&2; exit 1; }
source "$(conda info --base)/etc/profile.d/conda.sh" || { echo "ERROR: cannot source conda.sh" >&2; exit 1; }
CONDA_ENV=${CONDA_ENV:-openmmml-mace}   # clone of openmmml + pip mace-torch 0.3.4 (2026-12-10)
conda activate "$CONDA_ENV" || { echo "ERROR: cannot activate conda env $CONDA_ENV" >&2; exit 1; }
set -e
PY="$CONDA_PREFIX/bin/python"   # full path: PATH ordering is unreliable with the anaconda module
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
export PYTHONUNBUFFERED=1      # progress lines reach the log at once (and survive a crash)
export PYTHONFAULTHANDLER=1    # on a segmentation fault, print the Python line that crashed
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True   # less GPU memory fragmentation (MACE on ~3700 atoms uses ~23 of 24 GB)

ARGS=("$@")
if [ -n "$SLURM_ARRAY_TASK_ID" ]; then
  SNAP=$(printf "%02d" "$SLURM_ARRAY_TASK_ID")
  ARGS=("${ARGS[@]//SNAP/$SNAP}")
fi

echo "host $(hostname); job $SLURM_JOB_ID; CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}; started $(date)"
nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv 2>/dev/null || echo "nvidia-smi not found"
SCRIPT_DIR=${SMD_DIR:-..}   # jobs run inside build_TAG/, the script is one level up
echo "Using interpreter: $PY"
# GPU memory every 30 s into gpumem_JOBID.log (to tell a GPU out-of-memory crash from other crashes)
(nvidia-smi --query-gpu=timestamp,memory.used,memory.total --format=csv,noheader -l 30 > "gpumem_${SLURM_JOB_ID}.log" 2>/dev/null &)
# Up to 3 attempts if the program is killed by a signal (segfault 139, OOM kill 137): pulls continue from
# their checkpoint, equilibrations from their last snapshot (--resume). Ordinary errors (exit 1) are not retried.
STAGE=${ARGS[0]}
for ATTEMPT in 1 2 3; do
  EXTRA=()
  if [ "$ATTEMPT" -gt 1 ] && [ "$STAGE" = equil ]; then EXTRA=(--resume); fi
  "$PY" "$SCRIPT_DIR/smd_openmm.py" "${ARGS[@]}" "${EXTRA[@]}" && RC=0 || RC=$?
  if [ "$RC" -eq 0 ] || [ "$RC" -lt 128 ]; then break; fi
  echo "attempt $ATTEMPT ended with signal exit code $RC at $(date); retrying"
done
[ "$RC" -eq 0 ] || { echo "failed with exit code $RC"; exit "$RC"; }
echo "finished $(date)"
