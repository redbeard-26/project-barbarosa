# Round 16–17: family-sector and mass-observable audit

**Status:** proposals, conditional arithmetic and counterexamples. Canonical reference remains [Modules 1–8](../../formal/repaired/2026-12-31/EmergentSpacetime.lean), baseline `5b30901eb49c58393bc27b7bc5fce63c0a0ddafa`; see [research map](../../formal/research-map.md). No family, Yukawa or physical mass observable exists in that reference. The pure-core draft coverage of Q01–Q21 is a source milestone, not machine-checked coverage or physical solutions.

## Source provenance

- Round 16 progress log, modified 2027-01-01T13:04:27.831Z; [Module 22](../../formal/proposals/2027-01-01/Module22_ThreeGenerationC3AndV16LedgerCore.lean), modified 2027-01-01T13:03:23.695Z; [Python bridge](../../experiments/module22_lean_bridge_test.py), 4959 bytes, modified 2027-01-01T13:03:22.334Z.
- Round 17 progress log, modified 2027-01-01T14:25:49.267Z; [Module 23](../../formal/proposals/2027-01-01/Module23_UnifiedColorFamilyAndKoideCore.lean), modified 2027-01-01T14:25:15.148Z; [Python bridge](../../experiments/module23_lean_bridge_test.py), 3817 bytes, modified 2027-01-01T14:25:13.617Z.
- Q19 source revision 2027-01-01T14:26:17.115Z; Q20 source revision 2027-01-01T14:26:06.139Z. Lean Docs exports normalized LF/BOM; Python files transferred unchanged, byte counts checked. Both sources report 500-trial checks; Round 17 reports max error 1.332e-15. Neither full bridge nor Lean kernel compilation was independently run here.

## B-TEST-006-25 — Q20: signed harmonic invariant versus physical mass ratio

**Lean linkage:** evaluate proposed `ProjectBarbarosa.Module22.v16_down_lepton_ratio_eq_pd_sq`, `ProjectBarbarosa.Module23.koide_denom_sum_six`, `koide_numer_sum_sq`, `generalizedKoideQ`, `v16_koide_Q_strict_ordering`, and precursor `Module13.lam`. The missing canonical structure is a real-valued family mass operator with positivity, powers and measurable mass spectrum.

For z_k=1+rho cos(2 pi k/3-delta), sum z=3 and sum z²=3+3 rho²/2. Hence the **signed-amplitude** ratio sum z²/(sum z)²=(2+rho²)/6; arithmetic agrees with all four rational values. But the v16 masses are M |z_k|^(2p). The physical positive-root Koide diagnostic is Q_mass=sum |z_k|^(2p)/(sum |z_k|^p)^2. The source bridge for Module23 never applies the absolute value or sector exponent; its tests cannot establish the stronger mass statement. Module22 checks the lepton mass diagnostic at the designated phase only, where all three z are positive and p=1.

Exact counterexample: lepton rho=sqrt(2), p=1, delta=pi. Then z=(1-sqrt(2),1+sqrt(2)/2,1+sqrt(2)/2), sum z²=6, sum |z|=1+2sqrt(2). Q_signed=2/3 but Q_mass=6/(1+2sqrt(2))²≈0.4093647858. An integer witness within Module23's arithmetic premises is u=(-2,1,1), r=2, a=(-2,4,4); signed ratio=1, positive-root ratio=36/100=9/25.

Independent direct evaluation in JS using the v16 source parameters and delta=2/9:

| Sector | Signed ratio | Q_mass |
|---|---:|---:|
| e | 0.666666667 | 0.666666667 |
| d | 0.807017544 | 0.747134050 |
| u | 0.590476190 | 0.887715909 |
| nu | 0.833333333 | 0.541677585 |

The physical ordering is nu<e<d<u, not u<e<d<nu. This is a correction to the interpretation, not a counterexample to the signed polynomial identity or the lepton fit at the selected phase. No experimental mass data are needed for this internal consistency check. Failure criterion: if treating Module23 values as positive-root mass diagnostics for all sectors or all phases, this explicit evaluation disagrees. Next formal step: define signed harmonic ratio and physical positive-root ratio separately; prove equality for p=1 and nonnegative z, and formalize the exact negative-amplitude witness. Retain phase/exponent selection gaps (B-TEST-006-21).

## B-TEST-006-26 — Q19/Q15: discrete commuting shifts versus continuous gauge independence

**Lean linkage:** proposed `ProjectBarbarosa.Module22.circulant_shift_order_three`, `ProjectBarbarosa.Module23.ColorFamilyState`, `color_family_commute`, `composite_actions_order_three`; canonical `Oct.projCJ`, `Oct.perpCJ` only provide clock-plane kinematics. The independent factors are chosen in the product definition; commutation and preservation of a zero triple follow. A fixed state need not have period three: (1,1,1) is explicitly fixed. Nor is an invariant vector under one C3 generator an SU(3) singlet.

Take the color permutation S and normalized uniform vector v=(1,1,1)/sqrt(3). The rank-one projector P=vv† commutes with S. The operator P on color tensor identity on family commutes with both discrete shifts. However U=diag(i,-i,1) is in SU(3) and Uv=(i,-i,1)/sqrt(3) is not proportional to v. Thus UPU†≠P. A discrete commutation check is insufficient for the continuous group; it also cannot exclude further family multiplicities. This witness uses ordinary 3-dimensional complex representations, not an embedding in T. Next step: formalize faithful actions on an actual shared representation, all Lie-algebra generators and invariants of admissible interaction terms, then independently test generation selection. A colorless lepton needs a genuine trivial color representation, not merely a stored zero triple. Q14 parity identity in Module22 assumes c=-c (so c=0); no physical neutrality derivation.

Both controls are conditional exact reasoning plus explicitly labeled JS evaluations. The original Lean drafts and source tests are preserved, not silently altered. No canonical promotion.
