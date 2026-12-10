#!/bin/bash
# Grid Engine job for one smd_openmm.py stage on a GPU node. Everything after the script name is
# passed to smd_openmm.py. In an array job (qsub -t 1-10) the text SNAP in the arguments is replaced
# by the task number minus one, zero-padded (task 1 -> 00, task 10 -> 09).
#
#   qsub -N check  qsub_openmm_gpu.sh check --prmtop system.prmtop --inpcrd system.inpcrd
#   qsub -N eq_all qsub_openmm_gpu.sh equil --prmtop system.prmtop --inpcrd system.inpcrd --ml all ...
#   qsub -N pull_all -t 1-10 qsub_openmm_gpu.sh pull --prmtop system.prmtop --ml all \
#        --snapshot eq_all/snap_SNAP.npz --out work_all_SNAP.csv --seed 1SNAP
#
# CHECK BEFORE THE FIRST RUN (names below are a guess):
#   queue name   : qconf -sql            (look for the GPU queue, something like iqtc10g1819)
#   GPU resource : qconf -sc | grep -i gpu   (if a 'gpu' complex exists, uncomment the -l line)
#$ -q iqtc10g1819.q
##$ -l gpu=1
#$ -pe smp 1
#$ -cwd
#$ -j y
#$ -S /bin/bash

set -e
# load conda in a batch shell, then the env that has OpenMM, openmm-ml, torch and mace
if ! command -v conda >/dev/null 2>&1; then source ~/.bashrc; fi
eval "$(conda shell.bash hook)"
conda activate openmm
export OMP_NUM_THREADS=1

ARGS=("$@")
if [ -n "$SGE_TASK_ID" ] && [ "$SGE_TASK_ID" != "undefined" ]; then
  SNAP=$(printf "%02d" $((SGE_TASK_ID - 1)))
  ARGS=("${ARGS[@]//SNAP/$SNAP}")
fi

echo "host $(hostname); CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}; started $(date)"
nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv 2>/dev/null || echo "nvidia-smi not found"
SCRIPT_DIR=${SMD_DIR:-..}   # jobs run inside build_TAG/, the script is one level up
python "$SCRIPT_DIR/smd_openmm.py" "${ARGS[@]}"
echo "finished $(date)"
