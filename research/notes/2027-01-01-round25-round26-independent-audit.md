# Round 25–26 independent audit: acceleration and conservation

2027-01-02 UTC (Jan 1 Arizona). Reconciled all six new Drive artifacts with merged PRs #50 and #51. Source revisions: Round 25 log 2027-01-01T23:13:04.998Z, Module32 23:12:38.464Z, script 23:12:36.920Z; Round 26 log 2027-01-02T00:28:03.479Z, Module33 00:27:41.837Z, script 00:27:38.364Z. Both Drive Lean texts match the repository after BOM/LF/blank-line normalization; raw script blob hashes match. No duplicated imports. All 21 question PRs are already merged; [prior proof-repair audit](2027-01-01-question-proof-repairs.md).

## Reproduction receipt

Official Lean 4.15.0 Linux (11651562caae), pure core. Exact original repository blobs checked before execution:

| Artifact | Blob | Result |
|---|---|---|
| Module32 original | 836b35f2a02efaeca36775b1915261a4e5669a03 | PASS, 6 theorem audits, standard axioms only |
| Module33 original | 3ecc48757d6b352250f214a8bfa87b88214a2c70 | FAIL, line 46 unavailable Int.mul_self_nonneg; line 72 rewrite matches no product; two sorryAx dependencies |
| Module33 repaired | c85603458ec6f469fa1b8e8a082fe3e3e0c5ada1 | PASS, 7 theorem audits, standard axioms only |
| Independent controls | 878c62eb19c6ca9288fb100ece580c3671bdfa5e | PASS, 4 theorem audits, no axioms |
| Module32 Python | c713d009eb06ea71961bb8efe789f88cc7384a53 | PASS, 500/500 |
| Module33 Python | 94981d0cfa7d034d4b0d7761baee763589f91353 | PASS, 500/500 |

Repair adds a private sign-case square-nonnegativity lemma and replaces fragile sequential rewriting by normalization using algebraic identities, then omega. Every theorem statement preserved; original source unchanged. Reproduce with pinned `lean` on Module32, [repaired Module33](../../formal/repaired/2027-01-01/Module33_NoetherConservationAndSymplecticCore.lean) and [controls](../../formal/independent/Round25Round26Controls.lean); run `python experiments/module32_lean_bridge_test.py` and `python experiments/module33_lean_bridge_test.py`.

## B-TEST-006-32 (Q05/Q06), evaluate assumed Friedmann dynamics

Baseline canonical Lean 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa: Herm2.clockShift and Herm2.emergent_3D_radar_pythagorean are kinematic anchors; no expansion dynamics or stress mapping. Module32.accel_positive_iff_w_lt_neg_third, lcdm_accel_iff_omega_lambda_gt_third and z_acc_bracket_planck2018 check conditional algebra with w=p/rho, positive density and denominator, and standard GR acceleration equation, flat dust+Lambda composition, fixed source input matter=.315, Lambda=.685, negligible radiation. The bridge produces q0=-0.5275, z_acc=0.6323; this is a reproduction from supplied numbers, not a separate observational fit or a prediction from T. Same w=-1/4 represented by (-1,4) and (1,-4) yields opposite raw signs; the ratio needs a positive denominator. Including radiation breaks the simplified threshold: S=10, matter=0, radiation=6, Lambda=4, then 3 Lambda>S but matter+2 radiation−2 Lambda=4>0, so the universe decelerates under that equation. Checked controls eos_sign_requires_positive_den, radiation_changes_acceleration_threshold. Next: derive stress and scale dynamics, including radiation and curvature terms, and test redshift-distance/energy residuals before claiming physical explanation.

## B-TEST-002-16 (Q01/Q02/Q04/Q11), evaluate assumed symplectic and energy laws

Canonical anchors Herm2.clockShift, Herm2.round_trip_nonneg, positivity_boundary_pins_GR and compass_rotation_preserves_pureLink_trace; no canonical phase-space flow, Hamiltonian or conserved Noether current. Module33.symplectic_step_det_one and explicit_euler_inflates_area compare prescribed linear maps; det=1 in 2D is equivalent to preservation of the chosen antisymmetric bilinear form, not conservation of Hamiltonian energy. Concrete shear (q,p)→(q+p,p), det=1, maps (0,1) to (1,1), changing oscillator energy from 1/2 to 1. Bridge symplectic Euler energy changes from .5000 to .5237 after 100 steps, while explicit Euler changes to 1.3524 (dt=.1). Symplectic step bounds energy error in this example; no general long-time guarantee for arbitrary nonlinear systems. The integer Pythagorean transform multiplies squared norm by r²: (c,s,r)=(3,4,5), (q,p)=(1,0) yields squared norm 25, not 1. Only after nonzero r normalization does it preserve the norm. A zero radius is allowed by the polynomial identity but cannot define the normalized map. Virial theorems verify consequences of supplied relations, not that an orbit evolves into them, and physical virial equalities are time-averaged under boundedness assumptions. Checked controls area_preservation_not_energy_preservation and unnormalized_rotation_increases_energy.

A priority gate is to obtain a nondegenerate form and admitted evolution from relational T, demonstrate the needed invariance and a conserved Hamiltonian, and distinguish preservation of classical phase-space volume from the Born rule/quantum information. These are conditional checks and counterexamples to stronger interpretations, not discoveries of new physics. Canonical Lean unchanged.
