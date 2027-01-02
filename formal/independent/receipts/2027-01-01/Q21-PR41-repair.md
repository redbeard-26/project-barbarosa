# Q21 PR #41 independent proof repair

Original head: 42556d3d2bbf11ebd6d1be665f857fcbf0e60be4. Pinned Lean 4.15.0 (11651562caae). Compiler exit 0 with 15 theorem axiom audits: only propext and Quot.sound where needed; no sorryAx. Reviewed Python bridge exit 0. Theorem statements and assumptions unchanged. Noncanonical proposal only; baseline 5b30901eb49c58393bc27b7bc5fce63c0a0ddafa.

Q21/B-006: reduce record projections, normalize products and factor the chemical equilibrium relation exactly. Bridge checks 8 Boolean states, 500 sphaleron trials and 24 chemical-equilibrium pairs. CKM proxy ~1.932e-21 vs observed asymmetry 6.10e-10 is a numerical comparison, NOT a dynamical yield bound; Python output labels corrected accordingly. Assumptions include equilibrium Yukawa, sphaleron and hypercharge relations; no canonical baryogenesis dynamics, out-of-equilibrium rates or CP source derived.

Artifact hashes:
- experiments/q21_lean_bridge_test.py: d466a39a5192e07547a9f34dab8c84f14f4a27a7
- formal/proposals/2027-01-01/Q21_BaryogenesisGap.lean: f4880beca7e8f8e7aaa371dd0d92344de67e13fa

Reproduce from PR checkout: `lean formal/proposals/2027-01-01/Q21_BaryogenesisGap.lean` and `python experiments/q21_lean_bridge_test.py`.
