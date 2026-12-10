
import numpy as np
from scipy.spatial.distance import pdist, squareform

def _norm(p, r):
    return p * r / np.linalg.norm(p, axis=-1, keepdims=True)

def points_bourke(n, r, rounds=10000, seed=0):
    """Bourke's method: random points, repeatedly push the closest pair 1% apart."""
    rng = np.random.default_rng(seed)
    p = _norm(rng.integers(-500, 500, (n, 3)).astype(float) + 1e-9, r)
    for _ in range(rounds):
        D = squareform(pdist(p)); np.fill_diagonal(D, np.inf)
        i, j = np.unravel_index(np.argmin(D), D.shape)
        p1, p2 = p[i].copy(), p[j].copy()
        p[j] = p1 + 1.01 * (p2 - p1)
        p[i] = p1 - 0.01 * (p2 - p1)
        p[[i, j]] = _norm(p[[i, j]], r)
    return p

def points_repulsion(n, r, steps=3000, seed=0):
    """Equal charges repelling each other on the sphere surface."""
    rng = np.random.default_rng(seed)
    p = _norm(rng.normal(size=(n, 3)), r)
    for _ in range(steps):
        d = p[:, None] - p[None]
        dist = np.linalg.norm(d, axis=-1) + np.eye(n)
        f = (d / dist[..., None] ** 3).sum(1)
        f -= (f * p).sum(1, keepdims=True) * p / r**2      # keep only the sideways part
        p = _norm(p + 0.001 * r * f / np.abs(f).max(), r)
    return p

TUNED_N = {5: 34, 7: 70, 10: 144}   # full-sphere point counts that give ~3.0 A neighbour spacing

def build_cap(r=10.0, method="repulsion", spacing=3.0, offset=0.0,
              cap_radius=7.0, seed=0, n_points=None, **kw):
    """Return methane positions, central-atom position, probe position (all in angstrom).
    offset > 0 moves the central atom toward the sphere centre (protrudes into the cup, more exposed); < 0 moves it away (more buried). The probe sits 7 A from the central atom, inside the cup."""
    if n_points is not None:
        n = n_points
    elif r in TUNED_N and abs(spacing - 3.0) < 1e-9:
        n = TUNED_N[r]
    else:                                   # rough estimate; check spacing_report
        n = int(round(4 * np.pi * r**2 / (0.974 * spacing**2)))
    gen = points_repulsion if method == "repulsion" else points_bourke
    pts = gen(n, r, seed=seed, **kw)
    top = pts[np.argmax(pts[:, 2])]                         # the point that holds the central N
    axis = -top / np.linalg.norm(top)                       # N -> sphere centre (cup opens this way)
    keep = pts[np.linalg.norm(pts - top, axis=1) < cap_radius]
    keep = keep[np.linalg.norm(keep - top, axis=1) > 1e-6]  # the N point itself is not a methane
    central = top + offset * axis                            # offset > 0: N moves toward the centre (more exposed)
    probe = central + 7.0 * axis
    return keep, central, probe, axis

def spacing_report(pts):
    D = squareform(pdist(pts)); np.fill_diagonal(D, np.inf); d = D.min(1)
    return f"{len(pts)} methanes, nearest-neighbour mean {d.mean():.2f} min {d.min():.2f} max {d.max():.2f} A"
