# Round 23 Formalization — Module 30: Relativistic Velocity Addition, Invariance of c & 1+1D Minkowski Interval Boost Invariance

- **Date:** 2027-01-01 (Round 23)
- **Target Questions:** Q03 (Universal Speed Limit c & Lorentz Symmetry) & Q01 (Causal Null Cone)
- **Lean 4 Proposal:** `formal/proposals/2027-01-01/Module30_LorentzVelocityAdditionAndIntervalCore.lean`
- **Python Bridge Test:** `experiments/module30_lean_bridge_test.py` (500/500 PASS)
- **Verdict (Axiom Firewall):** **PARTIAL** — pure Lean 4 core draft (zero `sorry`, zero `admit`, zero custom axioms; grep-audited) and 500-trial bridge tests pass; live Lean 4 kernel check remains pending at `https://live.lean-lang.org/`. Canonical Lean definitions and upstream repairs/counterexamples (`e07e9167` verifying and repairing Modules 28–29) are untouched.

## Drive-to-GitHub Reconciliation & External File Disposition

- **Live Repo Baseline:** `main` HEAD `e07e916783384c1c52acc04439500243cad8902e` (Modules 28–29 verified and repaired in `formal/repaired/2027-01-01/`; AM-GM and horizon-counting counterexamples recorded).
- **External Drive `Physics` Uploads:** **None new** since Round 22 (`Q21_BaryogenesisGap.lean` and `q21_lean_bridge_test.py` remain unmerged on open PR #41 for user review).
- **Zero overlap with open PRs:** #26, #28, #29, #31–#37, #41.

## Module 30 Theorems (`ProjectBarbarosa.Module30`, Zero Mathlib)

- **Part 30A (Q03 — Einstein Velocity Addition):**
  - `vel_add_comm`: commutativity of numerator and denominator
  - `vel_add_upper_gap` / `vel_add_lower_gap`: exact factorizations `(q - p)(s - r)` and `(q + p)(s + r)`
  - `lorentz_velocity_sum_subluminal_upper` / `lorentz_velocity_sum_subluminal_lower`: `-c < u (+) v < c`
  - `lorentz_subluminal_denom_pos`: `0 < q*s + p*r`
  - `lorentz_speed_of_light_invariant`: `u (+) c = c`
- **Part 30B (Q03 & Q01 — 1+1D Minkowski Interval Boost Invariance):**
  - `minkowski_interval_boost_invariant`: `(q*t - p*x)^2 - (q*x - p*t)^2 = (q^2 - p^2)*(t^2 - x^2)`
  - `light_cone_boost_invariant`: null rays stay null under rational boosts
  - `galilean_breaks_c_lorentz_respects_c`: `0.8c (+) 0.8c = 40/41 c < c` vs. Galilean `8/5 c > c`

## Bridge Verification (`experiments/module30_lean_bridge_test.py`)

- 500/500 randomized trials PASS.
- Concrete witness: `0.8c (+) 0.8c = 40/41 c (~0.9756c)`.

## Open Gaps

- Live Lean 4 kernel check for Module 30 at `https://live.lean-lang.org/`.
- Extending 1+1D rational boosts to full 3+1D `SO+(1,3)` Lorentz group closure and deriving the universal numerical value of `c` from Axioms 1–3.
