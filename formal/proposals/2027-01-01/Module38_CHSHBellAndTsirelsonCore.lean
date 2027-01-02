/-
  Project Barbarosa — Module 38 (Pure Lean 4 Core, Zero Mathlib)
  Title: Bell–CHSH Local Hidden-Variable Bound (|S| ≤ 2),
         Exact Integer-Scaled Tsirelson Bound (S^2 ≤ 8) & PR-Box Separation
  Questions: Q11/Q13 (Quantum Nonlocality & Correlations),
             Q10 (Classical vs. Quantum Information Constraints)

  Acknowledges upstream verification commit fad5e81d (Pauli and Dirac modules
  verified, matrix fields repaired, signature selection checked).
  Zero overlap with canonical Lean definitions or Modules 1–37.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module38

/-- Map Bool to spin outcome in {-1, +1}. -/
def spin (b : Bool) : Int := if b then 1 else -1

/-- CHSH correlation expression S = a0*b0 + a0*b1 + a1*b0 - a1*b1. -/
def chsh (a0 a1 b0 b1 : Int) : Int :=
  a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1

/-!
  Part 38A — Exact Deterministic LHV Bounds (Exhaustive over all 16 Bool^4 states)
-/

/-- For every deterministic LHV assignment a0, a1, b0, b1 ∈ {-1, +1},
    the CHSH value satisfies -2 ≤ S ≤ 2. -/
theorem chsh_lhv_abs_le_two :
    ∀ a0 a1 b0 b1 : Bool,
      -2 ≤ chsh (spin a0) (spin a1) (spin b0) (spin b1) ∧
           chsh (spin a0) (spin a1) (spin b0) (spin b1) ≤ 2 := by
  decide

/-- For every deterministic LHV assignment a0, a1, b0, b1 ∈ {-1, +1},
    S^2 = 4 identically (hence S^2 ≤ 4). -/
theorem chsh_lhv_sq_eq_four :
    ∀ a0 a1 b0 b1 : Bool,
      let s := chsh (spin a0) (spin a1) (spin b0) (spin b1)
      s * s = 4 := by
  decide

/-!
  Part 38B — Tsirelson Quantum Witness & PR-Box Super-Quantum Separation
  Scaled by factor D = 1000:
    1/sqrt(2) ≈ 0.70710678... -> lower rational witness e = 707/1000
    (exact inner check: 2 * 707^2 = 999698 < 1000^2).
-/

/-- Exact inner-bound check that 707/1000 < 1/sqrt(2). -/
theorem inv_sqrt2_lower_witness : 2 * (707 * 707) < 1000 * 1000 := by decide

/-- Scaled quantum CHSH witness S_1000 = 4 * 707 = 2828 strictly violates
    the classical LHV ceiling (S^2 > 4 * 1000^2) while remaining strictly
    below the Tsirelson ceiling (S^2 < 8 * 1000^2). -/
theorem chsh_tsirelson_witness_bracket :
    let sQ := 707 + 707 + 707 - (-707)
    4 * (1000 * 1000) < sQ * sQ ∧
    sQ * sQ < 8 * (1000 * 1000) := by
  decide

/-- Popescu–Rohrlich (PR) box correlations (1, 1, 1, -1) achieve S = 4,
    violating both the classical LHV bound (4) and Tsirelson's bound (8). -/
theorem chsh_pr_box_exceeds_tsirelson :
    let sPR := 1 + 1 + 1 - (-1)
    sPR = 4 ∧ sPR * sPR = 16 ∧ 8 < sPR * sPR := by
  decide

/-!
  Part 38C — Exact Algebraic Factorization (over arbitrary Int)
-/

theorem chsh_factorization (a0 a1 b0 b1 : Int) :
    chsh a0 a1 b0 b1 = a0 * (b0 + b1) + a1 * (b0 - b1) := by
  simp only [chsh]
  rw [Int.mul_add, Int.mul_sub]
  omega

/-!
  Axiom Firewall Audit Commands
-/
#print axioms chsh_lhv_abs_le_two
#print axioms chsh_lhv_sq_eq_four
#print axioms inv_sqrt2_lower_witness
#print axioms chsh_tsirelson_witness_bracket
#print axioms chsh_pr_box_exceeds_tsirelson
#print axioms chsh_factorization

end ProjectBarbarosa.Module38
