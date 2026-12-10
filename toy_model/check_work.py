"""Find out what sander's "work" column means, from a very short pull written with DUMPFREQ istep1=1 (one row per step).

    python check_work.py work_test/work.dat [rk2]        (rk2 = the value in dist.RST, default 5000)

Columns of work.dat: target distance, actual distance, force, work. We test two things:
  1. does the work increment equal  force * (change of target distance)?          (c1 should be +1 or -1)
  2. does it equal  -2*rk2*(actual-target)*(change of target), i.e. restraint energy rk2*(r-target)^2 ?  (c2 = 1)
     c2 = 0.5 would mean the energy is 0.5*rk2*(r-target)^2, so rk2 equals the usual spring constant.
It also tests whether column 4 is cumulative (increments of col 4 fit) or per-step (col 4 itself fits).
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

def fit(x, y):
    c = float(x @ y) / float(x @ x)
    res = y - c * x
    r2 = 1 - float(res @ res) / float((y - y.mean()) @ (y - y.mean()))
    return c, r2

def main():
    path = sys.argv[1]; rk2 = float(sys.argv[2]) if len(sys.argv) > 2 else 5000.0
    a = parse(path)
    if len(a) < 20: sys.exit(f"only {len(a)} rows; run the work test with istep1=1")
    t, r, F, W = a.T
    dt = np.diff(t); dW = np.diff(W)
    x1 = F[1:] * dt
    x2 = -2 * rk2 * (r[1:] - t[1:]) * dt
    print(f"{len(a)} rows; target {t[0]:.4f} -> {t[-1]:.4f} A; work first {W[0]:.4f}, last {W[-1]:.4f}")
    for name, y in (("increments of column 4 (cumulative work)", dW), ("column 4 itself (per-step work)", W[1:])):
        c1, r21 = fit(x1, y); c2, r22 = fit(x2, y)
        print(f"{name}:  force*d(target): c1={c1:+.3f} R2={r21:.3f}  |  -2*rk2*(r-t)*d(target): c2={c2:+.3f} R2={r22:.3f}")
    print("Read it: the line with R2 close to 1 is the right interpretation of column 4; its c is the scale (see the docstring).")
    print("If no R2 is near 1, the column is not what we assume (or the file has too few printed digits): stop and read the manual.")

if __name__ == "__main__":
    main()
