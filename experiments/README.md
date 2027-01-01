# Computational experiments

This directory contains candidate reproducible models, tests, parameters and outputs. See the [21-question index](../research/questions/README.md) and [indirect-curvature benchmark](indirect_curvature_falsification.py), with [replication notes](indirect_curvature_simulation_notes.md). The new [distance/curvature source notes](../research/notes/2026-12-29-distance-curvature.md) and [EM/gravity source report](../research/notes/2026-12-29-em-gravity.md) carry reported results, not independently verified run receipts.

- [EM/gravity ratio test](em_gravity_ratio_test.py) (source modified 2026-12-30 06:22:29 UTC, 10,808 bytes).
- [Unified Rayleigh EM/gravity test](rayleigh_unified_em_gravity_test.py) (source modified 2026-12-30 16:50:06 UTC, 10,002 bytes).
- [Static review and replication gates](../research/notes/2026-12-30-mass-spacetime-bridge.md). Both scripts assume a Euclidean Pauli-coordinate generator; the latter calibrates one reference pair. These are source artifacts, not independently validated results.

- [Octonion confinement/frustration test](octonion_confinement_frustration_test.py) (source modified 2026-12-30 20:17:23 UTC, 15,077 bytes).
- [RCHO Standard Model clock audit](rcho_standard_model_clock_audit.py) (source modified 2026-12-30 20:17:28 UTC, 24,643 bytes).
- [Gauge audit and replication gates](../research/notes/2026-12-30-gauge-clock-audit.md). The two scripts are imported unchanged, not independently executed; the report distinguishes the direct phase average, coherent vs intensity readout, representation premises, and integer charge-sum arithmetic.

- [Cosmic expansion falsification](cosmic_expansion_falsification.py) (source modified 2026-12-31 00:11:03 UTC, 14,105 bytes).
- [Dynamical expansion feedback](dynamical_expansion_feedback_test.py) (source modified 2026-12-31 00:11:05 UTC, 14,248 bytes).
- [Cosmology audit](../research/notes/2026-12-31-cosmology-benchmarks.md) identifies imposed scale histories, boundary-dependent spectral floor and exact critical-load/neutrality identities; neither suite independently executed.

- [Bell, Tsirelson and Lieb–Robinson test](bell_tsirelson_lieb_robinson_test.py) (source modified 2026-12-31 17:01:17 UTC, 12,390 bytes).
- [Wave collapse, Born exponent and decoherence test](wave_collapse_born_decoherence_test.py) (source modified 2026-12-31 18:38:30 UTC, 16,399 bytes).
- [Quantum foundations static audit and exact checks](../research/notes/2026-12-31-quantum-foundations-benchmarks.md) (full suites unrun).

- [RCHO Dirac/Yukawa mass bridge audit](rcho_dirac_yukawa_mass_bridge_audit.py) (source modified 2026-12-31 19:30:36 UTC, 23,111 bytes).
- [Dirac/Yukawa static audit and exact small checks](../research/notes/2026-12-31-dirac-yukawa-bridge-audit.md) (full matrix suite unrun; conditional mass and carrier arithmetic checked).
- [Independent controls](independent_controls_2026_12_31.py) and [saved output](results/2026-12-31/) for all ten source scripts. [Findings](../research/notes/2026-12-31-independent-replication.md). This supersedes the "not independently executed" remarks above; physical applicability is still open.

- [Network gravity tests](network_gravity/README.md) (B-TEST-004-10 to 004-14): light-delay refinement, clustering, link counts, settled networks and shared clock rates. See the [results and limits](../research/notes/2026-12-31-network-first-gravity.md).

Start with exact or small matrix examples (PSD counterexample, Schur complement, circular convolution, three-node resolvent). For each experiment report its claim ID, hypothesis, baseline, failure criterion, environment and dependency versions, command, units, seed if relevant, numerical tolerance, raw or reproducible outputs, and what the result does not demonstrate.

Record negative outcomes. Do not tune away counterexamples or infer physical agreement merely from a visually appealing plot.

- [Module 9 Python bridge](module9_lean_bridge_test.py), 4,257 bytes, source 2027-01-01T00:27:39.710Z; [Q21 Sakharov parameter audit](q21_sakharov_baryogenesis_audit.py), 11,349 bytes, source 2026-12-31T23:05:00.436Z. Both unchanged, static review only, full runs pending. [Round 2–3 formal linkage, counterexamples and gates](../research/notes/2027-01-01-round2-round3-formalization.md).

- [Module 10 bridge](module10_lean_bridge_test.py), source 2027-01-01T01:11:31.598Z, 2,936 bytes; [Module 11 bridge](module11_lean_bridge_test.py), source 2027-01-01T02:25:57.081Z, 4,873 bytes; unchanged source, static review only. [Round 4–5 audit](../research/notes/2027-01-01-round4-round5-formalization.md) includes independent integer controls.
- B-TEST-005-05 (Q09): [half-line crossing-flag control](halfline_crossing_flag_control.js), run in JavaScript V8 with fixed RK4 step ≤ .04/N and no external dependencies; reproduce with `node experiments/halfline_crossing_flag_control.js` and compare [results](results/2027-01-01/halfline-crossing-flag.json). A conditional detector channel, not derived geometry.

## Round 6–7 bridge scripts (source-reported)

- [`module12_lean_bridge_test.py`](module12_lean_bridge_test.py) — B-TEST-006-14, Q14/Q16/Q20; tests draft Module12 algebra, source reports 500 randomized trials; does not derive response weights or p.
- [`module13_lean_bridge_test.py`](module13_lean_bridge_test.py) — B-TEST-006-15, Q19/Q20/Q13; tests draft Module13 identities and ledger, source reports 500 trials and exact rational tests; both correct and incorrect phase conventions pass telescoping test.

