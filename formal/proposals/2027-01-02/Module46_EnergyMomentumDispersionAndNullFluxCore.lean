/-
  ProjectBarbarosa.Module46
  Pure Lean 4 core (zero Mathlib dependencies, zero sorry/admit/custom axiom).

  Round 41: 1+1D Energy–Momentum Dispersion, Two-Photon Invariant Mass
  Thresholds, Null-Energy Contraction Positivity, and Boost-Invariant Massless Shell.

  Target Questions:
    - Q03: Light-Cone Causality & Minkowski Interval
    - Q04: Null-Energy / Causal Contraction Positivity
    - Q08: Relativistic Dispersion & Massless Propagation

  Axiom Firewall note:
    Only standard Lean 4 core Int/Prop/Logic axioms are permitted.
    Every theorem is followed by `#print axioms` for live kernel inspection
    at https://live.lean-lang.org/.
-/

namespace ProjectBarbarosa.Module46

/-- 1+1D energy–momentum vector (E, p). -/
structure Mom2 where
  E : Int
  p : Int
deriving Repr, DecidableEq

/-- Minkowski invariant mass squared m² = E² - p². -/
def massSq (k : Mom2) : Int :=
  k.E * k.E - k.p * k.p

/-- Minkowski inner product k1 · k2 = E1*E2 - p1*p2. -/
def dotMom (k1 k2 : Mom2) : Int :=
  k1.E * k2.E - k1.p * k2.p

/-- Componentwise addition of two energy–momentum vectors. -/
def addMom (k1 k2 : Mom2) : Mom2 :=
  ⟨k1.E + k2.E, k1.p + k2.p⟩

/-- Massless (null/photon) shell predicate: E² - p² = 0. -/
def isMassless (k : Mom2) : Prop :=
  massSq k = 0

/-- Future-directed causal momentum cone: E >= p and E >= -p (i.e. E >= |p|). -/
def isFutureCausal (k : Mom2) : Prop :=
  k.E ≥ k.p ∧ k.E ≥ -k.p

