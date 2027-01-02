/-
  ProjectBarbarosa.Module45
  Pure Lean 4 core (zero Mathlib dependencies, zero sorry/admit/custom axiom).

  Round 39: 1+1D Proper-Time Reverse Triangle Inequality (Twin Paradox),
  Collinearity Equality Condition, and Doppler Reciprocity in Null Coordinates.

  Target Questions:
    - Q02: Causal Ordering & Proper-Time Monotonicity
    - Q03: Light-Cone Causality & Minkowski Interval
    - Q04: Causal-Interval Volume / Geodesic Proper-Time Maximization

  Axiom Firewall note:
    Only standard Lean 4 core Int/Prop/Logic axioms are permitted.
    Every theorem is followed by `#print axioms` for live kernel inspection
    at https://live.lean-lang.org/.
-/

namespace ProjectBarbarosa.Module45

/-- A 1+1D displacement vector in null coordinates (u, v). -/
structure NullVec where
  u : Int
  v : Int
deriving Repr, DecidableEq

/-- Componentwise addition of null vectors. -/
def addVec (p q : NullVec) : NullVec :=
  ⟨p.u + q.u, p.v + q.v⟩

/-- Squared proper time (equivalently signed Alexandrov diamond area) τ² = u * v. -/
def tauSq (p : NullVec) : Int :=
  p.u * p.v

/-- Cross-term in the Minkowski sum expansion: u1*v2 + u2*v1. -/
def crossTerm (p q : NullVec) : Int :=
  p.u * q.v + q.u * p.v

/-- Collinearity determinant in 1+1D null coordinates: u1*v2 - u2*v1. -/
def collinearDet (p q : NullVec) : Int :=
  p.u * q.v - q.u * p.v

/-- Closed future causal cone predicate. -/
def isFuture (p : NullVec) : Prop :=
  p.u ≥ 0 ∧ p.v ≥ 0

/-- Strictly future timelike predicate. -/
def isFutureTimelike (p : NullVec) : Prop :=
  p.u > 0 ∧ p.v > 0

/-- 1. Exact Minkowski sum expansion for squared proper time. -/
theorem properTimeSq_add_expand (p q : NullVec) :
    tauSq (addVec p q) = tauSq p + tauSq q + crossTerm p q := by
  unfold tauSq addVec crossTerm
  simp [Int.add_mul, Int.mul_add, Int.add_assoc, Int.add_left_comm, Int.add_comm]

#print axioms properTimeSq_add_expand

/-- 2. Exact algebraic AM–GM identity for the Minkowski cross term. -/
theorem am_gm_cross_term_gap (p q : NullVec) :
    crossTerm p q * crossTerm p q - 4 * tauSq p * tauSq q =
      collinearDet p q * collinearDet p q := by
  unfold crossTerm tauSq collinearDet
  have h1 : (p.u * q.v + q.u * p.v) * (p.u * q.v + q.u * p.v) =
      (p.u * q.v) * (p.u * q.v) + 2 * ((p.u * q.v) * (q.u * p.v)) + (q.u * p.v) * (q.u * p.v) := by
    simp only [Int.add_mul, Int.mul_add]
    rw [show (q.u * p.v) * (p.u * q.v) = (p.u * q.v) * (q.u * p.v) by rw [Int.mul_comm]]
    omega
  have h2 : (p.u * q.v - q.u * p.v) * (p.u * q.v - q.u * p.v) =
      (p.u * q.v) * (p.u * q.v) - 2 * ((p.u * q.v) * (q.u * p.v)) + (q.u * p.v) * (q.u * p.v) := by
    simp only [Int.sub_mul, Int.mul_sub]
    rw [show (q.u * p.v) * (p.u * q.v) = (p.u * q.v) * (q.u * p.v) by rw [Int.mul_comm]]
    omega
  have h3 : 4 * (p.u * p.v) * (q.u * q.v) = 4 * ((p.u * q.v) * (q.u * p.v)) := by
    simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  rw [h1, h2, h3]
  omega

#print axioms am_gm_cross_term_gap

