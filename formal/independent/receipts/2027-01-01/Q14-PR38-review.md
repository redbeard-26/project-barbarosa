# Independent agent check: Q14, PR #38

January 1, 2027. **PASS** for the exact proposed source, not canonical promotion or a physical derivation. Canonical entry point remains `formal/repaired/2026-12-31/EmergentSpacetime.lean` (baseline `5b30901eb49c58393bc27b7bc5fce63c0a0ddafa`). The [review register](../../../research-map.md) and question dossier describe the relationship; see [PR #38](https://github.com/redbeard-26/project-barbarosa/pull/38) for the exact proposed statements. This is a standalone pure-core proposal outside the canonical build graph.

Reviewed source revision `9f64df99ca88f95b8da5a11327a3c884840904ce`; Lean blob `5c12d00c974eb9f2d5a0180696d7efc4427b1c`, Python bridge blob `bc94e3298466389603068cdddb7a467f7fb7ffa3` (both verified via `git hash-object`). No source proof or test altered. Checked on Ubuntu 24.04 WSL, x86_64 Lean 4.15.0 release commit 11651562caae, Python 3.12.3. Lean was the official pinned release. No Mathlib imports for this standalone file.

Reproduction from a checkout of the source revision:

```sh
lean --version
lean formal/proposals/2027-01-01/Q14_AnomalyLedgerGap.lean
python3 -I experiments/q14_lean_bridge_test.py
```

Lean exit 0, with 8 axiom-print reports, no errors, no `sorryAx`; reported axioms: propext, Classical.choice, Quot.sound (only hypercharge-shift uniqueness; remaining none). Bridge exit 0. ALL Q14 EXACT-RATIONAL & NEGATIVE-CONTROL ASSERTIONS PASSED; fixed-charge sweep Nc=3 only; sterile omission fails B−L.

## Interpretation / independent review

Fixed RCHO table is conditional. The odd-color countermodel ([review](https://github.com/redbeard-26/project-barbarosa/pull/38#issuecomment-8288683884)) excludes universal anomaly-only selection; species neutrality is not physical population neutrality. Mixed Abelian Y²BL and YBL², color²BL, weak²BL are additional checks for gauged B−L; no coupling hierarchy or physical normalization derived.

This records successful compilation and source-test reproduction only. No canonical statement, physical premise, or source score changed.
