#!/bin/bash
# Vacuum copy of a finished build: same molecules, parameters and charges, no water box.
#   bash make_vacuum_build.sh R10_100_aa      -> build_R10_100_aa_vac/system.prmtop, system.inpcrd
# Reuses the mol2/frcmod files of build_TAG (so charges and LJ are identical) and reruns tleap without
# solvateBox. Needs tleap (AmberTools). smd_openmm.py sees no box in the prmtop and runs without
# periodic boundaries, cut-off or barostat.
set -e
TAG=$1
[ -f "build_$TAG/leap.in" ] || { echo "usage: bash make_vacuum_build.sh TAG  (build_TAG/leap.in must exist)"; exit 1; }
OUT=build_${TAG}_vac
mkdir -p "$OUT"
cp build_$TAG/*.mol2 build_$TAG/*.frcmod build_$TAG/system.pdb "$OUT"/
grep -v -e '^solvateBox' -e '^source leaprc.water' build_$TAG/leap.in | sed 's/system_solvated.pdb/system_vacuum.pdb/' > "$OUT/leap.in"
cd "$OUT"
tleap -f leap.in > leap.log
grep -E "^(Warning|Error)|Total unperturbed charge|Total perturbed charge" leap.log || true
python3 - <<'PY'
n = sum(1 for l in open("system_vacuum.pdb") if l.startswith(("ATOM", "HETATM")))
box = "%FLAG BOX_DIMENSIONS" in open("system.prmtop").read()
print(f"{n} atoms; periodic box in prmtop: {box}")
assert not box, "prmtop still has a box"
PY
echo "Done: $OUT"
