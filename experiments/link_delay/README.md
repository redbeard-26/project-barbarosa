# Link delays

Interpretation: [note](../../research/notes/2027-01-01-option-b-link-delays.md). Lean: [proposal](../../formal/proposals/2027-01-01/link_delay/README.md). Questions Q01, Q03, Q04. Run with Python 3.13, NumPy 2.5.3 and SciPy 1.18.1.

Points in flat space choose which nodes link and give the starting lengths. The rule then sets every change in length and clock rate. The rule is general relativity's equation written for links, so these test whether link delays can carry gravity, not why they would.

| ID | Script | What it does |
|---|---|---|
| B-TEST-004-30 | `weak.py even\|clumped N SEED` | One mass, weak field: clock slowing, curvature, and equal spreading for comparison. N = 1000 and 4000 (seeds 1 to 3), 12000 (even seed 1, clumped seeds 1 and 2). [Results](results/weak.txt) |
| B-TEST-004-31 | `pattern.py 3000 1 WARP` | The same with up to 25% of the tetrahedra rearranged, WARP = 0, 0.03, 0.06. [Results](results/pattern.txt) |
| B-TEST-004-32 | `second_order.py KIND N SEED` | Second-order clock slowing in the empty region around a mass. [Results](results/second_order.txt) |
| B-TEST-004-33 | `full_solve.py even 100 1 CUT 2e-5` | All lengths and rates solved together, and how many directions are minima. CUT 1e-9 does not settle, 1e-5 leaves out flat relabelling. [Results](results/full_solve.txt) |

`regge.py` holds the gap angles and their response to lengths. Each run takes under a minute. Comparison marks, from the earlier test of curvature options: size and curvature within 10% of GR. B-TEST-004-30 meets them at N = 4000 and above, averaged over the shell from 0.2 to 0.6. Some narrower shells do not. B-TEST-004-32 does not meet them.
