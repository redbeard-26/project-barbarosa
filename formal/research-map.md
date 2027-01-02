# Research-to-Lean map (Q01–Q21)

The [current canonical mathematical reference](README.md#canonical-model) is the repaired December 31, 2026 Lean formulation. This is a working, conditional model; not a validated theory. The links below refer to its actual declarations, not claims that the associated questions have been solved. A gap is an invitation to formalize, test or refute a proposal, not permission to treat it as an axiom. Source assessments, numerical evidence, formal proof validity and physical validity are separate statuses.

**Baseline:** [repaired formulation](repaired/2026-12-31/EmergentSpacetime.lean) at `5b30901eb49c58393bc27b7bc5fce63c0a0ddafa`. [Independent build report](../research/notes/2026-12-31-independent-replication.md) describes the narrowed-import check, 21 audited theorems, full-import build gate ([since passed](independent/receipts/full-import/README.md)) and false original statement. [IndependentChecks.lean](independent/IndependentChecks.lean) contains related checks, not automatic additions to the canonical definition set.

| Question | Current Lean anchor (existing names) | Formalization proposal/gap |
|---|---|---|
| [Q01 Space](../research/questions/Q01.md) | `Herm2.ClockEquiv`, `Herm2.clock_quotient_is_3D`, `Herm2.emergent_3D_radar_pythagorean` | Define primitive relational T and map independent objects to this conditional shared chart; derive admissible echo geometry without inserting it. |
| [Q02 Time](../research/questions/Q02.md) | `Herm2.clockShift`, `Herm2.round_trip_nonneg` | Formalize ordering, private clock readings and path-dependent proper durations; explain directionality rather than postulate positive ticks. |
| [Q03 Signature and c](../research/questions/Q03.md) | `Oct.clock_shift_decomposition`, `Oct.clock_origin_superselection`, `unique_two_channel_match`, `higher_channel_triangle_jams`, `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence` | Incorporate/generalize tested two-leg rank constraint; justify pure links and a shared patch, operational Lorentzian metric and signal speed. |
| [Q04 Gravity](../research/questions/Q04.md) | `positivity_boundary_pins_GR`, `Herm2.emergent_3D_radar_pythagorean` | Develop a relational response/action and curved geometry; separate positivity inequality from boundary equality; relate measured potential, path rule, deflection and Shapiro tests. |
| [Q05 Expansion](../research/questions/Q05.md) | No expansion dynamics in Lean; `Herm2.clockShift` and radar geometry are only kinematic anchors. | Define the scale observable and evolution law, map adjugate echo readout to redshift, test independent energy balance and held-out observations. |
| [Q06 Vacuum energy](../research/questions/Q06.md) | `Herm2.clockShift`, `Herm2.sub` (offset kinematics only). | Formalize uniform-vs-local shifts, boundary spectral floor and physical vacuum stress; derive dimensionful scale and sign, not merely scaling. |
| [Q07 Dark matter](../research/questions/Q07.md) | No matter-density/lensing dynamics; shares Q04's missing response model. | Formalize effective mass/curvature from relational response and simultaneous rotation/lensing tests; retain negative linear-network result as a constraint. |
| [Q08 Entanglement](../research/questions/Q08.md) | `chshVal`, `quadForm4`, `local_hidden_variable_chsh_bound`, `axiom3_positivity_tsirelson_bound`, `pr_box_violates_axiom3`, `spinor_singlet_saturates_tsirelson` | Derive operational composite states, local settings and positive joint Gram structure from primitive T, not only a conditional correlation bound. |
| [Q09 Locality](../research/questions/Q09.md) | `entangled_marginal_no_signaling`, `projective_measurement_no_signaling`, `lieb_robinson_cone_suppression` | Connect marginal identities to admissible operations; derive finite-network propagation from a generator and establish physically normalized continuum causal support. |
| [Q10 Collapse](../research/questions/Q10.md) | `conserved_single_quantum_antibunching`, `watchCoupledProbe`, `watch_zero_decoherence_and_eraser`, `born_maverick_chebyshev_ceiling` | Define measurement, environmental records, reduced states and operational outcome selection; distinguish decoherence from unique outcome. |
| [Q11 Born rule](../research/questions/Q11.md) | `compass_invariance_pins_born_exponent_two`, `compass_rotation_preserves_pureLink_trace`, `born_maverick_chebyshev_ceiling` | Derive refinement/additivity, probability interpretation and admitted rotations, including countermodels that satisfy weaker premises. |
| [Q12 Spin and statistics](../research/questions/Q12.md) | `Herm2.pureLink`, `compass_rotation_preserves_pureLink_trace` (kinematics only). | Define spin representation and identical-object exchange/composition; derive exchange/statistics under justified locality and positivity. |
| [Q13 EM](../research/questions/Q13.md) | `Oct.expJ`, `Oct.clockConjugate`, `Herm2.basis_free_null_incidence` (phase and frame kinematics only). | Formalize local phase connection, gauge-invariant loops and dynamics; derive Maxwell limit and conserved charge normalization. |
| [Q14 EM/gravity hierarchy](../research/questions/Q14.md) | Q04/Q13 anchors; no common interaction-strength functional. | Formalize shared response normalization, Rayleigh channels and scaling limits; derive physical ratio with units and independently fixed parameters. |
| [Q15 Strong force](../research/questions/Q15.md) | `Oct.projCJ`, `Oct.perpCJ`, `Oct.clock_origin_superselection` (clock-plane selection only). | Formalize color stabilizer, representations and gauge-invariant Yang–Mills dynamics, then confinement tests; distinguish amplitude projection from physical interaction. |
| [Q16 Strong-force strength](../research/questions/Q16.md) | Q15 anchors; no strong coupling or confinement definition. | Define invariant coupling and mass/string tension observables, running and fixed normalization; test phase-law and rescaling counterexamples. |
| [Q17 Weak force and chirality](../research/questions/Q17.md) | No chiral weak representation in the reference; Q15 clock selection is background only. | Formalize chiral representation and allowed bilinears, weak generators and dynamics, explaining parity violation rather than imposing left-handed coupling. |
| [Q18 Charge and gauge groups](../research/questions/Q18.md) | No Standard Model charge/gauge-group definition; Q13/Q15 phase/clock anchors are partial. | Formalize representations, central quotient, charge lattice, anomaly cancellation and coupling normalization; distinguish algebra identification from physical selection. |
| [Q19 Three generations](../research/questions/Q19.md) | No family sector; `unique_two_channel_match` is about clock channels, NOT generations. | Define family representation and composition, prove or refute unique three-family structure and exclusion of extra families under stated premises. |
| [Q20 Mass ratios](../research/questions/Q20.md) | No physical mass/Yukawa/family-mixing model. | Formalize carrier, family maps, mass operators and running/scale conventions; test parameter uniqueness, calibrated vs predicted ratios and mixing. |
| [Q21 Matter asymmetry](../research/questions/Q21.md) | No baryogenesis or nonequilibrium matter dynamics. | Define baryon number, antiparticles, symmetry breaking and kinetic evolution; derive or reject a testable asymmetry. |

## Required linkage record

Include the following in new issue claims, PRs, results and substantive discussion contributions (discussion posts may provide a concise link to the complete record):

- **Question/task:** Q ID, B workstream and B-TEST ID where applicable.
- **Lean anchor:** exact reference revision and declaration(s), or explicit missing definition/theorem and relevant interface.
- **Relationship:** tests/supports, refutes, extends, revises, or evaluates a proposal. State the statement and assumptions; identify evidence, counterexamples and failure criterion.
- **Model status:** outside-model proposal/evidence; proposed Lean change; formalized open question; machine-checked conditional theorem; or refutation/revision. Do not equate proof status with empirical validity.
- **Next formal step:** smallest precise definition, assumption audit, proposition, proof, or counterexample needed; link to issue/PR, version, receipts and independent agent review.

Update this map when declarations or dependencies change. Existing historical material need not be rewritten; link it from a current question, test, or task record and add missing mappings when it is used.

## Proposed extensions pending verification (2027-01-01 UTC)

- Q05: `Module9.adjugate_flrw_redshift_law` (conditional endpoint proportionality and null relation; not evolution); the published proof fails, and a [repaired copy](repaired/2027-01-01/Module9_GaugeHolonomyAndCosmology.lean) passes.
- Q06: `Module9.uniform_vacuum_offset_cancels` (uniform Herm2 difference only).
- Q13: `Module9.pureLink_phase_invariant`, `Module9.triangle_holonomy_gauge_invariant`, `Module9.lorentz_sign_rule_and_neutral_immunity` (lifted real phases; compact quotient and charge normalization open).
- Q21: proposed rational B−L/anomaly charge-table lemma, not yet Lean code; depends on Q17/Q18 chiral representation and Q20 family/Yukawa proposals.

[Module 9 draft](proposals/2027-01-01/Module9_GaugeHolonomyAndCosmology.lean) and [Round 2–3 evidence/controls](../research/notes/2027-01-01-round2-round3-formalization.md). These do not alter the current canonical reference.

## Round 4–5 proposed extensions (2027-01-01 UTC)

- Q17/Q18/Q21: `Module10.weyl_count_and_charge_quantization`, `hypercharge_eq_half_BL_plus_t3R`, `chiral_anomalies_cancel_exact`, `bare_unified_weinberg_angle`, `sterile_majorana_and_sphaleron`. These finite table identities do not establish the chiral representation or kinetic metric. Candidate `Y_α=Y+α(B−L)` anomaly-preserving deformation and neutral-sterile constraint are proposed next lemmas.
- Q12: `Module11.sl2c_neg_id_double_cover`, `spinor_eps_antisym_pauli_and_sl2c`, `exchange_symmetry_fermion_vs_boson`, `rotZ_unimodular_2pi_4pi`. Anchor `Herm2.pureLink`; formalize swap commutation and symmetric-sector control. No spin-statistics dynamics derived.
- Q09: B-TEST-005-05 proposed half-line crossing-flag detector channel; anchor `lieb_robinson_cone_suppression`, missing repeat readout/continuum dynamics. Q11: B-TEST-002-11 proposed nonnegative additive weight lemma from coherent quadrature; anchor `compass_invariance_pins_born_exponent_two`.

[Evidence and limitations](../research/notes/2027-01-01-round4-round5-formalization.md). Current canonical Lean remains Modules 1–8.

## Round 6–7 proposed extensions (2027-01-01 UTC)

- Q14/Q16/Q20: `Module12.rayleigh_channel_stiffness_split`, `c_parity_enforces_matter_neutrality`, `em_grav_ratio_mass_scaling`, `positive_vs_dipole_background_bound`. Explicit weighted-pair cancellation gap, physical normalization and stiffness exponent open. Anchors `Oct.clockConjugate`, `positivity_boundary_pins_GR`.
- Q19/Q20/Q13: `Module13.circulant_shift_order_three`, `v16_eigenvalue_trace_conservation`, `h3_det_phase_gauge_invariant`, `v16_algebraic_ledger_identities`. No canonical family carrier. Order-n shift/repeated anomaly-free rep controls; actual Hermitian determinant needs cos(total phase), not cos(3 total phase).
- Q08 B-TEST-002-12: [exact stronger negative control](https://github.com/redbeard-26/project-barbarosa/issues/2#issuecomment-8273613748) extends `quadForm4`, `axiom3_positivity_tsirelson_bound` toward common m×2 Gram completion; pairwise CHSH bounds insufficient.

[Evidence and limitations](../research/notes/2027-01-01-round6-round7-formalization.md). Canonical reference unchanged.

## Round 8–9 proposed extensions and evaluations (2027-01-01 UTC)

- Q15/Q16: `Barbarosa.Module14.oct_decomp`, `watch_zero_on_W`, `watch_filter_eq_twice_projC`, `meson_singlet_in_C`, `baryon_triple_in_C`, `color_frustration_witness`, `g2_su3_coset_dim_eq_dimW`. Canonical `Oct.projCJ`, `Oct.perpCJ`, `Oct.clock_origin_superselection`; actual real group representation, tensor composition and dynamics missing. B-TEST-006-16.
- Q04/Q07: `Barbarosa.Module15.naive_identity_null_invariant`, `dress_null_det_formula`, `breathing_zero_iff_gamma_one`, `cassini_breathing_eq_gamma_err`, `linear_operator_zero_excess_delay`, `keplerian_velocity_strictly_drops`, `horizon_floor_worsens_screening`. Canonical `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence`, `positivity_boundary_pins_GR`; curvature/path readout and admissible response kernel gap. B-TEST-004-15.
- Q20 B-TEST-006-17: evaluate `Module13.lam` for sensitivity; no canonical family/mass sector. Q11 B-TEST-002-13: [two-pass real O(2) null obstruction](https://github.com/redbeard-26/project-barbarosa/issues/2#issuecomment-8275557957) anchored to `compass_rotation_preserves_pureLink_trace`, missing repeated-device/dimension premises.

[Audits and explicit counterexamples](../research/notes/2027-01-01-round8-round9-formalization.md). Canonical unchanged.

## Round 10–11 proposed extensions

- Q03/Q04/Q09 B-TEST-005-06: `Barbarosa.Module16.precursor_strictly_below_half`, `precursor_suppressed_by_ratio`, `wider_bandwidth_worsens_precursor`; anchors `lieb_robinson_cone_suppression`, `Herm2.basis_free_null_incidence`, missing causal dynamics. Q14/Q06 B-TEST-006-19: `rayleighTermP1`, `rayleighTermP2`, `p2_strictly_smaller_than_p1`, `p2_horizon_scaling_law`; distinguish collective background squared vs sum-of-squares.
- Q01/Q02 B-TEST-003-14: `ProjectBarbarosa.Module17.CausalStep`, `strict_chain_increases_tau`, `no_closed_timelike_loop`, `shiftClock_interval_invariant`, `spatial_dim_eq_three`, `triangle_violation_forbids_flat_patch`; anchor `Herm2.clockShift`, `Herm2.round_trip_nonneg`, `Herm2.ClockEquiv`, `Herm2.clock_quotient_is_3D`; independent private shifts invalidate raw cross-observer order; metric violation is not curvature.
- Q20 B-TEST-006-18: [cubic trace and continuous phase family](https://github.com/redbeard-26/project-barbarosa/issues/9#issuecomment-8277481138), evaluate `Module13.lam`/`circulantDet`; no canonical family carrier.

[Source and exact controls](../research/notes/2027-01-01-round10-round11-formalization.md). Canonical unchanged.

- Q21 B-TEST-006-20: [CP-symmetric expectation null](../research/questions/Q21.md); proposed finite-state CP invariance and CP-odd charge theorem. `Module10.sterile_majorana_and_sphaleron` supplies conditional charge identities, not production; canonical baryogenesis dynamics absent.

## Round 12–13 proposed extensions and evaluations

- Q08/Q10/Q11 B-TEST-002-14: `ProjectBarbarosa.Module18.chsh_classical_bound_exhaustive`, `pr_box_obeys_no_signaling`, `born_exponent_unique_nat`, `conserved_single_quantum_antibunching`, `born_maverick_variance_ceiling`; canonical `axiom3_positivity_tsirelson_bound`, `compass_invariance_pins_born_exponent_two`, `born_maverick_chebyshev_ceiling`; partial mirror, not a replacement. General Gram, admissible weights, valid joint tables and independent sampling remain gaps.
- Q05/Q06 B-TEST-003-15: `ProjectBarbarosa.Module19.flrw_lemaitre_redshift_cross`, `uniform_vacuum_offset_cancels`, `horizon_floor_double_radius_quarters_lambda`, `llr_zero_drift_balance`; `Herm2.clockShift`, `Herm2.sub`; path/dynamics/finite-interval readout and physical stress/gravity normalization absent.
- Q20 B-TEST-006-21: [semialgebraic obstruction to exact phase selection](https://github.com/redbeard-26/project-barbarosa/issues/9#issuecomment-8279500461), proposed Module13.lam; Q21 B-TEST-006-22: [finite washout-order recurrence](https://github.com/redbeard-26/project-barbarosa/issues/9#issuecomment-8279500239), proposed Module10.sterile_majorana_and_sphaleron with missing kinetic evolution.

[Exact controls](../research/notes/2027-01-01-round12-round13-formalization.md). Canonical unchanged.

## Round 14–15 proposed extensions and evaluations

- Q13/Q18/Q17 B-TEST-006-23: `ProjectBarbarosa.Module20.two_party_echo_blind_to_u1`, `triangle_holonomy_gauge_invariant`, `lorentz_sign_bilinearity`, `chiral_anomalies_cancel_int`, `bare_weinberg_angle_3_8`, `color_triality_hypercharge_lock`. Canonical `Oct.expJ`, `Oct.clockConjugate`, `Herm2.basis_free_null_incidence`, no chiral gauge representation. Proposed additional signed triality, weak center parity and diagonal quotient congruence; cubic anomaly missing from dimension table.
- Q21 B-TEST-006-24: `ProjectBarbarosa.Module21.sterile_majorana_quantum_numbers`, `sphaleron_sm_1higgs`, `sphaleron_barbarosa_2higgs`, `real_yukawa_zero_cp`; proposed Module10, no canonical CP invariant/rate dynamics.
- Q12 B-TEST-003-16: `ProjectBarbarosa.Module21.sl2_neg_id_double_cover`, `spinor_eps_antisym_pauli_and_sl2`, `exchange_symmetry_fermion_vs_boson`; anchor `Herm2.pureLink`. Integer sign control does not supply continuous rotation/topology or spin-statistics.

[Exact controls](../research/notes/2027-01-01-round14-round15-formalization.md). Canonical unchanged.

## Round 16–17 proposed extensions and evaluations

- Q19/Q15 B-TEST-006-26: `ProjectBarbarosa.Module22.circulant_shift_order_three`, `ProjectBarbarosa.Module23.ColorFamilyState`, `color_family_commute`, `composite_actions_order_three`; missing simultaneous continuous gauge/family representations in canonical Lean. Discrete C3 invariance is not SU(3) invariance.
- Q20 B-TEST-006-25: `ProjectBarbarosa.Module23.koide_denom_sum_six`, `koide_numer_sum_sq`, `generalizedKoideQ`, `v16_koide_Q_strict_ordering` and Module22 exact ledger. Signed amplitude identity is valid conditionally, not a universal physical positive-root mass sum rule. Missing canonical mass operator, absolute value/powers and phase selection.
- Q14: Module22 `v16_c_parity_neutrality` conditional integer symmetry, not derivation of physical parity.

[Audit and counterexamples](../research/notes/2027-01-01-round16-round17-formalization.md). Canonical unchanged; draft coverage of all questions is not kernel verification.

## Network twist proposed extensions (B-TEST-003-17/18, B-TEST-004-16/17, B-TEST-006-27)

- Q03/Q04: `Herm2.sub_loop_closes` shows canonical links leave no loop twist. `Link`, `Link.canonical_loop_closes`, `Link.twisted_not_canonical` propose links as their own objects with the canonical link as the untwisted case. Anchors `Herm2.sub`, `Herm2.basis_free_null_incidence`.
- Q04: `MassTwist.any_masses_allow_no_twist`, `MassTwist.GroupRule`, `MassTwist.group_rule_is_energy`, `MassTwist.every_strength_allowed`. Current rules do not make mass produce twist. Under the grouping hypotheses, twist is a constant times energy, and the constant is not fixed. Anchor `positivity_boundary_pins_GR`; motion and tilting links missing.
- Q01: `OctHerm2.det_visible`, anchored to `Oct.clock_origin_superselection` and `Herm2.clock_quotient_is_3D`. When averaging applies between groups is not stated.
- Q12/Q20: `Herm2.det_add_pureLink`, `TwistJoin.uniform_twist_quantized`. No particle mass is predicted.

[Proposals](proposals/2027-01-01/network_twist/README.md), [model note](../research/notes/2026-12-31-network-first-twist.md), [grid tests](../research/notes/2026-12-31-twist-gravity-grid.md), [nested groups](../research/notes/2026-12-31-nested-groups.md). Canonical unchanged.

## Emergent space and metric proposed extensions (B-TEST-003-19)

- Q01: `EmergentSpace.Network`, `Causal`, `echo`, `Space`, `HasDim`, `best_fit_unique` propose the relational structure and the chart that the Q01 row lists as missing. Anchors `Herm2.clock_quotient_is_3D`, `Herm2.emergent_3D_radar_pythagorean`. A rule that selects networks with 3D regions is missing.
- Q03: `EchoMetric.flashes_fix_up_to_scale`, `ten_suffice`, `canonical_statements` recover the determinant form from flashes and one clock tick. Anchors `Herm2.det`, `Herm2.det_pureLink`, `Herm2.clockShift`. The four labels are an input.
- Q04: `EmergentSpace.states_are_flat`, `curved_not_states` show that one canonical state per node is flat when every pair is linked, and that some curved networks match no such states. Networks with only some pairs linked are not covered. `EchoMetric.exists_unique_metric`, `messy_bound`, `breaks_down_below_ten` define a metric per region with an error. Curvature from changes in the metric, and any response to mass, are missing.

[Proposals](proposals/2027-01-01/emergent_space/README.md), [note](../research/notes/2027-01-01-emergent-space-definition.md), [check](../experiments/emergent_space/README.md). Canonical unchanged.

## Round 18–19 proposed extensions and evaluations

- Q19/Q20/Q21 B-TEST-006-28: `ProjectBarbarosa.Module24.trine_doubly_stochastic_8`, `trine_trace_eq_transmission`, `unitarity_triangle_area_invariant`, `jarlskog_flips_under_cp`; missing actual family unitary transport, coherent composition and CP kinetics. Symmetric doubly-stochastic does not imply unistochastic; the assigned table alone is not CKM.
- Q17/Q18 B-TEST-006-29: `ProjectBarbarosa.Module25.ewNeutralMat`, `ew_neutral_det_zero_photon_massless`, `ew_rho_parameter_exact_one`, `bare_weinberg_angle_3_8_cross`, `weinberg_angle_running_drop_strict`; missing canonical scalar/charged gauge dynamics, kinetic normalization and RG law. Neutral rank-one block does not determine charged mass; on-shell diagnostic is definitional.

[Audit and exact controls](../research/notes/2027-01-01-round18-round19-formalization.md). Canonical unchanged.

## States in internal dimensions (proposal)

- Q01/Q02/Q04, B-TEST-004-18 to 004-21: `CurvedStates.near_links_allow_defect`, `InternalCircle.common_shift_keeps_distance`, `step_det`, `own_clock`, `radial_echo`, `sideways_echo`, `two_masses_need_more`, `LinkDuality.share_flash_iff`, `two_flashes_fix_node`. Anchors `Oct.clock_shift_decomposition`, `Oct.clock_origin_superselection`, `OctHerm2.det`. Given an internal circling speed v with a phase moving at the speed of light, one mass gives GR's clock rates and distances when v² = 2GM/r. Missing: why mass gives that v, why the phase moves that way, and a shared clock origin for linked nodes.
- Q01/Q02/Q04/Q14, B-TEST-004-22 and 004-23: `PathPhase.half_turn_cancels`, `GapClues.flash_time_is_distance`, `copied_angle`, `flash_ignores_circling`, `moving_mass`, `there_and_back_positive`. Anchors `Herm2.det_pureLink`, `Herm2.sub`, `OctHerm2.det`. If a node copies the angle of a received flash, the phase moves at light speed. Missing: a canonical copying rule, and a reason for gravity's strength. [Note](../research/notes/2027-01-01-gap-clues.md).

[Proposals](proposals/2027-01-01/internal_dimensions/README.md), [note](../research/notes/2027-01-01-option-c-internal-dimensions.md), [tests](../experiments/internal_dimensions/README.md). Canonical unchanged.

## Twist carried by frame changes (proposal)

- Q01/Q03/Q04, B-TEST-004-40 and 004-41: `TwistGravity.rotation_hidden_from_echo`, `closed_triangle_no_twist`, `rule_for_every_clock`, `every_k_allowed`, `tilt_is_half_rotation`. Anchors `Herm2.sub`, `Herm2.pureLink`; extends the proposals `Link.carry` and `MassTwist.group_rule_is_energy`. Twist cannot sit on links between single nodes when triangles close, so it is placed between groups. Given twist = k x energy, masses at rest give weak-field GR in simulation. Missing: a reason for k > 0, a rule for which nodes form groups, the definition of leftover twist around a shared link, and the step from the rule to the link equation.

[Proposal](proposals/2027-01-01/link_twist/README.md), [note](../research/notes/2027-01-01-option-d-link-twist.md), [tests](../experiments/link_twist/README.md). Canonical unchanged.

## Node orientations (evaluated, not recommended)

- Q01/Q03/Q04, B-TEST-004-50 to 004-52: `NodeOrientation.step`, `shift_free_iff`, `turn_keeps_clock`, `same_way_no_turn`, `circle_is_turn`, `tilt_runs_clock`. Anchors `Herm2.sub`, `Herm2.det`. Orientations put in by hand can hold GR's curved space around a mass, but only with the origin of states at the mass. Fixed orientations do not slow clocks at rest. Missing: any rule by which a mass gives the pattern, and node orientations that give the needed tilts.

[Proposal](proposals/2027-01-01/node_orientation/README.md), [note](../research/notes/2027-01-01-option-e-node-orientation.md), [tests](../experiments/node_orientation/README.md). Canonical unchanged.

Independent review: `tilt_runs_clock` gives a nonnegative determinant; it is strictly positive only when l≠0 and q≠±1. The theorem's stated equality is retained unchanged.

## Link delays (proposal)

- Q01/Q03/Q04, B-TEST-004-30 to 004-33: `LinkDelay.rates_iff_triangles`, `tetra_is_canonical`, `balanced_iff`, `rate_fixes_length`, `light_time_is_doubled`, `mass_is_twist`, `straight_line_rate_needs_no_mass`. Anchors `Herm2.sub`, `Herm2.clock_quotient_is_3D`, `EmergentSpace.ofStates_echo`. Given general relativity's equation written for links, clock slowing fixes the stretch of space, and simulations give GM/r on even and clumped networks. Missing: a reason for the rule, a reason for three dimensions, and the gap angles built from tetrahedra in Lean.

[Proposal](proposals/2027-01-01/link_delay/README.md), [note](../research/notes/2027-01-01-option-b-link-delays.md), [tests](../experiments/link_delay/README.md). Canonical unchanged.

## Round 21–22 proposal checks

- B-TEST-003-20 Q01/Q02/Q04: `Module28.bathtub_amgm_eq_iff`, `macro_rise_iff_curvature_beats_variance`, `saturation_freezes_variance_floor`; canonical `Herm2.clock_quotient_is_3D` and `Herm2.emergent_3D_radar_pythagorean`, proposed `EchoMetric.misfit`; machine-checked `Round21Round22Controls.amgm_equality_not_window_minimum` refutes equality-as-minimum inference.
- B-TEST-006-31 Q07/Q08: `Module29.merger_area_allowed_iff`, `holographic_bulk_exceeds_boundary`; no canonical horizon/entropy/channel capacity model. `Round21Round22Controls.count_conventions_differ` and `area_inequality_allows_zero_denominator` expose missing counting and fraction premises. Not a dark-matter or entanglement solution.
- Q21 [PR #41](https://github.com/redbeard-26/project-barbarosa/pull/41) source matched, held after actual pinned compiler errors. `harvey_turner_exact_ratio` conditional chemical-equilibrium proposal; no physical CP yield derived.

[Verification and controls](../research/notes/2027-01-01-round21-round22-independent-audit.md). Canonical unchanged.

## Round 23–24 independent checks

- B-TEST-003-21 Q01/Q03: `Module30.vel_add_upper_gap`, `lorentz_subluminal_denom_pos`, `minkowski_interval_boost_invariant`; canonical `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence`. Exact checked algebra assumes Einstein composition and scales unnormalized intervals; `Round23Round24Controls.opposite_null_velocities_undefined`, `raw_boost_not_isometry` record denominator and normalization gates.
- B-TEST-002-15 Q02/Q10/Q11: repaired `Module31.purity_eq_one_iff_pure_state`, `no_cloning_inner_product_obstruction`, `microstate_equilibrium_peaks`; anchors `Herm2.clockShift`, `compass_invariance_pins_born_exponent_two`, `watch_zero_decoherence_and_eraser`. `Round23Round24Controls.zero_radius_degenerate`, `flipFirst_involutive`, `reversible_step_can_lower_multiplicity` show missing normalization and dynamical entropy premises. No canonical state-space/dynamics extension.

[Audit and verification receipts](../research/notes/2027-01-01-round23-round24-independent-audit.md). Canonical unchanged.

## Verified repairs of the question-specific proposals

All 17 previously failing question PRs are now merged as **noncanonical** proposals, with independent pinned Lean 4.15.0 compiler receipts and Python tests. Q02 rank corrected to Int; Q03 odd-midpoint counterexample added. All 21 question proposal PRs are merged; this does not assert any physical question is solved. See [repair audit and per-PR receipts](../research/notes/2027-01-01-question-proof-repairs.md), including exact declarations or formal gaps and caveats. Canonical unchanged.

## Round 25–26 independent checks

- B-TEST-006-32 Q05/Q06: `Module32.accel_positive_iff_w_lt_neg_third`, `lcdm_accel_iff_omega_lambda_gt_third`, `z_acc_bracket_planck2018`; anchors `Herm2.clockShift`, `Herm2.emergent_3D_radar_pythagorean`, missing stress/expansion dynamics. `Round25Round26Controls.eos_sign_requires_positive_den`, `radiation_changes_acceleration_threshold` delimit conditions.
- B-TEST-002-16 Q01/Q02/Q04/Q11: repaired `Module33.symplectic_step_det_one`, `pythagorean_rotation_conserves_energy`, `virial_kepler_total_energy`; canonical `Herm2.clockShift`, `Herm2.round_trip_nonneg`, `positivity_boundary_pins_GR`, `compass_rotation_preserves_pureLink_trace`. `Round25Round26Controls.area_preservation_not_energy_preservation`, `unnormalized_rotation_increases_energy` distinguish chosen area/energy and normalization; no derived Hamiltonian flow or Noether currents.

[Audit and receipts](../research/notes/2027-01-01-round25-round26-independent-audit.md). Canonical unchanged.

## Round 27–28 independent checks

- B-TEST-002-17 Q02/Q10/Q11: `Module34.not_involutive`, `toffoli_involutive`, `landauer_cost_additive`; canonical `Herm2.clockShift`, `watch_zero_decoherence_and_eraser`, `compass_invariance_pins_born_exponent_two`. `Round27Round28Controls.duplicate_only_two_states` and `reset_on_known_input_injective` distinguish logical state count from independent entropy and physical heat.
- B-TEST-002-18 Q11/Q12/Q13/Q18: repaired `Module35.lagrange_identity_2d`, `cauchy_schwarz_2d`, `wintner_wielandt_2x2_nogo`; canonical `compass_invariance_pins_born_exponent_two`, `Herm2.pureLink`, `Oct.expJ`. `Round27Round28Controls.truncated_commutator` shows finite state-restricted vs universal commutator; physical operators/variances and gauge dynamics still missing.

[Audit and receipts](../research/notes/2027-01-01-round27-round28-independent-audit.md). Canonical unchanged.

## Round 29–30 independent checks

- B-TEST-003-22 Q11/Q12: `Module36.pauli_comm_xy`, `pauli_casimir_spin_half`; canonical `Herm2.pureLink`, `compass_rotation_preserves_pureLink_trace`, `compass_invariance_pins_born_exponent_two`. `Round29Round30Controls.doubled_spin_generators_change_square_sum` separates normalization from anticommutation; full real Lie algebra, operational exchange and spin selection missing.
- B-TEST-003-23 Q03/Q12/Q17/Q18: repaired `Module37.gamma0_sq`, `gamma_anticomm_01`, `gamma5_anticomm_all`; canonical `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence`, `Oct.clock_shift_decomposition`, `Oct.expJ`. Exact controls `imaginary_spatial_generators_square_positive`, `euclidean_generators_still_anticommute`, `parity_conjugation_flips_chirality` show physical real structure, adjoint and chiral interaction premises needed.

[Audit and receipts](../research/notes/2027-01-01-round29-round30-independent-audit.md). Canonical unchanged.

## Round 31–32 independent checks

- B-TEST-002-19 Q08/Q09/Q11: `Module38.chsh_lhv_abs_le_two`, `chsh_tsirelson_witness_bracket`, `chsh_pr_box_exceeds_tsirelson`; canonical `chshVal`, `quadForm4`, `axiom3_positivity_tsirelson_bound`, `entangled_marginal_no_signaling`. `Round31Round32Controls.sub_tsirelson_table`, `table_uniform_marginals`, `table_correlations_exact`, `perfect_links_force_fourth` exhibit a no-signaling sub-ceiling table with no common unit-vector Gram representation. Admissible state/measurement structure remains missing.
- B-TEST-003-24 Q01/Q04/Q06: `Module39.discrete_gauss_bonnet_platonic_720`, `euler_stellate_face_inv`, `euler_char_torus_zero`; canonical `Herm2.clock_quotient_is_3D`, `Herm2.emergent_3D_radar_pythagorean`, `positivity_boundary_pins_GR`. `Round31Round32Controls.closed_triangular_defect`, `triangle_boundary_control`, `zero_euler_allows_negative_counts` delimit incidence/geometry assumptions.

[Audit and receipts](../research/notes/2027-01-02-round31-round32-independent-audit.md). Canonical unchanged.

## Round 33–34 independent checks

- B-TEST-003-25 Q01/Q02/Q04: preserved [metric v2](../experiments/emergent_metric_bathtub_v2.py) separately; anchors `Herm2.clock_quotient_is_3D`, `Herm2.emergent_3D_radar_pythagorean`, `positivity_boundary_pins_GR`, proposed Module28 and EchoMetric.misfit. `Round33Round34Controls.variance_convention_changes_fit_score`; same-seed pin ablation reverses the near-mass g00 sign. Need justified weighting, pin dynamics and convergence.
- B-TEST-003-26 Q03/Q12/Q17/Q18/Q21: `Module40.cpt_invol`, `minkowski_inv_CPT`, `o13_four_components_distinct`; canonical `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence`, `Oct.clockConjugate`. `Round33Round34Controls.sign_flips_do_not_select_signature`, `charge_sign_flip_not_dynamical_symmetry`, `rational_boost_on_time_axis` delimit kinematics; physical CPT and group topology/dynamics missing.

[Audit and receipts](../research/notes/2027-01-02-round33-round34-independent-audit.md). Canonical unchanged.

## Round 35–36 independent checks

- B-TEST-003-27 Q01/Q02/Q04/Q12: repaired `Module41.so3_comm_xy`, `so3_casimir_spin_one`, `so3_norm_preserved_z`; canonical `Herm2.clock_quotient_is_3D`, `Herm2.emergent_3D_radar_pythagorean`, `compass_rotation_preserves_pureLink_trace`. `Round35Round36Controls.explicit_rotation_step_increases_norm`: orthogonal derivative does not imply exact discrete conservation; action and physical dynamics missing.
- B-TEST-003-28 Q03/Q04/Q06: `Module42.horizon_lapse_zero`, `redshift_strict_mono`, `characteristic_radii_strict_order`; canonical `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence`, `positivity_boundary_pins_GR`. `Round35Round36Controls.lapse_cross_product_requires_positive_product`, `regular_metric_block_det`, `regular_block_both_sides` distinguish domain assumptions and coordinate lapse from physical metric signature.

[Audit and receipts](../research/notes/2027-01-02-round35-round36-independent-audit.md). Canonical unchanged.

## Round 37–38 independent checks

- B-TEST-003-29 Q02/Q03/Q04: `Module43.causal_antisymm`, `diamond_nested_subset`, `diamond_area_eq_minkowski_sq`; canonical `Herm2.clockShift`, `Herm2.round_trip_nonneg`, `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence`. `Round37Round38Controls.null_interval_contains_three_lattice_events`, `null_grid_not_integer_spacetime_surjective` distinguish count, continuous volume and lattice parity; causal order is imposed.
- B-TEST-003-30 Q02/Q03/Q04/Q09: `Module44.boost_area_scales`, `boost_preserves_future`, `boost_composition`; canonical `Herm2.det_pureLink`, `Herm2.basis_free_null_incidence`, `lieb_robinson_cone_suppression`. `Round37Round38Controls.order_preserved_not_area`, `cleared_boost_non_surjective`, `cleared_boost_inverse_requires_normalization` show invariant cone versus metric/normalized group; physical calibration and dynamics absent.

[Audit and receipts](../research/notes/2027-01-02-round37-round38-independent-audit.md). Canonical unchanged.