Full scripts not independently rerun this cycle. [Formal linkage and counterexamples](../research/notes/2027-01-01-round6-round7-formalization.md).

## Round 8–9 bridge scripts

- [`module14_lean_bridge_test.py`](module14_lean_bridge_test.py): B-TEST-006-16 Q15/Q16, source 500 trials; exact basis controls independently checked, script prints residuals without asserting most gates.
- [`module15_lean_bridge_test.py`](module15_lean_bridge_test.py): B-TEST-004-15 Q04/Q07, source 500 trials; algebraic null and linear-response checks, not physical curvature or universal dark matter exclusion; some reported residuals not asserted.

[Source status and independent controls](../research/notes/2027-01-01-round8-round9-formalization.md). Full Python suites not independently rerun.

## Round 10–11 bridge scripts

- [Module 16 bridge](module16_lean_bridge_test.py): B-TEST-005-06, B-TEST-006-19, 500 source-reported trials; flags printed not all asserted; envelope and alternative grain functional need physical derivation.
- [Module 17 bridge](module17_lean_bridge_test.py): B-TEST-003-14, 500 source-reported trials; conditional private-clock and distance fixtures; Docs extraction normalized LF/BOM.

[Independent algebraic controls](../research/notes/2027-01-01-round10-round11-formalization.md). Full suites not independently rerun.

## Round 12–13 bridge scripts

- [Module 18 bridge](module18_lean_bridge_test.py): B-TEST-002-14 Q08/Q10/Q11; source 500 trials and 16 assignments; checks partial core identities, not physical derivation.
- [Module 19 bridge](module19_lean_bridge_test.py): B-TEST-003-15 Q05/Q06; source 500 exact trials; assumes scale and endpoint ratios. Docs extraction normalized BOM/LF; full scripts not independently rerun.

[Audit and controls](../research/notes/2027-01-01-round12-round13-formalization.md).

## Round 14–15 bridge scripts

- [Module 20 bridge](module20_lean_bridge_test.py): B-TEST-006-23 Q13/Q18/Q17, source 500 trials and exact charge-table checks; missing signed triality/cubic index.
- [Module 21 bridge](module21_lean_bridge_test.py): B-TEST-006-24/B-TEST-003-16 Q21/Q12, source 500 trials and rational factors; conditional CP scalar and integer spinor identities.

[Independent audit](../research/notes/2027-01-01-round14-round15-formalization.md); full suites not independently rerun, BOM/LF normalized from Docs.

## Round 16–17 bridge scripts

- [Module 22 bridge](module22_lean_bridge_test.py), 4959 bytes; B-TEST-006-25/26, Q19/Q20/Q14; source reports 500 trials and rational arithmetic plus fixed-phase mass check.
- [Module 23 bridge](module23_lean_bridge_test.py), 3817 bytes; source reports 500 trials. Tests signed amplitudes, not mass-derived positive roots for general p and phase.

[Independent controls](../research/notes/2027-01-01-round16-round17-formalization.md); source scripts not rerun, exact and numerical checks independently evaluated.

## Network twist tests

- [network_twist](network_twist/README.md): B-TEST-003-17/18, B-TEST-004-16/17, B-TEST-006-27. Toy tests of mass as twist on 2x2 matrix links, spread of internal dimensions, and nested groups. Notes: [network-first model](../research/notes/2026-12-31-network-first-twist.md), [grid comparison with GR](../research/notes/2026-12-31-twist-gravity-grid.md), [nested groups](../research/notes/2026-12-31-nested-groups.md). Not independently reviewed.

## Region metric check

- [emergent_space](emergent_space/README.md): B-TEST-003-19. Recovers a known curved metric from noisy link delays and clock ticks, and shows the scales where the definition breaks down. [Note](../research/notes/2027-01-01-emergent-space-definition.md). Not independently reviewed.

## Round 18–19 bridge scripts

- [Module24 bridge](module24_lean_bridge_test.py), 3328 bytes, B-TEST-006-28: source reports 500 trials with supplied Jarlskog angles and closed triples. No derivation of CKM or baryon abundance.
- [Module25 bridge](module25_lean_bridge_test.py), 2448 bytes, B-TEST-006-29: source reports 500 trials. On-shell rho check is definitional, no independent charged-mass derivation or RG solution.

[Independent audit](../research/notes/2027-01-01-round18-round19-formalization.md); source scripts not rerun.

## States in internal dimensions

- [internal_dimensions](internal_dimensions/README.md): B-TEST-004-18 to 004-22. Compares ways a network can hold curvature, and tests nodes whose states circle in internal dimensions. [Note](../research/notes/2027-01-01-option-c-internal-dimensions.md). Not independently reviewed.

## Twist carried by frame changes

- [link_twist](link_twist/README.md): B-TEST-004-40 and 004-41. Solves twist = k x energy on random networks without a grid, and applies the rule to states that circle. [Note](../research/notes/2027-01-01-option-d-link-twist.md). Not independently reviewed.

## Node orientations

- [node_orientation](node_orientation/README.md): B-TEST-004-50 to 004-52. Tests whether comparing node orientations can give curvature around a mass. Negative result. [Note](../research/notes/2027-01-01-option-e-node-orientation.md). Not independently reviewed.

## Link delays

- [link_delay](link_delay/README.md): B-TEST-004-30 to 004-33. Each link has its own delay, set by general relativity's equation written for links. Tests clock slowing and curvature around a mass on even and clumped networks. [Note](../research/notes/2027-01-01-option-b-link-delays.md). Not independently reviewed.
