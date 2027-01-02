# Q20 PR #37 proof repair and verification

- Original head 2dcb08b4247e217af5a20fdc3e08569216bcb11b; original Lean blob 101036a71760979b7d0901ac3e344a24bf6235b5. Three unavailable Int.mul_self_nonneg references.
- Repaired Lean blob 82af76789ed9c1420f202a0951b4a65aa9fd657e: private square_nonneg proof by sign cases; all 13 original theorem statements unchanged. Official Lean 4.15.0 Linux 11651562caae returned exit 0; all thirteen #print axioms report only standard axioms (or none); no sorryAx.
- Untouched Python bridge blob 53517ca557c1e2f0aa1e83afa4c90fb9512573a2: 500/500 bound checks, 423 sign-flip checks, witnesses PASS; Monte Carlo completed. No claim that benchmark sources, uncertainties, covariance, common scale, or fit provenance were independently validated.
- Q20 / B-TEST-006-25, B-TEST-006-17; canonical Lean baseline 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa: no canonical family/mass sector; evaluates proposal Module23 signed Koide expression and Module13.lam. Cross-products only represent ratios if denominator is nonzero. Strict sign folding theorem assumes positive signed sum and c<0; all-negative amplitudes do not imply strict reduction. Conditional exact integer bounds are not derivations of physical masses. Numerical witness p=2 is not p=sqrt(5); no CKM or absolute mass prediction. Keep proposed algebra separate from physical estimates.

Reproduce: `lean formal/proposals/2027-01-01/Q20_MassKoideCKMGap.lean` with Lean 4.15.0, and `python experiments/q20_lean_bridge_test.py`. Canonical unchanged.
