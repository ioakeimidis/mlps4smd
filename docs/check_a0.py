"""Recompute A0 (SASA of the nitrile N, 1.4 A probe) for the paper's R10 cup, SI Table S5.

Uses the paper's own R10_100 coordinates (SI Box S3) and moves acetonitrile along the cup axis
(nitrile N -> ammonia N direction) by the Table S5 offsets: +x A = "x A inside" (towards the sphere
centre, more exposed), -x A = "outside" (buried). Methanes are modelled three ways:
bare carbon (r 1.7), one-site spheres (r 1.9-2.1), and all-atom CH4 (random H orientations, 20 repeats).

Result (2026-12-16): only bare carbon reproduces Table S5 (0.05-0.96 A^2 low at all 7 offsets:
~10%, 25% for the nearly buried R10_110), so the authors computed A0 without methane hydrogens. This checks the geometry and the offset convention;
it does NOT tell which methane model they used in MD. Needs numpy only; runs in a few seconds.
Usage: python3 docs/check_a0.py
"""
import numpy as np

rng = np.random.default_rng(0)
CUP = np.array([  # SI Box S3, system_R10_100, 18 methane carbons
    [-7.070, 3.616, -6.077], [-3.945, -4.645, -7.929], [-2.082, 2.844, -9.358], [-2.844, -2.194, -9.333],
    [-5.049, 5.808, -6.386], [-7.821, -1.455, -6.060], [2.492, -0.823, -9.649], [-5.584, -1.891, -8.077],
    [-4.807, 3.344, -8.106], [-8.606, 1.235, -4.940], [-6.581, 0.945, -7.470], [0.327, 4.734, -8.802],
    [-2.468, 5.507, -7.974], [-0.999, -5.274, -8.437], [-0.950, 0.089, -9.954], [-6.510, -4.174, -6.340],
    [1.363, 2.032, -9.696], [0.112, -2.734, -9.618]])
N = np.array([-4.061, 0.577, -9.120])
C_ATOMS = np.array([[-5.118, 0.722, -11.491], [-4.522, 0.641, -10.154]])
H_ATOMS = np.array([[-6.003, 1.342, -11.462], [-5.390, -0.268, -11.833], [-4.407, 1.152, -12.185]])
NH3_N = np.array([-1.302, 0.184, -2.693])
AXIS = (NH3_N - N) / np.linalg.norm(NH3_N - N)

# Table S5: offset (A, + = inside) -> A0 (A^2)
TABLE_S5 = {0.0: ("R10_100", 3.83), 0.25: ("R10_0975", 5.47), 0.5: ("R10_0950", 7.55), 1.0: ("R10_090", 13.67),
            2.0: ("R10_080", 28.98), -0.5: ("R10_1050", 1.31), -1.0: ("R10_110", 0.44)}


def sphere_points(n=4000):
    i = np.arange(n) + 0.5
    phi, th = np.arccos(1 - 2 * i / n), np.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]


PTS = sphere_points()


def sasa(centre, r, others, probe=1.4):
    R = r + probe
    pts = centre + R * PTS
    free = np.ones(len(PTS), bool)
    for c, rc in others:
        free &= np.linalg.norm(pts - c, axis=1) >= rc + probe
    return 4 * np.pi * R ** 2 * free.mean()


def methane_h(c):
    t = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 3 ** 0.5
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    return c + 1.09 * t @ q.T


def a0(offset, model, r_me=2.0, rC=1.7, rH=1.2, rN=1.55, nrep=20):
    sh = offset * AXIS
    mol = [(c + sh, rC) for c in C_ATOMS] + [(h + sh, rH) for h in H_ATOMS]
    vals = []
    for _ in range(nrep if model == "aa" else 1):
        others = list(mol)
        for c in CUP:
            if model == "ua":
                others.append((c, r_me))
            else:
                others.append((c, rC))
                if model == "aa":
                    others += [(h, rH) for h in methane_h(c)]
        vals.append(sasa(N + sh, rN, others))
    return np.mean(vals), np.std(vals)


if __name__ == "__main__":
    offs = list(TABLE_S5)
    print(f"{'model':24s}" + "".join(f"{TABLE_S5[o][0]:>11s}" for o in offs))
    print(f"{'paper (Table S5)':24s}" + "".join(f"{TABLE_S5[o][1]:11.2f}" for o in offs))
    for name, kw in [("bare C (r 1.7)", dict(model="c")), ("one-site r 1.9", dict(model="ua", r_me=1.9)),
                     ("one-site r 2.0", dict(model="ua", r_me=2.0)), ("one-site r 2.1", dict(model="ua", r_me=2.1)),
                     ("all-atom CH4 (H 1.2)", dict(model="aa")), ("all-atom CH4 (H 1.1)", dict(model="aa", rH=1.1))]:
        print(f"{name:24s}" + "".join(f"{a0(o, **kw)[0]:11.2f}" for o in offs))
