import numpy as np
from cap_builder import build_cap
from scipy.spatial.distance import pdist, squareform

paper = {5: 15, 7: 17, 10: 18}       # methane counts printed in the SI (Boxes S1-S3)
for r in (5, 7, 10):
    counts = []
    for seed in range(10):
        m, c, p, axis = build_cap(r=r, seed=seed)
        counts.append(len(m))
        assert abs(np.linalg.norm(p - c) - 7.0) < 1e-6, "probe is not 7 A from the central atom"
        # the cup must open towards the probe: methanes lie on the probe side of the central atom
        assert np.mean((m - c) @ axis) > 0, "methanes are on the wrong side of the central atom"
        D = squareform(pdist(m)); np.fill_diagonal(D, np.inf)
        assert 2.5 < D.min(1).mean() < 3.5, "methane spacing is not near 3 A"
    hit = sum(n == paper[r] for n in counts)
    print(f"r={r}: paper {paper[r]} methanes; builder over 10 seeds {counts}; exact match in {hit}/10 seeds")
print("all checks passed")
