# Q11 PR #20 independent proof repair

2027-01-01 — existing proposal; canonical mathematical model unchanged. Baseline PR head `71cd44f8bcc9495e5cf2e87c69afec0ade94c460`. Original Lean blob `69d6ccffbaab8f9dc2d292aee2fe2b5b7e65b93b`; repaired Lean blob `b57600ad29fb343861682704e480ab4031236fa7`. Original Python bridge unchanged.

Proof-only: replace absent Int.sub_neg_eq_add with Int.sub_eq_add_neg, and reassociate products before omega in two_path_interference_identity. Clarify finite Gaussian-unit C4 model; continuous U(1) is not established by the integer algebra. PureLink is rank at most one, and dephasing gives an unnormalized mixture, not outcome selection. B-002/Q11 anchors compass_invariance_pins_born_exponent_two and compass_rotation_preserves_pureLink_trace in canonical Lean baseline 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa.

All theorem statements unchanged. Lean version 4.15.0, commit 11651562caae, official Linux release. Commands: `lean formal/proposals/2027-01-01/Q11_QuantumMeasurementGap.lean` (exit 0) and `python3 experiments/q11_lean_bridge_test.py` (exit 0; 500 randomized trials, all exact counters and negative controls pass). No sorryAx; only standard axioms. 15 theorems audited individually. Python floating checks are numerical, not proofs. Proof receipt:

```text
'ProjectBarbarosa.Q11Proposal.cint_mul_comm' depends on axioms: [propext]
'ProjectBarbarosa.Q11Proposal.cint_mul_assoc' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q11Proposal.cint_conj_mul' depends on axioms: [propext]
'ProjectBarbarosa.Q11Proposal.cint_mul_conj_unit' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q11Proposal.cint_normSq_mul' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q11Proposal.two_path_interference_identity' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q11Proposal.constructive_interference_witness' does not depend on any axioms
'ProjectBarbarosa.Q11Proposal.destructive_interference_witness' does not depend on any axioms
'ProjectBarbarosa.Q11Proposal.quadrature_zero_cross_term_witness' does not depend on any axioms
'ProjectBarbarosa.Q11Proposal.real_imag_quadrature_orthogonal' depends on axioms: [propext]
'ProjectBarbarosa.Q11Proposal.pureLink_trace_eq_norm_sum' does not depend on any axioms
'ProjectBarbarosa.Q11Proposal.pureLink_det_zero' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q11Proposal.pureLink_unit_phase_invariant' depends on axioms: [propext, Quot.sound]
'ProjectBarbarosa.Q11Proposal.clock_origin_decoherence_kills_coherence' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'ProjectBarbarosa.Q11Proposal.decohered_pointer_not_rank_one' does not depend on any axioms
```
