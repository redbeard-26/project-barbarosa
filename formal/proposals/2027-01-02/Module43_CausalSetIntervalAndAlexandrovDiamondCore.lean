/-
  Project Barbarosa — Module 43 (Pure Lean 4 Core, Zero Mathlib)
  Title: 1+1D Causal Poset (Null-Coordinate Light-Cone Order),
         No-Closed-Causal-Loop Antisymmetry, Alexandrov Causal Diamonds
         & Exact Diamond Area = Minkowski Interval Squared
  Questions: Q02 (Causal Ordering & Acyclicity),
             Q03 (Light-Cone Causality & Minkowski Interval),
             Q04 (Causal-Interval Volume)

  Acknowledges upstream verification commit bc435128 (rotation and horizon
  modules verified, rotation proofs repaired, signature claims delimited).
  Zero overlap with canonical Lean definitions or Modules 1–42.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module43

/-- 1+1D spacetime event in null coordinates (u = t + x, v = t - x). -/
structure NullEvent where
  u : Int
  v : Int
  deriving DecidableEq, Repr

/-- Discrete causal precedence: p ≼ q iff q lies in the closed future
    light-cone of p (u_p ≤ u_q and v_p ≤ v_q). -/
def causalLe (p q : NullEvent) : Prop :=
  p.u ≤ q.u ∧ p.v ≤ q.v

/-- Closed Alexandrov causal diamond D(p, q) = J⁺(p) ∩ J⁻(q). -/
def inDiamond (p q r : NullEvent) : Prop :=
  causalLe p r ∧ causalLe r q

/-!
  Part 43A — Partial Order Axioms (No Closed Causal Loops)
-/

theorem causal_refl (p : NullEvent) : causalLe p p := by
  exact ⟨Int.le_refl _, Int.le_refl _⟩

theorem causal_antisymm (p q : NullEvent)
    (hpq : causalLe p q) (hqp : causalLe q p) : p = q := by
  cases p; cases q
  simp only [causalLe] at hpq hqp
  congr <;> omega

theorem causal_trans (p q r : NullEvent)
    (hpq : causalLe p q) (hqr : causalLe q r) : causalLe p r := by
  exact ⟨Int.le_trans hpq.1 hqr.1, Int.le_trans hpq.2 hqr.2⟩

/-!
  Part 43B — Alexandrov Causal Diamond Properties
-/

theorem diamond_endpoints_mem (p q : NullEvent) (hpq : causalLe p q) :
    inDiamond p q p ∧ inDiamond p q q := by
  exact ⟨⟨causal_refl p, hpq⟩, ⟨hpq, causal_refl q⟩⟩

theorem diamond_empty_of_not_le (p q r : NullEvent) (hNot : ¬ causalLe p q) :
    ¬ inDiamond p q r := by
  intro hr
  exact hNot (causal_trans p r q hr.1 hr.2)

theorem diamond_nested_subset (p p' q q' r : NullEvent)
    (hp : causalLe p p') (hq : causalLe q' q)
    (hr : inDiamond p' q' r) : inDiamond p q r := by
  exact ⟨causal_trans p p' r hp hr.1, causal_trans r q' q hr.2 hq⟩

/-!
  Part 43C — Diamond Area Equals Exact Minkowski Interval Squared
  For (t, x), u = t + x and v = t - x satisfy:
    (Δu) * (Δv) = (Δt + Δx) * (Δt - Δx) = Δt^2 - Δx^2.
-/

theorem diamond_area_eq_minkowski_sq (dt dx : Int) :
    (dt + dx) * (dt - dx) = dt * dt - dx * dx := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
  have h : dx * dt = dt * dx := Int.mul_comm dx dt
  omega

/-- For any causal pair p ≼ q, the Alexandrov diamond area is non-negative. -/
theorem diamond_area_nonneg (p q : NullEvent) (hpq : causalLe p q) :
    0 ≤ (q.u - p.u) * (q.v - p.v) := by
  have hu : 0 ≤ q.u - p.u := by have := hpq.1; omega
  have hv : 0 ≤ q.v - p.v := by have := hpq.2; omega
  exact Int.mul_nonneg hu hv

/-!
  Axiom Firewall Audit Commands
-/
#print axioms causal_refl
#print axioms causal_antisymm
#print axioms causal_trans
#print axioms diamond_endpoints_mem
#print axioms diamond_empty_of_not_le
#print axioms diamond_nested_subset
#print axioms diamond_area_eq_minkowski_sq
#print axioms diamond_area_nonneg

end ProjectBarbarosa.Module43
