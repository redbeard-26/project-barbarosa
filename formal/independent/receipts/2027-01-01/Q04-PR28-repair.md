# Q04 PR #28: independent proof repair

Original head: 3e8c7d3eff43772296caef38e92a7bccf328f681. Original Lean blob: 30cb49eed1bf5927f2da3edbf1a2b762f38f5ae1. Repaired Lean blob: 4236315cce59305d01dc74a0861f02043a537664. Canonical baseline: 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa (unchanged).

Normalize expanded integer polynomials by distributivity, AC sorting, numeral reduction and reassociation before omega. Statements unchanged. The PPN coefficients and perihelion algebra assume the supplied metric ansatz; isotropic numerator monotonicity alone does not prove physical clock slowing, and no metric dynamics follow. Canonical anchors Herm2.det and Herm2.sub; conditional B-004/Q04.

## Reproduction
Official Lean 4.15.0 Linux release (11651562caae), standalone no Mathlib: `lean formal/proposals/2027-01-01/Q04_ClockSlowingGap.lean` exited 0; 14 printed theorem audits have only standard axioms and no sorryAx. `python experiments/q04_lean_bridge_test.py` exited 0, source unchanged. Bridge is arithmetic illustration, not physical validation.

```
'Barbarosa.Q04ClockSlowingGap.g00_lin_exact_expansion' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.g00_lin_pins_beta_half' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.g00_gr_minus_lin_eq_u_sq' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.g00_lin_fails_gr_at_quarter' does not depend on any axioms
'Barbarosa.Q04ClockSlowingGap.g00_iso_matches_gr_to_u2' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.g00_iso_minus_lin_exact' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.perihelion_gr_eq_one' does not depend on any axioms
'Barbarosa.Q04ClockSlowingGap.perihelion_lin_adjugate_eq_seven_sixths' does not depend on any axioms
'Barbarosa.Q04ClockSlowingGap.perihelion_nordstrom_wrong_sign' does not depend on any axioms
'Barbarosa.Q04ClockSlowingGap.perihelion_error_from_beta' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.null_echo_lin_matches_gamma_one' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.null_echo_iso_matches_gamma_one' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.clock_slowing_lin_monotone' depends on axioms: [propext, Quot.sound]
'Barbarosa.Q04ClockSlowingGap.clock_slowing_iso_num_monotone' depends on axioms: [propext, Quot.sound]
```
