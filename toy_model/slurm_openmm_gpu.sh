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
# Partition and QOS follow a job that already ran on this cluster (the user's ethanol_ani test).
# Other GPU partitions open to account g21: iqtc13_g1819.q, iqtc10.q, iqtc09_gpu.q; to use one, override
# BOTH lines at submission, e.g.  sbatch -p iqtc13_g1819.q --qos=iqtc13_g1819_g21 ...
#SBATCH --partition=iqtc10_g1819.q
#SBATCH --qos=iqtc10_g1819_g21
#SBATCH --gres=gpu:1
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=2-00:00:00
#SBATCH --output=%x_%j.out

set -e
# conda setup as in the user's working ethanol_ani job
. /etc/profile
module load anaconda/2025.06
source "$(conda info --base)/etc/profile.d/conda.sh"
CONDA_ENV=${CONDA_ENV:-openmmml}
conda activate "$CONDA_ENV" || { echo "ERROR: cannot activate conda env $CONDA_ENV" >&2; exit 1; }
PY="$CONDA_PREFIX/bin/python"   # full path: PATH ordering is unreliable with the anaconda module
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

ARGS=("$@")
if [ -n "$SLURM_ARRAY_TASK_ID" ]; then
  SNAP=$(printf "%02d" "$SLURM_ARRAY_TASK_ID")
  ARGS=("${ARGS[@]//SNAP/$SNAP}")
fi

echo "host $(hostname); job $SLURM_JOB_ID; CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}; started $(date)"
nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv 2>/dev/null || echo "nvidia-smi not found"
SCRIPT_DIR=${SMD_DIR:-..}   # jobs run inside build_TAG/, the script is one level up
echo "Using interpreter: $PY"
"$PY" "$SCRIPT_DIR/smd_openmm.py" "${ARGS[@]}"
echo "finished $(date)"
