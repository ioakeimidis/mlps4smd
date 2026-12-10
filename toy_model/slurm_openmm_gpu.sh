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
# Partition: iqtc10_g1819.q (account g21 may use it; other GPU partitions open to g21: iqtc13_g1819.q,
# iqtc10.q, iqtc09_gpu.q). Override at submission with  sbatch -p OTHER.q ...
#SBATCH -p iqtc10_g1819.q
#SBATCH -A g21
#SBATCH --gres=gpu:1
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 2
#SBATCH -o %x_%j.out

set -e
# conda: sbatch passes on the submitting shell's environment; activate the env explicitly anyway
if ! command -v conda >/dev/null 2>&1; then source ~/.bashrc; fi
eval "$(conda shell.bash hook)"
conda activate openmm
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

ARGS=("$@")
if [ -n "$SLURM_ARRAY_TASK_ID" ]; then
  SNAP=$(printf "%02d" "$SLURM_ARRAY_TASK_ID")
  ARGS=("${ARGS[@]//SNAP/$SNAP}")
fi

echo "host $(hostname); job $SLURM_JOB_ID; CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}; started $(date)"
nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv 2>/dev/null || echo "nvidia-smi not found"
SCRIPT_DIR=${SMD_DIR:-..}   # jobs run inside build_TAG/, the script is one level up
python "$SCRIPT_DIR/smd_openmm.py" "${ARGS[@]}"
echo "finished $(date)"
