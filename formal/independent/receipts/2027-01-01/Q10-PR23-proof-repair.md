# Independent proof repair: Q10, PR #23

Original branch head: `2e6ea57915a19a600c263945e6752193a68743e5`. Repaired Lean blob: `26afa740ce79bf180fbd59d93898e03e930b7a9d`.

Pinned Lean 4.15.0, commit 11651562caae, zero imports. Run with `lean formal/proposals/2027-01-01/Q10_BornRuleGap.lean`. All 13 theorem audits passed with only standard axioms (propext, Quot.sound) or no axioms; no sorryAx, no admitted proof, no custom axioms. All public theorem statements retained unchanged. Companion Python script `python experiments/q10_lean_bridge_test.py` passed deterministic 500-trial suite, including the negative controls, seed 2027010110. Original companion file unchanged.

Proof repairs simplify zero and projections, prove square nonnegativity, use a congruence calculation for basis decomposition, prove antipodal sign branches, and make exact power induction successor arguments explicit. The trace representation assumes Z-linearity; PSD and normalization of the reconstructed state are separate premises. Bell-sign failure is a conditional counterexample on a scaled POVM; it does not select physical outcome probabilities or prove collapse. Canonical anchors compass_invariance_pins_born_exponent_two, watch_zero_decoherence_and_eraser; B-002/Q10/Q11 (Born rule).

Canonical baseline 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa unchanged. This is a verified noncanonical proposal, not empirical confirmation.
