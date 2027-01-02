# Independent pull request review — 2027-01-01, afternoon

Reviewed 26 PRs open when the maintainer requested review and appropriate merges. Canonical Lean entry point remains [Modules 1–8](../../formal/repaired/2026-12-31/EmergentSpacetime.lean), source baseline `5b30901eb49c58393bc27b7bc5fce63c0a0ddafa`, with the [full-import receipt](../../formal/independent/receipts/full-import/README.md). No theorem was promoted into that model. See [parallel proposal register](2027-01-01-parallel-proposal-register.md) for source provenance and proposal-to-Lean anchors.

## Merged after independent review

| PR | Scope | Verification and disposition |
|---|---|---|
| [#16](https://github.com/redbeard-26/project-barbarosa/pull/16) | Q01/Q02/Q04 scaling sweep | Source results reviewed; canonical vs proposal links and private source reference corrected, conditional evidence only. No independent sweep rerun. |
| [#40](https://github.com/redbeard-26/project-barbarosa/pull/40) | Q04 lensing finite-size check | Source receipt reviewed; corrects overstatement about convergence; no independent full rerun. |
| [#42](https://github.com/redbeard-26/project-barbarosa/pull/42) | Q01/Q03/Q04 Option D | Source compilation and numerical receipts reviewed; conditional link-twist proposal. No independent full build. |
| [#43](https://github.com/redbeard-26/project-barbarosa/pull/43) | Q01/Q03/Q04 Option E | Source receipts and negative result reviewed; map records nonnegative determinant caveat; resolved concurrent documentation additions. |
| [#44](https://github.com/redbeard-26/project-barbarosa/pull/44) | Q01/Q03/Q04 Option B | Conditional Regge/link-delay proposal; source compilation and second-order failure reviewed; resolved concurrent documentation additions. |
| [#21](https://github.com/redbeard-26/project-barbarosa/pull/21) | Q06 vacuum-energy gap | [Independent kernel and Python receipt](../../formal/independent/receipts/2027-01-01/Q06-PR21-review.md). |
| [#30](https://github.com/redbeard-26/project-barbarosa/pull/30) | Q13 discrete holonomy gap | [Independent kernel and Python receipt](../../formal/independent/receipts/2027-01-01/Q13-PR30-review.md). |
| [#36](https://github.com/redbeard-26/project-barbarosa/pull/36) | Q16 two-loop QCD gap | [Independent kernel and Python receipt](../../formal/independent/receipts/2027-01-01/Q16-PR36-review.md). |
| [#38](https://github.com/redbeard-26/project-barbarosa/pull/38) | Q14 anomaly ledger | [Independent kernel and Python receipt](../../formal/independent/receipts/2027-01-01/Q14-PR38-review.md). |

## Held pending repair

Actual standalone kernel verification on Ubuntu 24.04 WSL x86_64 with official Lean 4.15.0 (release commit 11651562caae) checked all 21 exact question PR source files. Four exit 0 with no sorryAx and standard-only axiom reports, and their Python 3.12.3 bridge reruns exit 0. Seventeen exit 1. Each has an independent review on the exact head; these are compiler diagnostics, not a count of distinct false mathematical claims. No failing source was merged. Reproduction: checkout the exact head below, run `lean formal/proposals/2027-01-01/Q*_...Gap.lean` (select that PR's file). Fix proofs without adding unsupported premises or admitted axioms; recheck interpretation.

| PR | Exact checked head | Diagnostics / first errors |
|---|---|---|
| [#18](https://github.com/redbeard-26/project-barbarosa/pull/18#pullrequestreview-6585816949) | `f9958bae074b82392f564b32206c86df49d78975` | 2; 121:28 expected type must not contain free variables; 269:4 target/index occurs more than once |
| [#19](https://github.com/redbeard-26/project-barbarosa/pull/19#pullrequestreview-6585817009) | `f957216c9ad37d4a5b37e4aca3a4946327db6e8e` | 1; 51:4 omega could not prove goal |
| [#20](https://github.com/redbeard-26/project-barbarosa/pull/20#pullrequestreview-6585817078) | `71cd44f8bcc9495e5cf2e87c69afec0ade94c460` | 3; 96:23, 118:34 unknown `Int.sub_neg_eq_add`; 120:2 omega failed |
| [#22](https://github.com/redbeard-26/project-barbarosa/pull/22#pullrequestreview-6585817137) | `b5f8092307c11af46044d58d48e428b8240b3060` | 10; 101:34,161:10,168:59 omega failed (among others) |
| [#23](https://github.com/redbeard-26/project-barbarosa/pull/23#pullrequestreview-6585817191) | `2e6ea57915a19a600c263945e6752193a68743e5` | 17; 79:2 omega failed; 109:4,111:4 unknown `Int.mul_self_nonneg` |
| [#24](https://github.com/redbeard-26/project-barbarosa/pull/24#pullrequestreview-6585817255) | `11632e497e96f269e78cfd0152f533ef7b1897be` | 1; 114:2 omega failed |
| [#25](https://github.com/redbeard-26/project-barbarosa/pull/25#pullrequestreview-6585817326) | `d8af8b3b3f81ca5d1ccb191b99b095551a569572` | 15; 85:2,95:2,106:4 omega failed (among others) |
| [#26](https://github.com/redbeard-26/project-barbarosa/pull/26#pullrequestreview-6585817395) | `8a26a2dcd3ec61dfec5505d92bb55eb6dc2e2fc7` | 3; 240:6,241:78,244:4 omega failed |
| [#28](https://github.com/redbeard-26/project-barbarosa/pull/28#pullrequestreview-6585817447) | `3e8c7d3eff43772296caef38e92a7bccf328f681` | 13; 126:2,134:2 omega failed; 167:57 unsolved goals |
| [#29](https://github.com/redbeard-26/project-barbarosa/pull/29#pullrequestreview-6585817539) | `a97fe69285c6ccf44369d7572e7b6054000b10fa` | 1; 71:26 unknown `Nat.le_of_mul_le_mul_right` |
| [#31](https://github.com/redbeard-26/project-barbarosa/pull/31#pullrequestreview-6585817609) | `69d91fc8159099a815eca84375af66a93e09da5f` | 10; 138:30 unsolved goals; 181:5 unknown tactic; 180:26 unsolved goals |
| [#32](https://github.com/redbeard-26/project-barbarosa/pull/32#pullrequestreview-6585817665) | `62a87bc4696bfa6d556e90e6d061f2355408cd57` | 2; 221:81 application type mismatch; 235:32 rfl failed |
| [#33](https://github.com/redbeard-26/project-barbarosa/pull/33#pullrequestreview-6585817720) | `e8a31c0892cfcf69441065d128c0d611c0131c11` | 1; 104:2 omega could not prove goal |
| [#34](https://github.com/redbeard-26/project-barbarosa/pull/34#pullrequestreview-6585817779) | `f028e38d5a3b4a2fbe99abdb1f3479d00949250d` | 3; 36:32 rewrite failed; 81:6 omega failed; 82:45 unsolved goals |
| [#35](https://github.com/redbeard-26/project-barbarosa/pull/35#pullrequestreview-6585817830) | `e3623e79e19b45366237eea596e12a6388bb1eaa` | 5; 164:2,168:2,172:2 decide expected closed type |
| [#37](https://github.com/redbeard-26/project-barbarosa/pull/37#pullrequestreview-6585817882) | `2dcb08b4247e217af5a20fdc3e08569216bcb11b` | 3; 121:38,122:38,123:38 unknown `Int.mul_self_nonneg` |
| [#41](https://github.com/redbeard-26/project-barbarosa/pull/41#pullrequestreview-6585817943) | `42556d3d2bbf11ebd6d1be665f857fcbf0e60be4` | 6; 90:2 omega failed; 97:8 rewrite failed; 99:2 omega failed |

## Semantic review notes

- **#18:** `RankedCausalSystem.rank : ClockEvent → Nat` cannot strictly increase over every unrestricted Int clock reading: arbitrarily long negative chains force rank(0) unbounded. Restrict the event domain or use an integer/topological rank; derive transport/entropy rather than imposing rank.
- **#19:** Guarded endpoint algebra useful; require positive denominator and distance-domain conditions when interpreting ratios. Etherington assumptions and cosmological dynamics remain separate.
- **#20:** Discrete unit Gaussian integers are C4, not continuous U(1). Keep relative-phase and mixture construction explicit; no unique outcome.
- **#22:** Triangle inequality violation excludes every metric, not curved geometry. For odd L+alpha integer action can have two minimizers (L=3, alpha=0, x=1,2); require parity/domain or separate two-minimum case.
- **#23:** The conditional Z-linear representation, valid POVM and 3-4-5 witness are worthwhile. Fix algebra/tactic compatibility and retain distinction between assumed effect additivity and derived Born weights.
- **#24:** The universal amplitude-only claim is too strong: path 1-3-4-2 with pinned L+I and source m=(1,2,0,0), phi=(L+I+alpha diag(m))^-1 m gives exterior phi3/phi4=3/4 at alpha=0, 17/20 at alpha=1. Scalar-shape invariance assumes scalar normalization. Restrict to the sampled graph/kernel; assert meaningful gates.
- **#25:** The exact discriminant and isotropic SOS/LHV mixture are good conditional statements independently checked arithmetically; repair polynomial compatibility and verify all propositions rather than claim Gram positivity derives from T.
- **#26:** `option_c_radial_echo_scaled` includes tautological d*vD²=d*vD² instead of the claimed echo relation; integer c²+s²=1 only gives four discrete phases. Derive cocycle rank under explicit completeness assumptions.
- **#28:** Matched expansions are conditional on metric identification and positive physical domain; cannot select unique resummation. Repair proof script and retain PPN limitations.
- **#29:** Provide primary evidence for GRB bound 1e-19 at 100 GeV before empirical claims; coefficient one assumed, above-grain extrapolation invalid as effective expansion. Keep finite bandwidth distinct from exact causal support.
- **#31:** Unit integer quaternions are exactly Q8, with four-element adjoint image, not continuous SU(2)→SO(3). Correct title/scope and wrongStatsPhase description (function always +1), retain spin-statistics gap.
- **#32:** Z3 projection does not prove confinement; area law assumed. Haar test's purported >25% breakdown at beta=6 is actually reported 22.73%, flag false. Reconcile assertion and MC uncertainty.
- **#33:** Cross-multiplied rho=1 is undefined for zero denominator; restrict physical nonzero couplings/masses and neutral allowed VEV. Chiral projector assumes left-handed weak action.
- **#34:** Uniqueness theorem assumes ud=-8q² but no theorem derives it from cubic anomaly/n=0/q≠0; prove that reduction, distinguish overall charge scale and finite known-table kernel.
- **#35:** C3 transitivity assumed; count formula is Dirac mixing, not generic Majorana PMNS or evidence of actual nonzero physical CP. Fin3 open-variable decide needs case splits.
- **#37:** Signed positive-sum hypotheses valid. See existing real-exponent monotonicity review; empirical significance also needs provenance, covariance and scale consistency. Replace unavailable lemma and rerun.
- **#41:** Equilibrium algebra conditional; Boolean Sakharov gate omits separate C condition. CKM dimensionless thermal proxy is not a baryon-yield bound, so do not claim physical falsification by 11.5 orders.

## Follow-up during review

[#46](https://github.com/redbeard-26/project-barbarosa/pull/46) was opened in response to the #43 review and merged after independent statement scrutiny. It corrects the tilt determinant wording and adds `NodeOrientation.tilt_clock_pos_iff` (l≠0, q≠±1 under q≠0) with a source compiler receipt for 14 theorems. Canonical model unchanged. Total maintainer-requested merges in this review: ten; the seventeen originally held question PRs remain pending repair.

**Follow-up (Jan 1 Arizona):** All 17 proof failures listed above have been repaired, independently rechecked, and merged as noncanonical proposals. See [verification report](2027-01-01-question-proof-repairs.md). This historical review is retained.