/-- 1. Null-coordinate factorization: E² - p² = (E + p) * (E - p). -/
theorem massSq_eq_null_prod (k : Mom2) :
    massSq k = (k.E + k.p) * (k.E - k.p) := by
  unfold massSq
  simp [Int.add_mul, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

#print axioms massSq_eq_null_prod

/-- 2. Massless shell characterization: E² - p² = 0 iff E = p or E = -p. -/
theorem massless_iff_abs_eq (k : Mom2) :
    isMassless k ↔ k.E = k.p ∨ k.E = -k.p := by
  unfold isMassless
  rw [massSq_eq_null_prod]
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with h1 | h2
    · exact Or.inr (by omega)
    · exact Or.inl (by omega)
  · intro h
    cases h with
    | inl heq =>
      have : k.E - k.p = 0 := by omega
      rw [this]; exact Int.mul_zero (k.E + k.p)
    | inr hneg =>
      have : k.E + k.p = 0 := by omega
      rw [this]; exact Int.zero_mul (k.E - k.p)

#print axioms massless_iff_abs_eq

/-- 3. Exact Minkowski inner-product symmetry. -/
theorem dotMom_symm (k1 k2 : Mom2) :
    dotMom k1 k2 = dotMom k2 k1 := by
  unfold dotMom
  rw [Int.mul_comm k1.E k2.E, Int.mul_comm k1.p k2.p]

#print axioms dotMom_symm

/-- 4. Invariant mass squared of a sum: m²(k1 + k2) = m²(k1) + m²(k2) + 2*(k1·k2). -/
theorem energy_momentum_add_massSq (k1 k2 : Mom2) :
    massSq (addMom k1 k2) = massSq k1 + massSq k2 + 2 * dotMom k1 k2 := by
  unfold massSq addMom dotMom
  simp [Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms energy_momentum_add_massSq

/-- 5. Two-photon invariant mass formula: m²(k1 + k2) = 2 * (k1 · k2). -/
theorem two_photon_invariant_mass_eq (k1 k2 : Mom2)
    (h1 : isMassless k1) (h2 : isMassless k2) :
    massSq (addMom k1 k2) = 2 * dotMom k1 k2 := by
  have hexp := energy_momentum_add_massSq k1 k2
  unfold isMassless at h1 h2
  rw [h1, h2] at hexp
  omega

#print axioms two_photon_invariant_mass_eq

/-- 6. Two collinear right-moving photons have zero total invariant mass. -/
theorem two_photon_collinear_massless (w1 w2 : Int) :
    massSq (addMom ⟨w1, w1⟩ ⟨w2, w2⟩) = 0 := by
  unfold massSq addMom
  simp [Int.add_mul, Int.mul_add]

#print axioms two_photon_collinear_massless

/-- 7. Two head-on photons (w1, w1) and (w2, -w2) have invariant mass squared 4*w1*w2. -/
theorem two_photon_headon_mass_sq (w1 w2 : Int) :
    massSq (addMom ⟨w1, w1⟩ ⟨w2, -w2⟩) = 4 * w1 * w2 := by
  unfold massSq addMom
  simp [Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul,
        Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

#print axioms two_photon_headon_mass_sq

/-- 8. Future causal energy–momentum contraction is non-negative (NEC positivity). -/
theorem future_causal_dot_nonneg (k1 k2 : Mom2)
    (h1 : isFutureCausal k1) (h2 : isFutureCausal k2) :
    dotMom k1 k2 ≥ 0 := by
  unfold isFutureCausal at h1 h2
  have h1p : k1.E + k1.p ≥ 0 := by omega
  have h1m : k1.E - k1.p ≥ 0 := by omega
  have h2p : k2.E + k2.p ≥ 0 := by omega
  have h2m : k2.E - k2.p ≥ 0 := by omega
  have ht1 : (k1.E + k1.p) * (k2.E - k2.p) ≥ 0 := Int.mul_nonneg h1p h2m
  have ht2 : (k1.E - k1.p) * (k2.E + k2.p) ≥ 0 := Int.mul_nonneg h1m h2p
  have hid : (k1.E + k1.p) * (k2.E - k2.p) + (k1.E - k1.p) * (k2.E + k2.p) =
      2 * dotMom k1 k2 := by
    unfold dotMom
    simp [Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul,
          Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    omega
  omega

#print axioms future_causal_dot_nonneg

/-- 9. Rest-frame identity: for p = 0, m² = E². -/
theorem rest_frame_energy_sq_eq_massSq (m : Int) :
    massSq ⟨m, 0⟩ = m * m := by
  unfold massSq
  simp

#print axioms rest_frame_energy_sq_eq_massSq

/-- 10. Boost invariance of massless null product: scaling (p+, p-) by (a², b²)
    with a, b > 0 preserves vanishing invariant mass. -/
theorem bondi_null_dispersion_preserved (a b pPlus pMinus : Int)
    (ha : a > 0) (hb : b > 0) :
    (a * a * pPlus) * (b * b * pMinus) = 0 ↔ pPlus * pMinus = 0 := by
  have ha2 : a * a ≠ 0 := Int.ne_of_gt (Int.mul_pos ha ha)
  have hb2 : b * b ≠ 0 := Int.ne_of_gt (Int.mul_pos hb hb)
  have hrearr : (a * a * pPlus) * (b * b * pMinus) = (a * a) * (b * b) * (pPlus * pMinus) := by
    simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  rw [hrearr]
  constructor
  · intro h
    rcases Int.mul_eq_zero.mp h with hab | hp
    · rcases Int.mul_eq_zero.mp hab with ha0 | hb0
      · exact absurd ha0 ha2
      · exact absurd hb0 hb2
    · exact hp
  · intro hp
    rw [hp]
    exact Int.mul_zero ((a * a) * (b * b))

#print axioms bondi_null_dispersion_preserved

end ProjectBarbarosa.Module46
