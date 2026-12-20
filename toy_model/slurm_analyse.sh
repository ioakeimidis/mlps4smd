#!/bin/bash
# Jarzynski analysis of all finished pulls, the cup-shape check (about a minute; a GPU node only because CPU nodes cannot see the folder), plus the gas-phase NH3...NCCH3 scan.
# Run from toy_model/:   sbatch slurm_analyse.sh            (modes none and solute)
#                        sbatch slurm_analyse.sh none solute all
#                        sbatch slurm_analyse.sh resp1ns resp1nsb resp1ns+resp1nsb+resp1nsc   (+ pools labels)
#                        SUFFIX=_aa sbatch slurm_analyse.sh aa      (folders build_R10_*_aa, the all-atom builds)
# Output: analyse_JOBID.out here; profile_MODE.* in each build_R10_*/ folder.
#SBATCH -J analyse
# iqtc09.q nodes do not mount /g1819work-3 (where /g21people lives): a job there failed at once with exit 0:53.
#SBATCH --partition=iqtc10_g1819.q
#SBATCH --qos=iqtc10_g1819_g21
#SBATCH --gres=gpu:1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:30:00
#SBATCH --output=%x_%j.out

. /etc/profile
module load anaconda/2025.06 || exit 1
source "$(conda info --base)/etc/profile.d/conda.sh" || exit 1
conda activate "${CONDA_ENV:-openmmml-mace}" || exit 1
PY="$CONDA_PREFIX/bin/python"
export PYTHONUNBUFFERED=1
TOP=${SLURM_SUBMIT_DIR:-$PWD}
MODES=("$@"); [ ${#MODES[@]} -eq 0 ] && MODES=(none solute)

for SYS in R10_100 R10_080; do
  cd "$TOP/build_$SYS${SUFFIX}" || continue
  for ML in "${MODES[@]}"; do
    # A label joined with + (e.g. resp1ns+resp1nsb+resp1nsc) pools the work files of all its parts.
    IFS='+' read -ra PARTS <<< "$ML"
    FILES=()
    for P in "${PARTS[@]}"; do FILES+=($(ls work_${P}_[0-9][0-9].csv 2>/dev/null)); done
    n=${#FILES[@]}
    echo; echo "################ $SYS $ML: $n work files"
    [ "$n" -gt 0 ] || continue
    "$PY" ../jarzynski.py "${FILES[@]}" --out "profile_${ML//+/_}" --label "$SYS $ML"
  done
done

echo; echo "################ cup shape in every equilibration (check_cup.py, issue #29)"
cd "$TOP" && "$PY" check_cup.py || echo "check_cup failed"

echo; echo "################ gas-phase scan (force field vs MACE-OFF23 small, CPU)"
cd "$TOP/build_R10_100" && "$PY" ../smd_openmm.py scan --prmtop system.prmtop --inpcrd system.inpcrd --platform CPU \
  || echo "scan failed (does not affect the analysis above)"
echo "finished $(date)"
