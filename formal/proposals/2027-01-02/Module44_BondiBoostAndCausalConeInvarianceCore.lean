/-
  ProjectBarbarosa.Module44
  Pure Lean 4 core (zero Mathlib dependencies, zero sorry/admit/custom axiom).

  Round 38: 1+1D Null-Coordinate Lorentz / Bondi Boosts, Causal-Cone
  Trichotomy, and Exact Diamond-Area Scaling.

  Target Questions:
    - Q02: Causal Ordering Preservation under Boosts
    - Q03: Light-Cone Causality & Minkowski Interval
    - Q04: Causal-Interval Volume (Alexandrov Diamond Area)

  Axiom Firewall note:
    Only standard Lean 4 core Int/Prop/Logic axioms are permitted.
    Every theorem is followed by `#print axioms` for live kernel inspection
    at https://live.lean-lang.org/.
-/

namespace ProjectBarbarosa.Module44

/-- A 1+1D displacement vector parameterized by null coordinates (u, v). -/
structure NullVec where
  u : Int
  v : Int
deriving Repr, DecidableEq

/-- Symmetric bilinear Minkowski inner product in null coordinates. -/
def dot (p q : NullVec) : Int :=
  p.u * q.v + p.v * q.u

/-- Signed Alexandrov diamond area u * v (= (dt^2 - dx^2) in scaled null coords). -/
def diamondArea (p : NullVec) : Int :=
  p.u * p.v

/-- Null (lightlike) displacement predicate. -/
def isNull (p : NullVec) : Prop :=
  p.u = 0 ∨ p.v = 0

/-- Timelike displacement predicate (both null components strictly same sign). -/
def isTimelike (p : NullVec) : Prop :=
  (p.u > 0 ∧ p.v > 0) ∨ (p.u < 0 ∧ p.v < 0)

/-- Spacelike displacement predicate (null components strictly opposite sign). -/
def isSpacelike (p : NullVec) : Prop :=
  (p.u > 0 ∧ p.v < 0) ∨ (p.u < 0 ∧ p.v > 0)

/-- Future causal cone predicate (closed future cone). -/
def isFuture (p : NullVec) : Prop :=
  p.u ≥ 0 ∧ p.v ≥ 0

/-- Cleared-denominator 1+1D Bondi Doppler boost with positive integer factors (a, b).
    Corresponds to rational Doppler factor k = a / b > 0, avoiding division over Int. -/
structure BondiBoost where
  a : Int
  b : Int
  ha : a > 0
  hb : b > 0

/-- Apply a cleared-denominator Bondi boost: (u, v) ↦ (a^2 * u, b^2 * v).
    The ratio u / v transforms by (a / b)^2 = k^2, matching the Lorentz boost factor. -/
def applyBoost (B : BondiBoost) (p : NullVec) : NullVec :=
  ⟨B.a * B.a * p.u, B.b * B.b * p.v⟩

/-- Compose two Bondi boosts by multiplying their Doppler factors. -/
def composeBoost (B2 B1 : BondiBoost) : BondiBoost :=
  { a := B2.a * B1.a
    b := B2.b * B1.b
    ha := Int.mul_pos B2.ha B1.ha
    hb := Int.mul_pos B2.hb B1.hb }

/-- 1. Symmetry of the null-coordinate Minkowski bilinear form. -/
theorem dot_symm (p q : NullVec) : dot p q = dot q p := by
  unfold dot
  have h1 : p.u * q.v = q.v * p.u := Int.mul_comm p.u q.v
  have h2 : p.v * q.u = q.u * p.v := Int.mul_comm p.v q.u
  rw [h1, h2]
  exact Int.add_comm (q.v * p.u) (q.u * p.v)

#print axioms dot_symm

/-- 2. Causal trichotomy: every 1+1D null vector is null, timelike, or spacelike. -/
theorem causal_trichotomy (p : NullVec) :
    isNull p ∨ isTimelike p ∨ isSpacelike p := by
  unfold isNull isTimelike isSpacelike
  omega

#print axioms causal_trichotomy

/-- 3. Timelike vectors have strictly positive signed diamond area. -/
theorem timelike_area_pos (p : NullVec) (h : isTimelike p) :
    diamondArea p > 0 := by
  unfold isTimelike at h
  unfold diamondArea
  cases h with
  | inl hpp => exact Int.mul_pos hpp.1 hpp.2
  | inr hnn =>
    have hu : -p.u > 0 := by omega
    have hv : -p.v > 0 := by omega
    have hpos : (-p.u) * (-p.v) > 0 := Int.mul_pos hu hv
    have heq : (-p.u) * (-p.v) = p.u * p.v := Int.neg_mul_neg p.u p.v
    rw [heq] at hpos
    exact hpos

#print axioms timelike_area_pos

/-- 4. Spacelike vectors have strictly negative signed diamond area. -/
theorem spacelike_area_neg (p : NullVec) (h : isSpacelike p) :
    diamondArea p < 0 := by
  unfold isSpacelike at h
  unfold diamondArea
  cases h with
  | inl hpn =>
    have hv : -p.v > 0 := by omega
    have hpos : p.u * (-p.v) > 0 := Int.mul_pos hpn.1 hv
    have heq : p.u * (-p.v) = -(p.u * p.v) := Int.mul_neg p.u p.v
    rw [heq] at hpos
    omega
  | inr hnp =>
    have hu : -p.u > 0 := by omega
    have hpos : (-p.u) * p.v > 0 := Int.mul_pos hu hnp.2
    have heq : (-p.u) * p.v = -(p.u * p.v) := Int.neg_mul p.u p.v
    rw [heq] at hpos
    omega

#print axioms spacelike_area_neg

