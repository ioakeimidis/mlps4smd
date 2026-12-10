# mlps4smd

Hackathon project: do pretrained machine-learning interatomic potentials (ANI-2x, MACE-OFF, optionally AIMNet2) change the steered-MD picture of water-shielded hydrogen bonds from Schmidtke et al., *J. Am. Chem. Soc.* 2011, 133, 18903 (the precursor of Dynamic Undocking)?

Scope: hydrogen bonds only, in the paper's toy model (acetonitrile acceptor at the bottom of a cup of one-site methanes, ammonia probe pulled in through water, Jarzynski free-energy profile). Plan: classical force-field baseline first (AmberTools sander), then ML/MM in OpenMM through openmm-ml.

**Status:** setup scripts exist and the cap geometry is checked against the paper's three printed caps. Nothing has been run through real sander or OpenMM yet, so there are no results. See `docs/progress-summary.md`.

| Path | What |
|---|---|
| `CLAUDE.md` | Full handoff for people and agents. Read first. (`AGENTS.md`, `GEMINI.md` point to it.) |
| `toy_model/` | Cap builder, molecule placement, Amber inputs and run scripts, Jarzynski analysis, OpenMM SMD script. Keep flat. |
| `toy_model/examples/` | Example cap coordinates and figures |
| `docs/progress-summary.md` | What was done and what is open |
| `docs/claude-science-record/` | Raw records exported from Claude Science (code cells, file provenance, reviewer findings) |
| `references/` | Paper and SI PDFs (git-ignored: copyrighted) |

Scripts were written with Claude's help; the pitch discloses this.
