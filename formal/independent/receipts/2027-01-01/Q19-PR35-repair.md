# Q19 PR #35 independent proof repair

Original head: e3623e79e19b45366237eea596e12a6388bb1eaa. Pinned Lean 4.15.0 (11651562caae). Compiler exit 0 with 15 theorem axiom audits: only propext and Quot.sound where needed; no sorryAx. Reviewed Python bridge exit 0. Theorem statements and assumptions unchanged. Noncanonical proposal only; baseline 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa.

Q19/B-006: Fin 3 proofs now use Fin.ext and finite modular arithmetic via omega; typed Nat.le_refl resolves the arithmetic metavariable. Conditional count result requires transitive C3 orbit and Dirac-type phase parameter existence (not observed CP violation); May allow higher generations without transitivity. Majorana phases not counted. No canonical family action or derivation of number of generations from primitive T exists.

Artifact hashes:
- formal/proposals/2027-01-01/Q19_ThreeGenerationsGap.lean: 1736f7665482356532de347bd8c2cc73dfd75286

Reproduce from PR checkout: `lean formal/proposals/2027-01-01/Q19_ThreeGenerationsGap.lean` and `python experiments/q19_lean_bridge_test.py`.
