# Q12 PR #31 independent proof repair

2027-01-01 — existing proposal; canonical mathematical model unchanged. Baseline PR head `69d91fc8159099a815eca84375af66a93e09da5f`. Original Lean blob `b71b1669e2f2391c207a2e383a1692aca15f8f69`; repaired Lean blob `4491306d5f2ceb72119b6a30ba1c6016169bd0de`. Original Python bridge unchanged.

Proof-only: expand products in ad_neg_eq_self, derive (w−1)(w+1)=0 to prove int_sq_eq_one_iff, preserve oneQ through change in ad_kernel_pm_one, simplify projected nonzero hypothesis before omega in spinor_2pi_flip_vs_vector_trivial. Clarify discrete Q8 adjoint kernel is not a continuous SU(2) covering theorem; wrongStatsPhase is the constant +1 map, not −1 on integer spins. Added all omitted theorem audit commands. B-002/Q12 anchors Herm2.det_pureLink and the missing canonical spinor exchange representation; no spin-statistics derivation.

All theorem statements unchanged. Lean version 4.15.0, commit 11651562caae, official Linux release. Commands: `lean formal/proposals/2027-01-01/Q12_SpinorDoubleCoverGap.lean` (exit 0) and `python3 experiments/q12_lean_bridge_test.py` (exit 0; 500 randomized trials, all exact counters and negative controls pass). No sorryAx; only standard axioms. 24 theorems audited individually. Python floating checks are numerical, not proofs. Proof receipt:

```text
'ProjectBarbarosa.Q12Gap.quat_normSq_mul' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.conj_mul' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.mul_assoc' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.ad_neg_eq_self' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.ad_group_hom' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.ad_preserves_pure' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.ad_preserves_normSq' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.ad_kernel_pm_one' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.rot_2pi_eq_neg_one' does not depend on any axioms
'ProjectBarbarosa.Q12Gap.rot_4pi_eq_one' does not depend on any axioms
'ProjectBarbarosa.Q12Gap.rot_2pi_vector_eq_one' depends on axioms: [propext]
'ProjectBarbarosa.Q12Gap.spinor_2pi_flip_vs_vector_trivial' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.boson_even_2s_plus_one' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.fermion_odd_2s_minus_one' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.double_twist_always_plus_one' does not depend on any axioms
'ProjectBarbarosa.Q12Gap.two_spin_composite_phase' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.kinematic_4pi_does_not_force_dynamics' does not depend on any axioms
'ProjectBarbarosa.Q12Gap.mul_oneQ' depends on axioms: [propext]
'ProjectBarbarosa.Q12Gap.oneQ_mul' depends on axioms: [propext]
'ProjectBarbarosa.Q12Gap.mul_conj_eq_normSq' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.conj_mul_eq_normSq' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.int_sq_eq_one_iff' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q12Gap.rot_pi_is_unit' does not depend on any axioms
'ProjectBarbarosa.Q12Gap.rot_3pi_eq_neg_rotPi' does not depend on any axioms
```
