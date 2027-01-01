# Curvature from node orientations

Interpretation: [note](../../research/notes/2027-01-01-option-e-node-orientation.md). Lean: [proposal](../../formal/proposals/2027-01-01/node_orientation/README.md). Needs Python 3 and NumPy. Run each script with no arguments. Each takes under a minute. Seeds are fixed in the scripts.

The orientation pattern around a mass is put in by hand in the first two tests, so they show what orientations can hold and not why mass would produce it. Positions are used to place nodes and choose their orientations. Curvature is read from delays.

| ID | Script | What it does |
|---|---|---|
| B-TEST-004-50 | `carry.py`, `crosscheck.py` | Reads the curvature of known spaces from orientations, compares falloffs of the tilt, and checks against a second readout. Results: [carry](results/carry.txt), [crosscheck](results/crosscheck.txt) |
| B-TEST-004-51 | `shift.py` | Shifts all states by the same amount and rereads the curvature. Then repeats with states in a larger flat space. [Results](results/shift.txt) |
| B-TEST-004-52 | `settle.py` | Lets orientations line up on even and clumped networks around a mass held tilted. [Results](results/settle.txt) |

`core.py` holds the delay rule and the short-link curvature readout. `curvature_options.py` is shared from [internal_dimensions](../internal_dimensions/README.md).
