#!/bin/bash
# Build an Amber topology for one cup system made by place_molecules.py.
#   bash build_system.sh system_R10_100.pdb R10_100
# Paper-like build (2026-12-16; see docs/paper_protocol_notes.md and docs/replication_plan.md):
#   METHANE=aa RESP_JSON=resp_charges.json bash build_system.sh system_R10_100.pdb R10_100_aa
#   METHANE=aa  all-atom methane (C + 4 H, GAFF c3/hc = Amber99 CT/HC Lennard-Jones). The PDB keeps one C1 per
#               methane, as in the SI boxes; tleap adds the hydrogens from the residue template, which is
#               probably what the authors did (hence their "huge steric collisions" at minimisation).
#               Also sets the nitrile carbon (GAFF c1) epsilon to 0.086, its value in Amber 9 (GAFF changed
#               it to 0.21 in 2007; Amber99 type C is 0.086 too).
#   RESP_JSON   charges from resp_charges.py written into the mol2 files (CCN, NH3 and, with METHANE=aa,
#               CH4), so the prmtop itself carries RESP: use smd_openmm.py --charges prmtop with it.
# Needs AmberTools: antechamber, parmchk2, tleap (and sqm, which antechamber calls).
# UNTESTED against a real AmberTools install: check each step's output before moving on.
set -e
PDB=$1; TAG=$2; METHANE=${METHANE:-ua}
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

# 2b. optional RESP charges into the mol2 files (column 9 of the ATOM records)
set_charges() {   # set_charges file.mol2 RESNAME
  python3 - "$1" "$2" "$RESP_JSON" <<'PY'
import json, sys
f, res, js = sys.argv[1], sys.argv[2], sys.argv[3]
q = json.load(open(js))[res]
out, inatom, seen = [], False, set()
for line in open(f):
    if line.startswith("@<TRIPOS>"):
        inatom = line.startswith("@<TRIPOS>ATOM")
    elif inatom and line.strip():
        t = line.split()
        if t[1] not in q:
            sys.exit(f"{f}: atom {t[1]} has no RESP charge in {js}")
        line = line[:line.rstrip().rfind(" ") + 1] + f"{q[t[1]]:.6f}\n"; seen.add(t[1])
    out.append(line)
assert seen == set(q), f"{f}: atoms {sorted(seen)} vs json {sorted(q)}"
assert abs(sum(q.values())) < 2e-3, f"{res} charges sum to {sum(q.values())}"
open(f, "w").writelines(out)
print(f"{f}: RESP charges set, total {sum(q.values()):+.4f}")
PY
}
if [ -n "$RESP_JSON" ]; then
  case "$RESP_JSON" in /*) ;; *) RESP_JSON="$PWD/../$RESP_JSON";; esac
  set_charges ccn.mol2 CCN; set_charges nh3.mol2 NH3
fi

if [ "$METHANE" = "aa" ]; then
# 3a. all-atom methane template (tleap adds the 4 H to each one-atom CH4 residue of the PDB)
cat > ch4h.pdb <<'PDBH'
ATOM      1  C1  CH4     1       0.000   0.000   0.000  1.00  0.00           C
ATOM      2  H1  CH4     1       0.629   0.629   0.629  1.00  0.00           H
ATOM      3  H2  CH4     1      -0.629  -0.629   0.629  1.00  0.00           H
ATOM      4  H3  CH4     1      -0.629   0.629  -0.629  1.00  0.00           H
ATOM      5  H4  CH4     1       0.629  -0.629  -0.629  1.00  0.00           H
END
PDBH
antechamber -i ch4h.pdb -fi pdb -o ch4.mol2 -fo mol2 -c bcc -nc 0 -at gaff -rn CH4 -s 0
[ -n "$RESP_JSON" ] && set_charges ch4.mol2 CH4
cat > ch4.frcmod <<'FRC'
nitrile carbon epsilon as in Amber 9 / Amber99 type C (GAFF 2007+ uses 0.21)
MASS
c1 12.01

BOND

ANGLE

DIHE

IMPROPER

NONBON
  c1          1.9080  0.0860
FRC
TYPES=""
else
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
TYPES='addAtomTypes { { "CM" "C" "sp3" } }'
fi

# 4. assemble, add TIP3P water with a 10 A margin (as in the paper), write topology
cat > leap.in <<LEAP
source leaprc.gaff
source leaprc.water.tip3p
$TYPES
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
