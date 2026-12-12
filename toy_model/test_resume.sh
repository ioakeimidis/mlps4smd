#!/bin/bash
# Test of the crash recovery in smd_openmm.py (equil --resume and pull checkpoints), force field only, ~3 min.
# Run from a build folder:  cd $TM/build_R10_100 && sbatch ../test_resume.sh
# Expected: the summary at the end prints PASS four times.
#SBATCH -J test_resume
#SBATCH --partition=iqtc10_g1819.q
#SBATCH --qos=iqtc10_g1819_g21
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=%x_%j.out

. /etc/profile
module load anaconda/2025.06 || exit 1
source "$(conda info --base)/etc/profile.d/conda.sh" || exit 1
conda activate "${CONDA_ENV:-openmmml-mace}" || exit 1
PY="$CONDA_PREFIX/bin/python"
export PYTHONUNBUFFERED=1
S=../smd_openmm.py
D=test_resume_$SLURM_JOB_ID
mkdir -p "$D"

echo "== 1. equilibration with 4 snapshots"
"$PY" $S equil --prmtop system.prmtop --inpcrd system.inpcrd --ml none --quick --nsnap 4 --outdir "$D/eq"
rm "$D/eq/snap_03.npz"
echo "== 2. snapshot 03 deleted; resume"
"$PY" $S equil --prmtop system.prmtop --inpcrd system.inpcrd --ml none --quick --nsnap 4 --outdir "$D/eq" --resume | tee "$D/resume.log"

PULL=(pull --prmtop system.prmtop --ml none --snapshot "$D/eq/snap_00.npz" --out "$D/w.csv" --seed 7 --ps 200 --chk-ps 1)
echo "== 3. pull, killed after 20 s"
timeout -s KILL 20 "$PY" $S "${PULL[@]}"
ls -l "$D"
echo "== 4. same pull again: must resume"
"$PY" $S "${PULL[@]}" | tee "$D/pull2.log"

echo "== summary"
grep -q "resuming --ml none production after .*snap_02.npz (3 snapshots kept)" "$D/resume.log" && grep -q "^snapshot 03" "$D/resume.log" \
  && echo "PASS equil resumed from snap_02 and wrote snap_03" || echo "FAIL equil resume"
grep -q "resumed from .*chk.npz at chunk" "$D/pull2.log" && echo "PASS pull resumed from its checkpoint" || echo "FAIL pull did not resume (killed too late or too early?)"
[ "$(wc -l < "$D/w.csv")" -eq 228 ] && echo "PASS work file has 228 lines" || echo "FAIL work file has $(wc -l < "$D/w.csv" 2>/dev/null) lines"
[ ! -e "$D/w.csv.chk.npz" ] && echo "PASS checkpoint removed after the pull finished" || echo "FAIL checkpoint still there"
