# Q07 PR #24: independent proof repair

Original head: 11632e497e96f269e78cfd0152f533ef7b1897be. Original Lean blob: f2556645f466ac3bb4f542dfc4ebeb3cfe31b0e0. Repaired Lean blob: dcb95df78e16c700550e6fedf02ccc55b5e1c731. Canonical baseline: 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa (unchanged).

Normalize coefficient regrouping by associativity/commutativity before omega. Statements unchanged. Uniform exterior scalar scaling is assumed, not proven for arbitrary localized feedback; previously reviewed network counterexample stands. No gravity/BTFR derivation. B-006/Q07 missing physical feedback coupling.

## Reproduction
Official Lean 4.15.0 Linux release (11651562caae), standalone no Mathlib: `lean formal/proposals/2027-01-01/Q07_DarkMatterGap.lean` exited 0; 15 printed theorem audits have only standard axioms and no sorryAx. `python experiments/q07_lean_bridge_test.py` exited 0, source unchanged. Bridge is arithmetic illustration, not physical validation.

```
'Barbarosa.Q07Gap.flat_curve_iff_linear_enclosed_mass' depends on axioms: [propext]
'Barbarosa.Q07Gap.keplerian_strictly_falls' depends on axioms: [propext]
'Barbarosa.Q07Gap.additive_floor_diverges_strictly' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q07Gap.solid_body_core_rises' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q07Gap.local_renorm_preserves_shape_ratio' depends on axioms: [propext]
'Barbarosa.Q07Gap.quadratic_excess_formula' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q07Gap.quadratic_excess_nonzero' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q07Gap.zero_feedback_linear_recovery' depends on axioms: [propext]
'Barbarosa.Q07Gap.positive_feedback_screens' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q07Gap.congestion_feedback_antiscreens' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q07Gap.conductance_excess_witness_screening' does not depend on any axioms
'Barbarosa.Q07Gap.conductance_excess_witness_congestion' does not depend on any axioms
'Barbarosa.Q07Gap.btfr_scaling_law' depends on axioms: [propext]
'Barbarosa.Q07Gap.btfr_concrete_witness' does not depend on any axioms
'Barbarosa.Q07Gap.horizon_floor_monotone_worsens' depends on axioms: [propext, Quot.sound]
```
