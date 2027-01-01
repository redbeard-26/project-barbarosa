# States in internal dimensions

Interpretation: [note](../../research/notes/2027-01-01-option-c-internal-dimensions.md). Lean: [proposals](../../formal/proposals/2027-01-01/internal_dimensions/README.md). Needs Python 3 and NumPy. The curved space or the circling speed is put in by hand, so these test what a network can hold and what echoes read, not why mass produces it.

| ID | Script | What it does |
|---|---|---|
| B-TEST-004-18 | `run_sphere.py SEED`, `run_mass.py SEED` | Compares node states only, own link delays, and extra internal dimensions. Results: [sphere](results/sphere_output.txt) (seed 0), [mass](results/mass_output.txt) (seeds 0 to 3) |
| B-TEST-004-19 | `circling.py` | Echoes along a row of linked nodes whose states circle in one internal plane. [Results](results/circling.txt). A few minutes |
| B-TEST-004-20 | `regions.py CASE SEED` | Curvature read from echoes: `circle` (one mass), `two` (two masses at right angles), `sheet` (equal pull). [Results](results/regions.txt) |

`curvature_options.py` holds the shared readout.
