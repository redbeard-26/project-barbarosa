# Twist carried by frame changes

Interpretation: [note](../../research/notes/2027-01-01-option-d-link-twist.md). Lean: [proposal](../../formal/proposals/2027-01-01/link_twist/README.md). Needs Python 3, NumPy and SciPy, and SymPy for the last script. Run with Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1, SymPy 1.14.0.

| ID | Script | What it does |
|---|---|---|
| B-TEST-004-40 | `run_gridless.py NODES KIND SEED` | One mass in a random network of groups of four, `even` or `clumped`. Solves twist = k x energy for link lengths and clock rates. Controls: no mass, twist without link length, equal spreading over links. [Results](results/gridless.txt): 6000 nodes, clumped seeds 1 to 3, then even seeds 1 to 3 |
| B-TEST-004-40 | `run_solutions.py 420 SEED` | Small network: is the answer unique, and does least squared twist give the same one? [Results](results/solutions.txt), seeds 0 to 2, under a minute each |
| B-TEST-004-40 | `run_two.py SEED` | Two equal masses at right angles, three networks per run. [Results](results/two_masses.txt), seeds 0, 3, 6, 9 |
| B-TEST-004-41 | `check_rule_on_circles.py` | Puts option C's step into the same rule. [Results](results/rule_on_circles.txt) |

`gridless_twist.py` holds the shared network code. The groups and starting link lengths come from random points in flat 3D space, so three dimensions are assumed. Weak field and masses at rest only.
