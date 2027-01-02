# Independent repair of the remaining 17 question proposal PRs

2027-01-02 UTC (Jan 1 Arizona). Maintainer request: fix the Lean proof errors. All 17 previously held PRs were repaired, verified on official pinned Lean 4.15.0 Linux (11651562caae), reviewed and merged as noncanonical proposals. Independent repair runs and a separate maintainer rerun of each exact corrected Lean file succeeded: **240 printed theorem axiom audits, no sorryAx, no custom axioms**. All 17 corresponding Python bridge scripts passed. The original failing heads remain in Git history. The latest main tree at `56b0a26bbc2d1c47fe318ef297fdf6ca1cf87240` was verified to contain every repaired Lean, bridge and receipt blob; all 17 PRs were confirmed merged and zero PRs were open at the check. The canonical working model file remained byte-identical to the pre-repair main tree (blob 0b1daae437bc550bd993d8dd0809ad18636d5fbd).

| Question | PR | Corrected head | Lean audits | Verification |
|---|---|---|---:|---|
| Q01 | [#26](https://github.com/redbeard-26/project-barbarosa/pull/26) | `9ffb088a4b714f169b1215fb5ac88ca977c13157` | 12 | [receipt](../../formal/independent/receipts/2027-01-01/Q01-PR26-repair.md) |
| Q02 | [#18](https://github.com/redbeard-26/project-barbarosa/pull/18) | `80104b6704cc4afbecbf7af45e0b17e9f1ae8be6` | 14 | [receipt](../../formal/independent/receipts/2027-01-01/Q02-PR18-repair.md) |
| Q03 | [#22](https://github.com/redbeard-26/project-barbarosa/pull/22) | `013c45bbb2adc983b474327fa0159bcced11b8bb` | 11 | [receipt](../../formal/independent/receipts/2027-01-01/Q03-PR22-repair.md) |
| Q04 | [#28](https://github.com/redbeard-26/project-barbarosa/pull/28) | `8c82dbee415a65b0f41ea22565f171b7cd02e092` | 14 | [receipt](../../formal/independent/receipts/2027-01-01/Q04-PR28-repair.md) |
| Q05 | [#19](https://github.com/redbeard-26/project-barbarosa/pull/19) | `34b9044e7e054c69b6dbfe65956c8693ac319051` | 9 | [receipt](../../formal/independent/receipts/2027-01-01/Q05-PR19-repair.md) |
| Q07 | [#24](https://github.com/redbeard-26/project-barbarosa/pull/24) | `377be80a1fa984743f3f9c632b12e22e949a0b7f` | 15 | [receipt](../../formal/independent/receipts/2027-01-01/Q07-PR24-repair.md) |
| Q08 | [#25](https://github.com/redbeard-26/project-barbarosa/pull/25) | `8c077814c416c0727f56ba24acae559682cf8ff8` | 12 | [receipt](../../formal/independent/receipts/2027-01-01/Q08-PR25-proof-repair.md) |
| Q09 | [#29](https://github.com/redbeard-26/project-barbarosa/pull/29) | `89017f8e51ed2f362acf26f5537effe4dd24c960` | 10 | [receipt](../../formal/independent/receipts/2027-01-01/Q09-PR29-repair.md) |
| Q10 | [#23](https://github.com/redbeard-26/project-barbarosa/pull/23) | `c07a22937ecc733469b33b5791c8ae1ee53dc4ec` | 13 | [receipt](../../formal/independent/receipts/2027-01-01/Q10-PR23-proof-repair.md) |
| Q11 | [#20](https://github.com/redbeard-26/project-barbarosa/pull/20) | `12c8177717d58363295743b7ccb56f4a038594d2` | 15 | [receipt](../../formal/independent/receipts/2027-01-01/Q11-PR20-repair.md) |
| Q12 | [#31](https://github.com/redbeard-26/project-barbarosa/pull/31) | `f45c1df09c7f53bb335bc0c3e3a119bd3f08c909` | 24 | [receipt](../../formal/independent/receipts/2027-01-01/Q12-PR31-repair.md) |
| Q15 | [#32](https://github.com/redbeard-26/project-barbarosa/pull/32) | `f6ae54eca5839c0babd5ed582bd7f287caade771` | 16 | [receipt](../../formal/independent/receipts/2027-01-01/Q15-PR32-repair.md) |
| Q17 | [#33](https://github.com/redbeard-26/project-barbarosa/pull/33) | `e064c3debfb319c18fc91bd64ab77048b4deb357` | 19 | [receipt](../../formal/independent/receipts/2027-01-01/Q17-PR33-repair.md) |
| Q18 | [#34](https://github.com/redbeard-26/project-barbarosa/pull/34) | `84274d345d38c386150313c3514cc7224a66f450` | 13 | [receipt](../../formal/independent/receipts/2027-01-01/Q18-PR34-repair.md) |
| Q19 | [#35](https://github.com/redbeard-26/project-barbarosa/pull/35) | `e1dd8ee5876cf36b0fc114476fa3437872cf373e` | 15 | [receipt](../../formal/independent/receipts/2027-01-01/Q19-PR35-repair.md) |
| Q20 | [#37](https://github.com/redbeard-26/project-barbarosa/pull/37) | `5ddb0d69c4082dbba8a46924da32d2eec95f910e` | 13 | [receipt](../../formal/independent/receipts/2027-01-01/Q20-PR37-repair.md) |
| Q21 | [#41](https://github.com/redbeard-26/project-barbarosa/pull/41) | `275162ad830961752bae1563f775d147cceeb4f0` | 15 | [receipt](../../formal/independent/receipts/2027-01-01/Q21-PR41-repair.md) |

## Changes in mathematical content

Most changes replace unavailable core lemmas, normalize polynomial expressions, make induction/data projections explicit, or use finite arithmetic rather than decide on free variables. No admitted proofs, custom axioms or silent removal of failed theorems.

- Q02: integer rather than natural-number causal rank and entropy potential prevents a vacuous universal strict-monotonicity premise on unbounded integer clock readings. The acyclicity claim is conditional on an increasing rank; no physical entropy arrow derived.
- Q03: added checked odd-midpoint tie; triangle inequality violation excludes any metric, not only flat geometry.
- Q15: original Python threshold claim (>25% relative breakdown) was not met; observed 22.73% is recorded. Q12 finite integer quaternion result and Q11 finite Gaussian-unit phase result must not be interpreted as continuous gauge-group proofs.
- Q21: corrected CKM proxy-versus-yield terminology in source and bridge. Source benchmark inputs and the chemical-equilibrium assumptions do not provide a baryogenesis mechanism.
- Further caveats and precise Lean anchors/gaps are recorded in the individual receipts. Source-reported numerical inputs remain distinct from verified algebra.

Together with Q06/Q13/Q14/Q16, which were independently checked and merged earlier, all 21 question-specific proposal PRs have now been merged. This is progress in formalization and testability, not a claim that any of the twenty-one physical questions has been solved. The canonical Lean model was unchanged.
