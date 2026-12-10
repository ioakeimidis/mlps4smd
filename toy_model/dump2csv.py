"""Convert sander's DUMPAVE work files (columns: target distance, actual distance, force, work) for jarzynski.py.

    python dump2csv.py pull_*/work.dat      # writes pull_XX/work.dat.csv next to each input
    python jarzynski.py pull_*/work.dat.csv --out profile --label R10_100
"""
import sys, numpy as np

def parse(path):
    rows = []
    for line in open(path):
        t = line.split()
        if len(t) < 4: continue
        try: rows.append([float(x) for x in t[:4]])
        except ValueError: continue
    return np.array(rows)

for f in sys.argv[1:]:
    a = parse(f)
    if len(a) < 10:
        print(f"{f}: only {len(a)} data rows, skipped"); continue
    out = np.column_stack([a[:, 0], a[:, 3], a[:, 1], np.full(len(a), -1)])
    np.savetxt(f + ".csv", out, delimiter=",", header="r0_A,work_kcal,r_A,n_water_3p4A", comments="", fmt=["%.4f", "%.4f", "%.4f", "%d"])
    mono = bool(np.all(np.diff(a[:, 0]) <= 1e-9))
    print(f"{f}: {len(a)} rows, target {a[0,0]:.2f} -> {a[-1,0]:.2f} A, first work {a[0,3]:.2f}, final work {a[-1,3]:.2f} kcal/mol, target decreasing: {mono}")
    if abs(a[0, 3]) > 0.5: print("   WARNING: work at the start is not ~0; check whether the work column is cumulative.")
