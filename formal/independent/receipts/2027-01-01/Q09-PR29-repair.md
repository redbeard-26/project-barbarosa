# Q09 PR #29: independent proof repair

Original head: a97fe69285c6ccf44369d7572e7b6054000b10fa. Original Lean blob: a9df9292cc6b0e14c9a14f223bb83dd5b1a7c7ea. Repaired Lean blob: 3e1249f72ff118ef8bf15f44828dad5e766f91bb. Canonical baseline: 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa (unchanged).

Replace unavailable Nat.le_of_mul_le_mul_right with explicit cases and strict multiplication monotonicity under dt>0. Statements unchanged. LIV bounds are conditional on inserted energy and observational inputs; an above-grain ratio is not a controlled EFT prediction. B-005/Q09 canonical lieb_robinson_cone_suppression; link capacity remains unproved.

## Reproduction
Official Lean 4.15.0 Linux release (11651562caae), standalone no Mathlib: `lean formal/proposals/2027-01-01/Q09_FiniteBandwidthGap.lean` exited 0; 10 printed theorem audits have only standard axioms and no sorryAx. `python experiments/q09_lean_bridge_test.py` exited 0, source unchanged. Bridge is arithmetic illustration, not physical validation.

```
'Barbarosa.Q09Gap.uv_cutoff_mono_capacity' does not depend on any axioms
'Barbarosa.Q09Gap.uv_cutoff_tightens_with_tick' does not depend on any axioms
'Barbarosa.Q09Gap.nyquist_bottleneck_two_hop' depends on axioms: [propext]
'Barbarosa.Q09Gap.capacity_limits_precursor' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q09Gap.quad_liv_strictly_smaller_than_linear' depends on axioms: [propext]
'Barbarosa.Q09Gap.linear_safe_implies_quad_safe' depends on axioms: [propext]
'Barbarosa.Q09Gap.linear_grb_violation_when_E_gt_Eg' does not depend on any axioms
'Barbarosa.Q09Gap.q09_grb_p1_linear_ruled_out' does not depend on any axioms
'Barbarosa.Q09Gap.q09_p1_linear_requires_super_planck' does not depend on any axioms
'Barbarosa.Q09Gap.q09_grb_p2_planck_safe_with_margin' does not depend on any axioms
```
