/-
  ProjectBarbarosa.Module47
  Pure Lean 4 core (zero Mathlib dependencies, zero sorry/admit/custom axiom).

  Round 43: 1+1D Elastic 2→2 Scattering, Energy–Momentum Conservation,
  and the Exact Mandelstam Sum Identity (s + t + u = m1² + m2² + m3² + m4²).

  Target Questions:
    - Q03: Lorentz-Invariant Energy–Momentum Balance
    - Q08: Relativistic Conservation Laws & Scattering Algebra
    - Q10: Discrete Scattering Channels (s, t, u)

  Axiom Firewall note:
    Only standard Lean 4 core Int/Prop/Logic axioms are permitted.
    Every theorem is followed by `#print axioms` for live kernel inspection
    at https://live.lean-lang.org/.
-/

namespace ProjectBarbarosa.Module47

/-- 1+1D energy–momentum vector (E, p). -/
structure Mom2 where
  E : Int
  p : Int
deriving Repr, DecidableEq

/-- Addition of energy–momentum vectors. -/
def addMom (a b : Mom2) : Mom2 := ⟨a.E + b.E, a.p + b.p⟩

/-- Subtraction of energy–momentum vectors. -/
def subMom (a b : Mom2) : Mom2 := ⟨a.E - b.E, a.p - b.p⟩

/-- Minkowski invariant mass squared m² = E² - p². -/
def massSq (k : Mom2) : Int := k.E * k.E - k.p * k.p

/-- Minkowski inner product k1 · k2 = E1*E2 - p1*p2. -/
def dotMom (a b : Mom2) : Int := a.E * b.E - a.p * b.p

/-- Mandelstam channel invariants for 2→2 scattering k1 + k2 → k3 + k4. -/
def mandelstamS (k1 k2 : Mom2) : Int := massSq (addMom k1 k2)
def mandelstamT (k1 k3 : Mom2) : Int := massSq (subMom k1 k3)
def mandelstamU (k1 k4 : Mom2) : Int := massSq (subMom k1 k4)

/-- 1. Commutativity of 2-momentum addition. -/
theorem addMom_comm (a b : Mom2) : addMom a b = addMom b a := by
  unfold addMom
  simp [Int.add_comm]

#print axioms addMom_comm

/-- 2. Associativity of 2-momentum addition. -/
theorem addMom_assoc (a b c : Mom2) :
    addMom (addMom a b) c = addMom a (addMom b c) := by
  unfold addMom
  simp [Int.add_assoc]

#print axioms addMom_assoc

/-- 3. Conservation implies s-channel invariance: k1 + k2 = k3 + k4 → s(k1,k2) = s(k3,k4). -/
theorem conservation_implies_s_invariant (k1 k2 k3 k4 : Mom2)
    (hcons : addMom k1 k2 = addMom k3 k4) :
    mandelstamS k1 k2 = mandelstamS k3 k4 := by
  unfold mandelstamS
  rw [hcons]

#print axioms conservation_implies_s_invariant

/-- 4. Exact Mandelstam sum identity: if k1 + k2 = k3 + k4, then
    s + t + u = m1² + m2² + m3² + m4². -/
theorem mandelstam_sum_identity (k1 k2 k3 k4 : Mom2)
    (hcons : addMom k1 k2 = addMom k3 k4) :
    mandelstamS k1 k2 + mandelstamT k1 k3 + mandelstamU k1 k4 =
      massSq k1 + massSq k2 + massSq k3 + massSq k4 := by
  unfold addMom at hcons
  have hE : k1.E + k2.E = k3.E + k4.E := congrArg Mom2.E hcons
  have hP : k1.p + k2.p = k3.p + k4.p := congrArg Mom2.p hcons
  have hk4E : k4.E = k1.E + k2.E - k3.E := by omega
  have hk4P : k4.p = k1.p + k2.p - k3.p := by omega
  unfold mandelstamS mandelstamT mandelstamU massSq addMom subMom
  rw [hk4E, hk4P]
  simp [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
        Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms mandelstam_sum_identity

/-- 5. Crossing symmetry: exchanging outgoing momenta k3 ↔ k4 swaps t ↔ u. -/
theorem mandelstam_t_eq_u_swap (k1 k3 k4 : Mom2) :
    mandelstamT k1 k4 = mandelstamU k1 k4 ∧ mandelstamU k1 k3 = mandelstamT k1 k3 := by
  exact ⟨rfl, rfl⟩

#print axioms mandelstam_t_eq_u_swap

/-- 6. Forward scattering (k3 = k1) yields zero momentum transfer t = 0. -/
theorem forward_scattering_t_zero (k1 : Mom2) :
    mandelstamT k1 k1 = 0 := by
  unfold mandelstamT massSq subMom
  simp

#print axioms forward_scattering_t_zero

/-- 7. Exchange scattering (k4 = k1) yields u = 0. -/
theorem backward_scattering_u_zero (k1 : Mom2) :
    mandelstamU k1 k1 = 0 := by
  unfold mandelstamU massSq subMom
  simp

#print axioms backward_scattering_u_zero

/-- 8. Momentum-transfer expansion: t = m1² + m3² - 2*(k1 · k3). -/
theorem elastic_transfer_dot_identity (k1 k3 : Mom2) :
    mandelstamT k1 k3 = massSq k1 + massSq k3 - 2 * dotMom k1 k3 := by
  unfold mandelstamT massSq subMom dotMom
  simp [Int.sub_mul, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms elastic_transfer_dot_identity

/-- 9. Equal-mass forward scattering gives u = 4*m² - s. -/
theorem equal_mass_forward_u_eq_4m2_minus_s (k1 k2 k4 : Mom2) (mSq : Int)
    (hcons : addMom k1 k2 = addMom k1 k4)
    (hm1 : massSq k1 = mSq) (hm2 : massSq k2 = mSq) (hm4 : massSq k4 = mSq) :
    mandelstamU k1 k4 = 4 * mSq - mandelstamS k1 k2 := by
  have hsum := mandelstam_sum_identity k1 k2 k1 k4 hcons
  rw [forward_scattering_t_zero, hm1, hm2, hm4] at hsum
  omega

#print axioms equal_mass_forward_u_eq_4m2_minus_s

/-- 10. Center-of-mass pair (E, p) + (E, -p) has zero net momentum and s = 4*E². -/
theorem cm_pair_zero_momentum_and_s (E p : Int) :
    (addMom ⟨E, p⟩ ⟨E, -p⟩).p = 0 ∧
    mandelstamS ⟨E, p⟩ ⟨E, -p⟩ = 4 * E * E := by
  unfold addMom mandelstamS massSq
  constructor
  · omega
  · simp [Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    omega

#print axioms cm_pair_zero_momentum_and_s

end ProjectBarbarosa.Module47
