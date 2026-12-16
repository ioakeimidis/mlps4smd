#!/bin/bash
# One steered-MD pull from snapshot prod_NN.rst7:   bash run_pull.sh 3
# Needs system.prmtop, system_solvated.pdb (from build_system.sh) and prod_NN.rst7 in this folder.
set -e
SANDER=${SANDER:-sander}
ID=$(printf %02d $1)
P=system.prmtop; PDB=system_solvated.pdb; START=prod_$ID.rst7
[ -f $START ] || { echo "missing $START"; exit 1; }
NSTEPS=$(grep -o 'nstlim=[0-9]*' pull.in | cut -d= -f2)
# atom numbers of the nitrile N and the ammonia N, read from the solvated PDB
NIT=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="CCN" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
AMM=$(awk '/^ATOM|^HETATM/ && substr($0,18,3)=="NH3" && substr($0,13,4)~/N1/ {print substr($0,7,5)+0; exit}' $PDB)
[ -n "$NIT" ] && [ -n "$AMM" ] || { echo "could not find N1 of CCN / NH3 in $PDB"; exit 1; }
echo "nitrile N = atom $NIT, ammonia N = atom $AMM, steps = $NSTEPS"
mkdir -p pull_$ID
cat > pull_$ID/dist.RST <<EOF
&rst
  iat=$NIT,$AMM,
  r1=0.0, r2=7.0, r3=7.0, r4=50.0,
  r1a=0.0, r2a=2.5, r3a=2.5, r4a=50.0,
  rk2=5000.0, rk3=5000.0,
  nstep1=0, nstep2=$NSTEPS,
/
EOF
# fixed seed per pull (ig=-1 takes the clock, and array tasks can start in the same second)
sed "s/ig=-1/ig=$((7000 + 10#$ID))/" pull.in > pull_$ID/pull.in
cd pull_$ID
$SANDER -O -i pull.in -o pull.out -p ../$P -c ../$START -r pull.rst7 -ref ../$START
echo "pull $ID done: pull_$ID/work.dat"
