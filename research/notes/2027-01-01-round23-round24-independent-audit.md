# Round 23–24 independent audit: kinematics, purity and entropy

2027-01-01, 23:00 UTC cycle. Source attribution: Physics Drive Round 23 progress log revision 21:09:49.103Z, Module30 revision 21:09:21.343Z and script 21:09:19.856Z; Round 24 log revision 22:28:02.714Z, Module31 22:27:34.457Z and script 22:27:33.239Z. These six items were reconciled with merged PRs #48 and #49; both Lean sources differ only in blank-line formatting after BOM/LF normalization; both script Git blob hashes match the raw Drive bytes. No redundant imports.

## Independent verification

Official Lean 4.15.0 Linux, commit 11651562caae, no Mathlib imports. Each original source matched the Git blob before running.

| Artifact | Blob | Result |
|---|---|---|
| Module30 original | e17e2fe2a21fd209391ffde45d936f10d8395651 | PASS, 10 printed theorem audits, standard axioms only |
| Module31 original | a6e7de07cf4f0cc36f73bfd475261b70ba12d308 | FAIL: six unknown Int.mul_self_nonneg at lines 50–52, 59–61; two theorems report sorryAx |
| Module31 repaired | d0d702dcaaea4749730fca3b690ddc40a61fb2a7 | PASS, 8 printed audits, standard axioms only |
| Independent controls | ca059fcdaca16d4caac58b023247fad120c80ca9 | PASS, 5 theorems, no axioms |
| Module30 bridge | e043c7e037cfd2ac1ea8014b83a88ecabcc3dc53 | Python, 500/500 PASS |
| Module31 bridge | c22b6922bbda80d04abcb0ad58fcee53099eb9bc | Python, 500/500 PASS |

Repair introduces a private square-nonnegativity proof (sign cases with Int.mul_nonneg), replacing the missing constant without changing theorem statements. [Original proposal](../../formal/proposals/2027-01-01/Module31_NoCloningPurityAndEntropyCore.lean) retained; [repaired copy](../../formal/repaired/2027-01-01/Module31_NoCloningPurityAndEntropyCore.lean) and [independent controls](../../formal/independent/Round23Round24Controls.lean) are not canonical. Reproduce using `lean <file>` with 4.15.0, and `python experiments/module30_lean_bridge_test.py`, `python experiments/module31_lean_bridge_test.py`.

## B-TEST-003-21 (Q01/Q03): Lorentz law as a conditional consistency check

Canonical Lean baseline 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa; anchors Herm2.det_pureLink and Herm2.basis_free_null_incidence. Module30.vel_add_upper_gap, vel_add_lower_gap and lorentz_subluminal_denom_pos establish closure for strictly subluminal inputs, assuming the velocity addition formula. At p=-1,q=1,r=s=1, both cross-products are zero: opposite null velocities cannot be composed by that rational formula. Thus numerator=denominator alone is insufficient to assert c invariance; physical interpretation requires nonzero denominator. The unnormalized boost scales intervals by q²−p², not an isometry: (p,q,t,x)=(1,2,1,0) gives interval 3 rather than 1. For |p|<q, normalization by sqrt(q²−p²) and admissible coordinate changes are needed. The first Python null-ray comparison is tautological; the negative-ray test and general interval identity do carry information. None derives Lorentz boosts, dimensionality, or c from T. Controls: opposite_null_velocities_undefined, raw_boost_not_isometry. Next test: obtain a shared operational proper interval and transformation rule from canonical link/clock composition rather than postulate it.

## B-TEST-002-15 (Q02/Q10/Q11): purity, no cloning and arrow of time

Q02 is the time/arrow question; Q10 is apparent collapse, Q11 complex interference/Born rule. Source question labels are retained in original files; use these canonical IDs for the audit. Canonical anchors Herm2.clockShift, compass_invariance_pins_born_exponent_two, compass_rotation_preserves_pureLink_trace, watch_zero_decoherence_and_eraser. Module31.purity_eq_one_iff_pure_state is an integer identity assuming the Bloch-ball representation and r>0 for a physical ratio. At r=x=y=z=0, purityNum=purityDen=0: the equality gives no normalized state. The no-cloning algebra pq=p² implies p=0 or p=q; interpreting it as no cloning assumes q≠0, normalized states, a shared blank ancilla and an inner-product-preserving map with product outputs. A rational overlap witness does not build the complex Hilbert-space model.

Binomial peak and count witnesses concern a chosen binary state space, not an entropy law. A reversible flip of the first bit maps (true,false), multiplicity 2, to (false,false), multiplicity 1; applying it twice restores every state. Thus an invertible dynamics plus multiplicity counting does not guarantee monotonic coarse-grained entropy, even with an initially larger macrostate. Lean checks flipFirst_involutive and reversible_step_can_lower_multiplicity, and zero_radius_degenerate. The missing bridge is a derived state measure/coarse graining, low-entropy boundary condition and dynamical typicality (or open-system mechanism). No measurement outcome selection or Born rule follows. Next test: define admitted maps from T and see whether reversible entropy-decrease countermodels remain admissible.

All findings are conditional or exact counterexamples to stronger interpretations, not empirical discoveries. No canonical declarations changed. The 17 previous open PR heads are unchanged, with prior compilation diagnostics still outstanding; no new unreviewed merge.
