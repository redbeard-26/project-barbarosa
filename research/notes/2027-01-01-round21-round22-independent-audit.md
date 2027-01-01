# Independent Round 21–22 verification and controls

**Status:** The original proposals were merged in #39 and #45 before kernel verification. This cycle checked the original files, repaired proof scripts in separate dated copies, reran the source Python bridges, and added exact negative controls. **None is a canonical model amendment.** Canonical anchor: [Modules 1–8](../../formal/repaired/2026-12-31/EmergentSpacetime.lean), baseline `5b30901eb49c58393bc27b7bc5fce63c0a0ddafa`.

## Drive / GitHub reconciliation

- R21 source log 2027-01-01T19:09:12.730Z; Module28 2027-01-01T19:08:16.548Z.
- R22 source log 2027-01-01T20:07:01.585Z; Module29 2027-01-01T20:06:33.093Z.
- Q21 Lean and Python sources modified 2027-01-01T19:46:53.247Z and 19:46:51.352Z match [PR #41](https://github.com/redbeard-26/project-barbarosa/pull/41) (Lean normalized BOM/blank/line-ending comparison; exact script blob hash 517e59a41faa54254c7d850989c9f903fa776dcf). Q21 dossier source revision 2027-01-01T19:47:50.958Z; no duplication of pending PR, which has six compiler errors at reviewed head. Conditional chemical-equilibrium identity is not a yield prediction.
- Module28 and 29 Lean normalized text agrees with their main source files. Both exact Drive script blobs match main: module28 fbb481aed330be7d5a019a1f7f01dcba783edbeb (2989 bytes), module29 9e3907d3413981a01fc9c5a2ff302e94cee5a7da (1981 bytes).
- [PR #47](https://github.com/redbeard-26/project-barbarosa/pull/47) merged after independent statement and code review; SVD normalization is thresholded rather than strictly unitary, and masks attenuate. Conditional numerical evidence retained, no new full Mathlib/lensing rerun. None of the 17 previously failing question PRs was modified or merged.

## Reproducible kernel and bridge checks

Official Lean 4.15.0 x86_64 Linux release commit `11651562caae`; Python 3.12.16, Linux cloud environment. Both original source files were fetched at main `893d90001c813d56128974385d93e01bf2e4ec78`, and their Git blob hashes checked.

| File | Original result | Repaired result |
|---|---|---|
| [Module28](../../formal/proposals/2027-01-01/Module28_ManifoldWindowBathtubAndWLSBoundsCore.lean) blob 2be9b97ba63747315d258024182a2327a42da4bc | exit 1, parser errors from reserved token `macro` and missing declarations | [repaired](../../formal/repaired/2027-01-01/Module28_ManifoldWindowBathtubAndWLSBoundsCore.lean) blob 7fed419987ccec89bdcc74a2fce57fa4387d3813, exit 0; 8 axiom reports, standard only (propext/Quot.sound/Classical.choice or subset/none) |
| [Module29](../../formal/proposals/2027-01-01/Module29_HorizonAreaLawAndLandauerCore.lean) blob e9a4b50963994f67713f158858ec3ecf3e095a00 | exit 1, `merger_area_allowed_iff` omega fails on multiplication grouping; sorryAx in failed declaration | [repaired](../../formal/repaired/2027-01-01/Module29_HorizonAreaLawAndLandauerCore.lean) blob 732a4b8cb94a0a92581e54d27c7c4aebcdd23ab1, exit 0; 7 axiom reports standard only |
| [Controls](../../formal/independent/Round21Round22Controls.lean), blob b9c3a5aab9591045c326f365ad6449c980abcf71 | new | exit 0; three reports, no axioms |

Module28 repairs rename a reserved binder, prove square nonnegativity using core integer lemmas and normalize multiplication associativity; the original algebraic statements are retained up to binder renaming. Module29 repair rewrites associativity before omega with no changed statement. Clarified explanatory comments. Original source preserved. New mathematical controls are separately recorded below. No `sorryAx` in the repaired/controls outputs.

Commands from root (with Lean 4.15.0 on PATH):
```sh
lean formal/proposals/2027-01-01/Module28_ManifoldWindowBathtubAndWLSBoundsCore.lean
lean formal/proposals/2027-01-01/Module29_HorizonAreaLawAndLandauerCore.lean
lean formal/repaired/2027-01-01/Module28_ManifoldWindowBathtubAndWLSBoundsCore.lean
lean formal/repaired/2027-01-01/Module29_HorizonAreaLawAndLandauerCore.lean
lean formal/independent/Round21Round22Controls.lean
python3 -I experiments/module28_lean_bridge_test.py
python3 -I experiments/module29_lean_bridge_test.py
```

First two expected to fail at the checked originals; next three and both Python bridges exit 0. Python 500/500 each; Module28 hard-coded source rises +0.0674, +0.0645 and six negative ratios; Module29 29.29% conditional ceiling and 1.80 area proxy arithmetic. No new physical simulation or independent empirical data lookup occurred.

## B-TEST-003-20 (Q01/Q02/Q04): AM-GM equality does not fix the optimal window

**Lean anchor:** draft Module28 `bathtub_amgm_bound`, `bathtub_amgm_eq_iff`, `macro_rise_iff_curvature_beats_variance`, `saturation_freezes_variance_floor`; canonical `Herm2.clock_quotient_is_3D` and `Herm2.emergent_3D_radar_pythagorean`; best-fit metric proposal `EchoMetric.misfit`. The AM-GM inequality is correct but equality minimizes the sum only for fixed product, not two changing terms.

Exact integer counterexample: a smaller window has (micro,macro)=(4,1), total 5; a larger window has (3,3), total 6. Micro decreases, macro increases, and AM-GM equality occurs at the larger window, yet it is not a minimum. Machine-checked `Round21Round22Controls.amgm_equality_not_window_minimum`. For the proposed continuum shape E(ell)=epsilon/ell+K ell² with epsilon,K>0, derivative zero iff ell³=epsilon/(2K), giving micro=2 macro; equality would instead choose ell³=epsilon/K. Example epsilon=8, K=1: E(2)=8 but E(3/2)=91/12<8. Thus the source interpretation needs derivative or finite-difference balance, not equality. Numerically varying weights, correlations and sample subsets may change error even at fixed count; the saturation theorem only freezes a prescribed inverse-count term. The Gate4 opposite-sign rejection is a conditional check for a fixed sign/coordinate convention and nonzero denominator, not rejection of GR itself. 

## B-TEST-006-31 (Q07/Q08): area counting / merger assumptions

**Lean anchor:** Module29 `bh_merger_area_strictly_increases`, `merger_area_allowed_iff`, `holographic_crossover_at_six`, `holographic_bulk_exceeds_boundary`; canonical `conserved_single_quantum_antibunching` and clock geometry only, **no black-hole area, entropy or lattice boundary observable exists**. For a cubic array of L³ distinct lattice sites with L≥2, boundary sites count L³−(L−2)³=6L²−12L+8, not 6L² face-incidences. At L=3, 26 boundary sites vs 27 bulk, whereas face count 54; at L=6 the shell has 152 vs 216, not equality. The 6L² crossover is correct for counting faces (or face-area units), not a universal information bound. `Round21Round22Controls.count_conventions_differ` verifies the exact witnesses. Need physical definition of channel capacity, placement/units and independently derived entropy bound to relate it to fundamental physics.

The merger inequality assumes Schwarzschild A∝M² and area nondecrease; (m₁+m₂)²>m₁²+m₂² only describes zero radiation. For equal masses the adopted area inequality implies retained fraction ≥1/√2 with q>0 and 0≤p≤q; the cross-multiplied predicate alone accepts p=q=0, not a valid fraction (`area_inequality_allows_zero_denominator`). The source GW150914 numbers 36,29,62 used as Schwarzschild mass proxies yield 3844/(1296+841)=1.7988, but final spin changes the Kerr area; no measurement or exact observational area comparison claimed. The non-radiating arithmetic and conditional ceiling survive, not the area theorem or Landauer derivation from T.

Next: formalize the actual measured observables and dynamics separately; repaired proposals and exact controls do not enter the canonical model without independent review.
