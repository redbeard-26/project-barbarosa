# Independent proof repair: Q08, PR #25

Original branch head: `d8af8b3b3f81ca5d1ccb191b99b095551a569572`. Repaired Lean blob: `59669da7da8df4db9785a20fe37a4b6919b9e378`.

Pinned Lean 4.15.0, commit 11651562caae, zero imports. Run with `lean formal/proposals/2027-01-01/Q08_BellTsirelsonGap.lean`. All 12 theorem audits passed with only standard axioms (propext, Quot.sound) or no axioms; no sorryAx, no admitted proof, no custom axioms. All public theorem statements retained unchanged. Companion Python script `python experiments/q08_lean_bridge_test.py` passed deterministic 500-trial suite, including the negative controls, seed 2027010108. Original companion file unchanged.

Proof repairs normalize constant factors in distributive identities, prove square nonnegativity and cancellation by a positive factor, reduce concrete counterexamples via decide, and explicitly equate the local aliases. The result depends on an assumed 4-mode PSD Gram form; it does not derive physical correlations or measurement rules. The LHV bound applies to nonnegative finite weights, normalized only if their sum is positive. Canonical anchor: axiom3_positivity_tsirelson_bound, B-002/Q08.

Canonical baseline 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa unchanged. This is a verified noncanonical proposal, not empirical confirmation.
