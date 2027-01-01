# Network twist tests

Toy-model tests of mass as twist. Python 3 with NumPy and SciPy. Run from this folder. Seeds are fixed in the scripts; saved output is in `results/`.

| Test | Command | Question |
|---|---|---|
| B-TEST-004-16 | `python3 grid_twist.py 64` | Does total leftover twist around a mass give GR's weak-field curvature pattern? |
| B-TEST-004-17 | `python3 grid_matrix_links.py 96` | Do 2x2 matrix links with rotation and tilt give GR's clock slowing and light bending? |
| B-TEST-006-27 | `python3 nested_groups.py` | Do mass and charge stay consistent for groups of groups? |
| B-TEST-003-17 | `python3 spread_links_only.py`; `python3 spread_with_halves.py 3 32 3000`, `4 16 3000`, `5 8 1600` | Do three of several internal dimensions stand out? |
| B-TEST-003-18 | `python3 settling_twist.py`, `circulating_twist.py`, `resting_twist.py` | Can twist last without a mass holding it? |

Each run takes under two minutes. The two grid tests assume a near-flat 3D grid. The others use no grid. Each stability result comes from one random nudge per case.

Notes: [network-first model and Lean proposals](../../research/notes/2026-12-31-network-first-twist.md), [twist and weak-field GR](../../research/notes/2026-12-31-twist-gravity-grid.md), [nested groups](../../research/notes/2026-12-31-nested-groups.md). Lean: [proposals](../../formal/proposals/2027-01-01/network_twist/README.md).
