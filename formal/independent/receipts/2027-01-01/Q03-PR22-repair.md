# PR #22: pinned Lean verification receipt

Checked 2027-01-01 on official Lean 4.15.0 Linux (11651562caae), pure core, no Mathlib. Original head b5f8092307c11af46044d58d48e428b8240b3060.

11 printed audits pass; no sorryAx; bridge 1000 trials plus 16 precision sweeps passes. Repaired arithmetic by explicit coefficient equalities and unfolded the concrete decidable witness. Added odd_midpoint_tie: L=3, x=1 or 2 tie; midpoint uniqueness needs even L+alpha and admissible midpoint. Positive triangle-inequality defect excludes any metric, not just Euclidean/flat spacetime; it is not evidence of Riemannian curvature. The single inequality is necessary only and cannot establish flatness. B-003, Q03/Q04; related canonical Herm2.det and Herm2.basis_free_null_incidence, proposed action is not canonical.

Run `lean formal/proposals/2027-01-01/Q03_GravityDefectGap.lean` and `python3 experiments/q03_lean_bridge_test.py`. Canonical model unchanged. Only standard Lean axioms propext, Quot.sound, Classical.choice or none; no admitted proofs. Independent review of these repaired statements is invited.
