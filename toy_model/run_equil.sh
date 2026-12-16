#!/bin/bash
# Minimise, heat, and run 1 ns of production as 20 segments of 50 ps. Each segment's restart file is one SMD starting point.
#   bash run_equil.sh                       (serial sander)
#   SANDER="mpirun -np 8 sander.MPI" bash run_equil.sh
#   STOP_AFTER=heat2 bash run_equil.sh      (only minimise + heat, about 45 ps; enough for run_work_test.sh)
# Needs system.prmtop and system.inpcrd (from build_system.sh) in this folder.
# All restraints point to the BUILT coordinates (system.inpcrd), as in smd_openmm.py, so the cup cannot drift
# stage by stage. Whether the authors did the same is unknown (question for them).
set -e
SANDER=${SANDER:-sander}
P=system.prmtop; C=system.inpcrd
[ -f $P ] && [ -f $C ] || { echo "need $P and $C here"; exit 1; }
$SANDER -O -i min.in   -o min.out   -p $P -c $C         -r min.rst7   -ref $C
$SANDER -O -i heat1.in -o heat1.out -p $P -c min.rst7   -r heat1.rst7 -ref $C
$SANDER -O -i heat2.in -o heat2.out -p $P -c heat1.rst7 -r heat2.rst7 -ref $C
if [ "$STOP_AFTER" = "heat2" ]; then echo "stopped after heating: heat2.rst7 is ready"; exit 0; fi
prev=heat2.rst7
for i in $(seq -w 1 20); do
  $SANDER -O -i prod.in -o prod_$i.out -p $P -c $prev -r prod_$i.rst7 -ref $C
  prev=prod_$i.rst7
  echo "segment $i done"
done
echo "equilibration done: prod_01.rst7 ... prod_20.rst7"
