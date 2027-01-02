# PR #26: pinned Lean verification receipt

Checked 2027-01-01 on official Lean 4.15.0 Linux (11651562caae), pure core, no Mathlib. Original head 8a26a2dcd3ec61dfec5505d92bb55eb6dc2e2fc7.

12 printed audits pass; no sorryAx; bridge 500 trials passes. Explicitly reassociated coefficient multiplications and reduced 2*2=4 for null-delay check. The final conjunct of option_c_radial_echo_scaled is definitional, not an independent proper-distance derivation; physical normalization and v^2=2GM/r are assumed. Unit integer c,s only give four phase points, not full continuous rotations. PPN ratio requires nonzero p and q; Cassini finite tolerance (conditional on 1/u^2) does not force exactly u=1. Clock-offset parameter-count algebra assumes complete graph. B-003, Q01/Q02/Q04, Oct.clock_origin_superselection, Herm2.det_pureLink.

Run `lean formal/proposals/2027-01-01/Q01_SpacetimeCurvatureGap.lean` and `python3 experiments/q01_lean_bridge_test.py`. Canonical model unchanged. Only standard Lean axioms propext, Quot.sound, Classical.choice or none; no admitted proofs. Independent review of these repaired statements is invited.
