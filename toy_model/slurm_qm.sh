#!/bin/bash
# Slurm job for the QM reference of the gas-phase hydrogen-bond scans (qm_hbond.py: wB97M-V/def2-TZVPPD curves,
# then CCSD(T) focal-point energies). CPU only (PySCF), but on a GPU partition because the CPU nodes of
# iqtc09.q cannot see /g21people. Submit from toy_model/ (one line each):
#
#   sbatch -J qm_setup slurm_qm.sh setup        once: makes conda env "qm" (python 3.11 + pyscf wheel), ~5 min
#   sbatch -J qm_test  slurm_qm.sh selftest     ~1 min of QM: must end with SELFTEST PASSED
#   sbatch -J qm_run   slurm_qm.sh run          the real thing; results appended to qm_hbond_results.jsonl
#   sbatch -J qm_dft   slurm_qm.sh run --no-cc  DFT curves only (much faster)
#   sbatch -J qm_rep   slurm_qm.sh report       table from the results file, at any time
#
# A killed or timed-out run can simply be submitted again: finished points are skipped.
# Fewer cores if the job waits for resources:  sbatch -c 8 --mem=24G -J qm_run slurm_qm.sh run
# Runtime UNMEASURED: guess hours for the DFT curves, up to a day or two for all CCSD(T) points on 16 cores.
#SBATCH --partition=iqtc10_g1819.q
#SBATCH --qos=iqtc10_g1819_g21
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gres=none
#SBATCH --cpus-per-task=16
#SBATCH --mem=48G
#SBATCH --time=3-00:00:00
#SBATCH --output=%x_%j.out

. /etc/profile
module load anaconda/2025.06 || { echo "ERROR: cannot load module anaconda/2025.06" >&2; exit 1; }
source "$(conda info --base)/etc/profile.d/conda.sh" || exit 1
ENV=${QM_ENV:-qm}
STAGE=${1:-}; shift || true
echo "$(date) host $(hostname) stage $STAGE in $PWD, ${SLURM_CPUS_PER_TASK:-?} cores"
[ -f qm_hbond.py ] || { echo "ERROR: submit from toy_model/ (qm_hbond.py not here)" >&2; exit 1; }

if [ "$STAGE" = setup ]; then
  conda env list | grep -q "^$ENV " || conda create -y -n "$ENV" python=3.11 numpy scipy || exit 1
  conda activate "$ENV" || exit 1
  "$CONDA_PREFIX/bin/python" -m pip install "pyscf>=2.3" --only-binary=:all: || exit 1
  "$CONDA_PREFIX/bin/python" -c "import pyscf, numpy; print('pyscf', pyscf.__version__, 'numpy', numpy.__version__)"
  exit $?
fi

conda activate "$ENV" || { echo "ERROR: env $ENV missing; run: sbatch -J qm_setup slurm_qm.sh setup" >&2; exit 1; }
PY="$CONDA_PREFIX/bin/python"
export PYTHONUNBUFFERED=1
NT=${SLURM_CPUS_PER_TASK:-8}
export OMP_NUM_THREADS=$NT
MEM=$(( ${SLURM_MEM_PER_NODE:-16000} * 8 / 10 / 1000 ))   # GB for PySCF, 80% of the job's memory
export PYSCF_TMPDIR=${TMPDIR:-$PWD}

case "$STAGE" in
  selftest) "$PY" qm_hbond.py --selftest --threads "$NT" --mem-gb "$MEM" "$@" ;;
  run)      "$PY" qm_hbond.py --threads "$NT" --mem-gb "$MEM" "$@" ;;
  report)   "$PY" qm_hbond.py --report "$@" ;;
  *) echo "usage: sbatch slurm_qm.sh setup|selftest|run|report [qm_hbond.py options]" >&2; exit 1 ;;
esac
