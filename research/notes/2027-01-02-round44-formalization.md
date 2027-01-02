# Project Barbarosa — Round 44 Formalization Note (2027-01-02)

- **Date:** 2027-01-02
- **Round:** 44
- **Base `main` commit:** `d7a9e3cc59876ff0b6a5f61f958ad359f64eb0d9` (Round 43 / PR #68, Module 47)
- **Branch:** `sync/round44-module48-kallen-decay-2027-01-02`
- **Module:** `ProjectBarbarosa.Module48` (`formal/proposals/2027-01-02/Module48_RelativisticThresholdAndDecayCore.lean`)
- **Bridge Test:** `experiments/module48_lean_bridge_test.py` (`PASS: 500/500 trials verified`)
- **Verdict:** `PARTIAL` (Python bridge test PASS, static Axiom Firewall clean; live Lean 4 kernel check pending at https://live.lean-lang.org/ because no local `lean` binary is installed in the sandbox VM)

## Target Questions
- **Q03:** Lorentz-Invariant Energy–Momentum Balance
- **Q08:** Relativistic Conservation Laws & Threshold Kinematics
- **Q10:** Discrete Two-Body Decay Channels & Phase-Space Boundaries

## Upstream & Drive Reconciliation
- Upstream `main` at `d7a9e3cc59876ff0b6a5f61f958ad359f64eb0d9` contains Round 43 (`Module47`: 1+1D elastic 2→2 scattering & Mandelstam sum identity).
- Open PRs at start of Round 44: none (`[]`).
- External Google Drive `Physics` (`1__3wh5EN6Z1ndvxxXmvG737Ko9ipPbFB`) files uploaded since Round 43: **0 new files**.
- Copies of Round 44 Lean 4 proposal, Python bridge test, and dated Progress Log saved to Google Drive `Physics`.

## Definitions (`Mom2` pure Lean 4 core, zero Mathlib)
- `Mom2 (E p : Int)`
- `addMom`, `subMom`, `massSq`, `dotMom`
- `kallen (x y z : Int) := x*x + y*y + z*z - 2*x*y - 2*x*z - 2*y*z`

## Theorems Drafted (10 total, each with `#print axioms`)
1. `kallen_symm_12` — $\lambda(x, y, z) = \lambda(y, x, z)$
2. `kallen_symm_23` — $\lambda(x, y, z) = \lambda(x, z, y)$
3. `kallen_cyclic` — $\lambda(x, y, z) = \lambda(y, z, x)$
4. `kallen_diff_sq_form` — $\lambda(x, y, z) = (x - y - z)^2 - 4yz$
5. `kallen_threshold_zero_sum` — $\lambda((m_1 + m_2)^2, m_1^2, m_2^2) = 0$
6. `kallen_threshold_zero_diff` — $\lambda((m_1 - m_2)^2, m_1^2, m_2^2) = 0$
7. `kallen_equal_mass` — $\lambda(s, m^2, m^2) = s(s - 4m^2)$
8. `decay_dot_identity` — $2(k_1 \cdot k_2) = M^2 - m_1^2 - m_2^2$
9. `decay_kallen_eq_4_gram` — $\lambda(M^2, m_1^2, m_2^2) = 4((k_1 \cdot k_2)^2 - m_1^2 m_2^2)$
10. `kallen_eq_4s_cm_p2` — in center-of-mass frame ($k_1.p + k_2.p = 0$), $\lambda(M^2, m_1^2, m_2^2) = 4 M^2 k_1.p^2$

## Verification Summary
- Static Axiom Firewall grep (`sorry|admit|axiom`): clean (header comment line 3 only).
- `experiments/module48_lean_bridge_test.py`: `PASS: Module 48 bridge test (500/500 trials verified)`.
- Live Lean 4 kernel check: **pending** at https://live.lean-lang.org/.