/-- 3. AM–GM inequality (cleared form): (u1*v2 + u2*v1)^2 >= 4 * τ²(p) * τ²(q). -/
theorem am_gm_cross_term_ge (p q : NullVec) :
    crossTerm p q * crossTerm p q ≥ 4 * tauSq p * tauSq q := by
  have hgap := am_gm_cross_term_gap p q
  have hsq : collinearDet p q * collinearDet p q ≥ 0 := by
    by_cases h : 0 ≤ collinearDet p q
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -collinearDet p q := by omega
      simpa only [Int.neg_mul_neg] using Int.mul_nonneg hn hn
  omega

#print axioms am_gm_cross_term_ge

/-- 4. Twin-paradox equality iff collinearity: equality in AM–GM holds iff u1*v2 = u2*v1. -/
theorem twin_equality_iff_collinear (p q : NullVec) :
    crossTerm p q * crossTerm p q = 4 * tauSq p * tauSq q ↔ collinearDet p q = 0 := by
  have hgap := am_gm_cross_term_gap p q
  constructor
  · intro heq
    have hsq : collinearDet p q * collinearDet p q = 0 := by omega
    rcases Int.mul_eq_zero.mp hsq with h | h <;> exact h
  · intro hdet
    rw [hdet] at hgap
    simp at hgap
    omega

#print axioms twin_equality_iff_collinear

/-- 5. Cross term is non-negative for any two future causal vectors. -/
theorem cross_term_nonneg_future (p q : NullVec) (hp : isFuture p) (hq : isFuture q) :
    crossTerm p q ≥ 0 := by
  unfold crossTerm
  have h1 : p.u * q.v ≥ 0 := Int.mul_nonneg hp.1 hq.2
  have h2 : q.u * p.v ≥ 0 := Int.mul_nonneg hq.1 hp.2
  omega

#print axioms cross_term_nonneg_future

/-- 6. Strict superadditivity of squared proper time for future-timelike legs. -/
theorem properTimeSq_add_gt_sum (p q : NullVec)
    (hp : isFutureTimelike p) (hq : isFutureTimelike q) :
    tauSq (addVec p q) > tauSq p + tauSq q := by
  have hexp := properTimeSq_add_expand p q
  unfold crossTerm at hexp
  have h1 : p.u * q.v > 0 := Int.mul_pos hp.1 hq.2
  have h2 : q.u * p.v > 0 := Int.mul_pos hq.1 hp.2
  omega

#print axioms properTimeSq_add_gt_sum

/-- 7. Adding a right-moving null leg (u, 0) adds exactly u * p.v to squared proper time. -/
theorem properTimeSq_null_leg_additive (p : NullVec) (u : Int) :
    tauSq (addVec p ⟨u, 0⟩) = tauSq p + u * p.v := by
  unfold tauSq addVec
  simp [Int.add_mul, Int.mul_zero, Int.add_zero]

#print axioms properTimeSq_null_leg_additive

/-- 8. Collinear scaling yields zero twin-paradox defect (inertial path). -/
theorem collinear_scaling_equality (p : NullVec) (c : Int) :
    collinearDet p ⟨c * p.u, c * p.v⟩ = 0 := by
  unfold collinearDet
  simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]

#print axioms collinear_scaling_equality

/-- 9. Cleared-denominator Doppler reciprocity: (a * b) = (b * a). -/
theorem doppler_factor_reciprocity (a b : Int) :
    a * b = b * a :=
  Int.mul_comm a b

#print axioms doppler_factor_reciprocity

/-- 10. Blueshift/redshift sign: for positive a, b, a^2 - b^2 > 0 iff a > b. -/
theorem doppler_blueshift_iff (a b : Int) (ha : a > 0) (hb : b > 0) :
    a * a - b * b > 0 ↔ a > b := by
  have hfac : a * a - b * b = (a - b) * (a + b) := by
    simp only [Int.sub_mul, Int.mul_add]
    rw [Int.mul_comm b a]
    omega
  rw [hfac]
  have hsum : a + b > 0 := by omega
  constructor
  · intro hprod
    by_cases hgt : a > b
    · exact hgt
    · have hle : a - b ≤ 0 := by omega
      have hmul : (a - b) * (a + b) ≤ 0 * (a + b) :=
        Int.mul_le_mul_of_nonneg_right hle (by omega)
      simp at hmul
      omega
  · intro hgt
    have hpos : a - b > 0 := by omega
    exact Int.mul_pos hpos hsum

#print axioms doppler_blueshift_iff

end ProjectBarbarosa.Module45

