#!/bin/bash
# The paper's whole force-field protocol in sander (SI p. S16), for one build folder:
#   minimise -> heat 200-250 K (NVT, 20 ps) -> heat to 300 K (NPT, 25 ps) -> 1 ns production (20 snapshots)
#   -> 20 pulls of 1 ns (jar=1) -> work CSVs -> Jarzynski profile with jarzynski.py.
#
#   cd toy_model && NPAR=6 bash run_amber_protocol.sh build_R10_100_aa
#
# NPAR  pulls run at the same time (one core each; default 4). Speed measured 2026-12-16 on the user's Mac
#       (serial sander, 3,847 atoms): 19 ns/day at 2 fs, so ~1.3 h production and ~2.5-3 h per 1 ns pull at 1 fs.
# QUICK=1  plumbing test (minutes): short stages and 3 pulls of 20 ps; the numbers mean nothing.
# SKIP_EQUIL=1  reuse prod_01..20.rst7 already in the folder.
# PULL_WT=500  restraint weight on the cup + nitrile during the pulls (default 100 in pull.in).
# Needs AmberTools (sander) and python3 with numpy+scipy+matplotlib on PATH (the mlps4smd-amber env has them).
set -e
D=${1:?usage: NPAR=4 bash run_amber_protocol.sh build_TAG}
NPAR=${NPAR:-4}; NPULL=${NPULL:-20}
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$D"
cp "$HERE"/{min.in,heat1.in,heat2.in,prod.in,pull.in,run_equil.sh,run_pull.sh} .
if [ -n "$PULL_WT" ]; then   # cup + nitrile restraint during the pulls (default 100; SI only says "constrained")
  sed -i.bak "s/restraint_wt=100.0, restraintmask=':CH4,CCN'/restraint_wt=$PULL_WT, restraintmask=':CH4,CCN'/" pull.in
  grep -q "restraint_wt=$PULL_WT," pull.in || { echo "could not set PULL_WT in pull.in"; exit 1; }
fi
if [ "$QUICK" = "1" ]; then   # plumbing test only: ~50x shorter everything, 3 pulls
  NPULL=3
  sed -i.bak 's/maxcyc=5000, ncyc=5000/maxcyc=200, ncyc=200/' min.in
  sed -i.bak -e 's/nstlim=10000/nstlim=200/' -e 's/istep2=10000/istep2=200/' heat1.in
  sed -i.bak -e 's/nstlim=12500/nstlim=250/' -e 's/istep2=12500/istep2=250/' heat2.in
  sed -i.bak 's/nstlim=25000/nstlim=250/' prod.in
  sed -i.bak -e 's/nstlim=1000000/nstlim=20000/' -e 's/istep1=1000 /istep1=20 /' pull.in
fi
if [ "$SKIP_EQUIL" != "1" ]; then
  echo "$(date) equilibration start"; bash run_equil.sh > equil.log 2>&1; echo "$(date) equilibration done"
fi
seq 1 $NPULL | xargs -P $NPAR -I{} sh -c 'bash run_pull.sh {} > pull_{}.log 2>&1 && echo "$(date) pull {} done" || echo "pull {} FAILED (see pull_{}.log)"'
python3 "$HERE"/dump2csv.py pull_*/work.dat
python3 "$HERE"/jarzynski.py pull_*/work.dat.csv --out profile_amber --label "$(basename "$D") sander" | tee analyse_amber.out
