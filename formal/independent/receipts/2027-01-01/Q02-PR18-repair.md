# PR #18: pinned Lean verification receipt

Checked 2027-01-01 on official Lean 4.15.0 Linux (11651562caae), pure core, no Mathlib. Original head f9958bae074b82392f564b32206c86df49d78975.

14 printed audits pass; no sorryAx; bridge 500 trials passes. Replaced Nat causal rank and entropy potential by Int. This corrects vacuity: local monotonicity on all unbounded integer clock readings would require rank(0,-n) to form arbitrarily long strictly descending Nat chains. No physical entropy is derived; gauge transport remains unformalized and requires a physical event identity map. B-TEST-003-14 and canonical Herm2.round_trip_nonneg / Herm2.clockShift.

Run `lean formal/proposals/2027-01-01/Q02_CausalArrowGap.lean` and `python3 experiments/q02_lean_bridge_test.py`. Canonical model unchanged. Only standard Lean axioms propext, Quot.sound, Classical.choice or none; no admitted proofs. Independent review of these repaired statements is invited.
