#!/bin/bash
# 400-step test pull that prints one row per step, to find out what sander's work column means.   bash run_work_test.sh 1
# Takes a minute. The target only moves 7.0 -> 6.6 A, so it is gentle. Needs the same files as run_pull.sh.
set -e
SANDER=${SANDER:-sander}
if [ -f "$1" ]; then START=$1; else START=prod_$(printf %02d $1).rst7; fi
[ -f "$START" ] || { echo "missing start file $START"; exit 1; }
P=system.prmtop; PDB=system_solvated.pdb
NIT=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="CCN" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
AMM=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="NH3" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
mkdir -p work_test
cat > work_test/dist.RST <<EOF
&rst
  iat=$NIT,$AMM,
  r1=0.0, r2=7.0, r3=7.0, r4=50.0,
  r1a=0.0, r2a=6.6, r3a=6.6, r4a=50.0,
  rk2=5000.0, rk3=5000.0,
  nstep1=0, nstep2=400,
/
EOF
sed -e 's/nstlim=1000000/nstlim=400/' -e 's/istep1=1000/istep1=1/' -e 's/ntwr=1000000/ntwr=400/' -e 's/ntpr=10000/ntpr=100/' pull.in > work_test/pull.in
cd work_test
$SANDER -O -i pull.in -o pull.out -p ../$P -c ../$START -r pull.rst7 -ref ../$START
python3 ../check_work.py work.dat 5000
