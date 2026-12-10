#!/bin/bash
# Build an Amber topology for one cup system made by place_molecules.py.
#   bash build_system.sh system_R10_100.pdb R10_100
# Needs AmberTools: antechamber, parmchk2, tleap (and sqm, which antechamber calls).
# UNTESTED against a real AmberTools install: check each step's output before moving on.
set -e
PDB=$1; TAG=$2
[ -f "$PDB" ] || { echo "usage: bash build_system.sh system_XXX.pdb TAG"; exit 1; }
mkdir -p build_$TAG && cd build_$TAG && cp ../$PDB system.pdb

# 1. split out the two real molecules (the PDB residue names are CCN and NH3)
for R in CCN NH3; do
  grep "^ATOM" system.pdb | awk -v r=$R 'substr($0,18,3)==r' > $R.pdb
  echo END >> $R.pdb
  echo "$R: $(grep -c ^ATOM $R.pdb) atoms"
done

# 2. GAFF atom types + AM1-BCC charges (the paper used RESP; this is a deliberate change)
antechamber -i CCN.pdb -fi pdb -o ccn.mol2 -fo mol2 -c bcc -nc 0 -at gaff -rn CCN -s 2
parmchk2 -i ccn.mol2 -f mol2 -o ccn.frcmod -s gaff
antechamber -i NH3.pdb -fi pdb -o nh3.mol2 -fo mol2 -c bcc -nc 0 -at gaff -rn NH3 -s 2
parmchk2 -i nh3.mol2 -f mol2 -o nh3.frcmod -s gaff

# 3. one-site (united-atom) methane: new atom type CM, zero charge.
#    Lennard-Jones values below are TraPPE-UA methane as I recall them
#    (sigma 3.73 A, eps/kB 148 K -> Rmin/2 = 2.0934 A, eps = 0.2941 kcal/mol).
#    VERIFY against the TraPPE paper before trusting them.
cat > ch4.mol2 <<'MOL'
@<TRIPOS>MOLECULE
CH4
 1 0 1 0 0
SMALL
USER_CHARGES

@<TRIPOS>ATOM
      1 C1          0.0000    0.0000    0.0000 CM        1 CH4       0.000000
@<TRIPOS>BOND
@<TRIPOS>SUBSTRUCTURE
     1 CH4         1 TEMP              0 ****  ****    0 ROOT
MOL
cat > ch4.frcmod <<'FRC'
united-atom methane (TraPPE-UA values, verify)
MASS
CM 16.043

BOND

ANGLE

DIHE

IMPROPER

NONBON
  CM          2.0934    0.2941
FRC

# 4. assemble, add TIP3P water with a 10 A margin (as in the paper), write topology
cat > leap.in <<'LEAP'
source leaprc.gaff
source leaprc.water.tip3p
addAtomTypes { { "CM" "C" "sp3" } }
loadamberparams ccn.frcmod
loadamberparams nh3.frcmod
loadamberparams ch4.frcmod
CCN = loadmol2 ccn.mol2
NH3 = loadmol2 nh3.mol2
CH4 = loadmol2 ch4.mol2
sys = loadpdb system.pdb
check sys
solvateBox sys TIP3PBOX 10.0
charge sys
saveamberparm sys system.prmtop system.inpcrd
savepdb sys system_solvated.pdb
quit
LEAP
tleap -f leap.in > leap.log
tail -n 15 leap.log
echo "Done. Look at leap.log for 'Warning' or 'Error' lines, then open system_solvated.pdb."
