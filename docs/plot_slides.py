"""Two summary charts for the group-meeting slides (numbers from docs/results.md).
Run: python docs/plot_slides.py  -> docs/figures/fig4_contrast_cup.png, fig5_hbond_ff_mace_ani.png
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures")
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"   # same validated set as plot_profiles.py
INK, INK2, GRID = "#1f1f1f", "#6b6b6b", "#e6e6e6"
plt.rcParams.update({"font.size": 14, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 200})

# --- fig4: barrier heights, paper vs our two cup models (kcal/mol, +/- bootstrap SD)
groups = ["Paper\n(SI Table S6)", "Ours: standard cup\n(Amber CT methanes, 60 pulls)",
          "Ours: larger methanes, rigid cup\n(TraPPE, 20 pulls)"]
buried, bur_sd = [0.56, 0.39, 1.14], [0, 0.03, 0.07]
exposed, exp_sd = [0.27, 0.31, 0.48], [0, 0.02, 0.06]
contrast = ["0.29", "0.08 ± 0.04", "0.66 ± 0.09"]
x, w = np.arange(3), 0.36
fig, ax = plt.subplots(figsize=(11, 4.8))
ax.grid(axis="y", color=GRID, zorder=0)
for xs, ys, sd, col, lab in [(x - w / 2 - 0.01, buried, bur_sd, BLUE, "buried nitrile (R10_100)"),
                             (x + w / 2 + 0.01, exposed, exp_sd, AQUA, "exposed nitrile (R10_080)")]:
    ax.bar(xs, ys, w, color=col, label=lab, zorder=2)
    ax.errorbar(xs, ys, yerr=[s if s else np.nan for s in sd], fmt="none", ecolor=INK, capsize=4, lw=1.2, zorder=3)
    for xi, yi, si in zip(xs, ys, sd):
        ax.text(xi, yi + si + 0.03, f"{yi:.2f}", ha="center", va="bottom", color=INK, fontsize=13)
for xi, c in zip(x, contrast):
    ax.text(xi, 1.36, f"difference {c}", ha="center", color=INK, fontsize=13, weight="bold")
ax.set_xticks(x, groups)
ax.tick_params(axis="x", length=0, labelcolor=INK)
ax.set_ylabel("barrier height (kcal/mol)")
ax.set_ylim(0, 1.5)
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0, 0.9))
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig4_contrast_cup.png"))
plt.close(fig)

# --- fig5: gas-phase NH3...NCCH3 interaction energy, rigid monomers (hbscan jobs 263382, 266904)
d_ff = [2.6, 2.8, 3.0, 3.1, 3.2, 3.3, 3.4, 3.6, 4.0, 4.5, 5.0, 6.0, 8.0, 10.0]
ff = [8.16, -0.88, -2.71, -2.86, -2.81, -2.67, -2.49, -2.11, -1.47, -0.96, -0.64, -0.32, -0.08, 0.0]
ani = [10.63, 2.87, -1.15, -2.08, -2.41, -2.43, -2.36, -2.17, -1.57, -0.33, -0.02, 0.0, 0.0, 0.0]
d_mace = [2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 4.0, 4.5, 5.0, 6.0, 8.0, 10.0]
mace = [6.40, 1.55, -2.27, -3.35, -3.01, -2.68, -1.62, -1.04, -0.40, 0.0, 0.0, 0.0]
fig, ax = plt.subplots(figsize=(7, 5.2))
ax.grid(axis="y", color=GRID, zorder=0)
ax.axhline(0, color=INK2, lw=0.8)
for d, e, col, ls, lab in [(d_ff, ff, BLUE, "-", "force field (RESP)"),
                           (d_mace, mace, ORANGE, "--", "MACE-OFF23 small"),
                           (d_ff, ani, AQUA, "-.", "ANI-2x")]:
    well = f"{min(e):.2f}".replace("-", "\u2212")
    ax.plot(d, e, ls, color=col, lw=2.2, marker="o", ms=5, label=f"{lab}: well {well}", zorder=3)
ax.set_xlim(2.7, 8.2)
ax.set_ylim(-4.0, 2.0)
ax.set_xlabel("N···N distance (Å)")
ax.set_ylabel("interaction energy (kcal/mol)")
ax.legend(frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig5_hbond_ff_mace_ani.png"))
plt.close(fig)
print("wrote fig4_contrast_cup.png, fig5_hbond_ff_mace_ani.png")
