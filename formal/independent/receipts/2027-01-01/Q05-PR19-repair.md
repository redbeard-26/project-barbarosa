# Q05 PR #19: independent proof repair

Original head: f957216c9ad37d4a5b37e4aca3a4946327db6e8e. Original Lean blob: ed0fd2ec5e7ecb305f1a9cc71532103e27452d82. Repaired Lean blob: 2ce454aba27e69770ba580cc58858b1f2cf2e82d. Canonical baseline: 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa (unchanged).

Normalize commuted products in guarded FLRW cross-difference before omega. Statements unchanged. Distance-duality and FLRW vs tired-light are conditional on source assumptions; evolution remains open. Canonical clock anchor Herm2.clockShift; missing cosmological dynamics B-006/Q05.

## Reproduction
Official Lean 4.15.0 Linux release (11651562caae), standalone no Mathlib: `lean formal/proposals/2027-01-01/Q05_CosmologicalRedshiftGap.lean` exited 0; 9 printed theorem audits have only standard axioms and no sorryAx. `python experiments/q05_lean_bridge_test.py` exited 0, source unchanged. Bridge is arithmetic illustration, not physical validation.

```
Q05_CosmologicalRedshiftGap.lean:38:5: warning: unused variable `h1lo`
note: this linter can be disabled with `set_option linter.unusedVariables false`
Q05_CosmologicalRedshiftGap.lean:39:5: warning: unused variable `h2lo`
note: this linter can be disabled with `set_option linter.unusedVariables false`
'ProjectBarbarosa.Q05Gap.flrw_scale_strictly_increasing_guarded' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q05Gap.unguarded_denom_sign_counterexample' does not depend on any axioms
'ProjectBarbarosa.Q05Gap.discrete_hubble_expanding_lengths' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q05Gap.discrete_hubble_growing_counts' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q05Gap.discrete_hubble_duality' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q05Gap.discrete_count_quantization_obstruction_witness' does not depend on any axioms
'ProjectBarbarosa.Q05Gap.etherington_luminosity_distance_cross' depends on axioms: [propext]
'ProjectBarbarosa.Q05Gap.flrw_vs_tired_light_separation' depends on axioms: [propext]
'ProjectBarbarosa.Q05Gap.flrw_vs_tired_light_z1_witness' does not depend on any axioms
```