/-- 5. A displacement is null if and only if its signed diamond area vanishes. -/
theorem null_iff_area_zero (p : NullVec) :
    isNull p ↔ diamondArea p = 0 := by
  unfold isNull diamondArea
  constructor
  · intro h
    cases h with
    | inl hu => rw [hu]; exact Int.zero_mul p.v
    | inr hv => rw [hv]; exact Int.mul_zero p.u
  · intro h
    exact Int.mul_eq_zero.mp h

#print axioms null_iff_area_zero

/-- 6. Exact conformal scaling of diamond area under a cleared-denominator Bondi boost. -/
theorem boost_area_scales (B : BondiBoost) (p : NullVec) :
    diamondArea (applyBoost B p) = (B.a * B.b) * (B.a * B.b) * diamondArea p := by
  unfold diamondArea applyBoost
  simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]

#print axioms boost_area_scales

/-- 7. Light-cone invariance: Bondi boosts preserve the null predicate. -/
theorem boost_preserves_null (B : BondiBoost) (p : NullVec) :
    isNull (applyBoost B p) ↔ isNull p := by
  have ha2 : B.a * B.a ≠ 0 := Int.ne_of_gt (Int.mul_pos B.ha B.ha)
  have hb2 : B.b * B.b ≠ 0 := Int.ne_of_gt (Int.mul_pos B.hb B.hb)
  unfold isNull applyBoost
  constructor
  · intro h
    cases h with
    | inl hu =>
      rcases Int.mul_eq_zero.mp hu with h1 | h2
      · exact absurd h1 ha2
      · exact Or.inl h2
    | inr hv =>
      rcases Int.mul_eq_zero.mp hv with h1 | h2
      · exact absurd h1 hb2
      · exact Or.inr h2
  · intro h
    cases h with
    | inl hu => exact Or.inl (by rw [hu]; exact Int.mul_zero (B.a * B.a))
    | inr hv => exact Or.inr (by rw [hv]; exact Int.mul_zero (B.b * B.b))

#print axioms boost_preserves_null

/-- 8. Timelike invariance: Bondi boosts preserve timelike separation. -/
theorem boost_preserves_timelike (B : BondiBoost) (p : NullVec) :
    isTimelike (applyBoost B p) ↔ isTimelike p := by
  have ha2 : B.a * B.a > 0 := Int.mul_pos B.ha B.ha
  have hb2 : B.b * B.b > 0 := Int.mul_pos B.hb B.hb
  have hpos_iff : ∀ (c x : Int), c > 0 → (c * x > 0 ↔ x > 0) := by
    intro c x hc
    constructor
    · intro hcx
      by_cases hx : x > 0
      · exact hx
      · have hle : x ≤ 0 := by omega
        have hmul : c * x ≤ c * 0 := Int.mul_le_mul_of_nonneg_left hle (by omega)
        simp at hmul
        omega
    · intro hx; exact Int.mul_pos hc hx
  have hneg_iff : ∀ (c x : Int), c > 0 → (c * x < 0 ↔ x < 0) := by
    intro c x hc
    constructor
    · intro hcx
      by_cases hx : x < 0
      · exact hx
      · have hge : 0 ≤ x := by omega
        have hmul : c * 0 ≤ c * x := Int.mul_le_mul_of_nonneg_left hge (by omega)
        simp at hmul
        omega
    · intro hx
      have hnx : -x > 0 := by omega
      have hp : c * (-x) > 0 := Int.mul_pos hc hnx
      rw [Int.mul_neg] at hp
      omega
  unfold isTimelike applyBoost
  simp [hpos_iff (B.a * B.a) p.u ha2, hpos_iff (B.b * B.b) p.v hb2,
        hneg_iff (B.a * B.a) p.u ha2, hneg_iff (B.b * B.b) p.v hb2]

#print axioms boost_preserves_timelike

/-- 9. Orthochronous invariance: Bondi boosts preserve the closed future causal cone. -/
theorem boost_preserves_future (B : BondiBoost) (p : NullVec) :
    isFuture (applyBoost B p) ↔ isFuture p := by
  have ha2 : B.a * B.a > 0 := Int.mul_pos B.ha B.ha
  have hb2 : B.b * B.b > 0 := Int.mul_pos B.hb B.hb
  have hnn_iff : ∀ (c x : Int), c > 0 → (c * x ≥ 0 ↔ x ≥ 0) := by
    intro c x hc
    constructor
    · intro hcx
      by_cases hx : x ≥ 0
      · exact hx
      · have hnx : -x > 0 := by omega
        have hp : c * (-x) > 0 := Int.mul_pos hc hnx
        rw [Int.mul_neg] at hp
        omega
    · intro hx
      have hmul : c * 0 ≤ c * x := Int.mul_le_mul_of_nonneg_left hx (by omega)
      simp at hmul
      exact hmul
  unfold isFuture applyBoost
  simp [hnn_iff (B.a * B.a) p.u ha2, hnn_iff (B.b * B.b) p.v hb2]

#print axioms boost_preserves_future

/-- 10. Boost composition law: sequential Bondi boosts compose multiplicatively. -/
theorem boost_composition (B2 B1 : BondiBoost) (p : NullVec) :
    applyBoost B2 (applyBoost B1 p) = applyBoost (composeBoost B2 B1) p := by
  unfold applyBoost composeBoost
  have hu : B2.a * B2.a * (B1.a * B1.a * p.u) = B2.a * B1.a * (B2.a * B1.a) * p.u := by
    simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  have hv : B2.b * B2.b * (B1.b * B1.b * p.v) = B2.b * B1.b * (B2.b * B1.b) * p.v := by
    simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  rw [hu, hv]

#print axioms boost_composition

end ProjectBarbarosa.Module44
