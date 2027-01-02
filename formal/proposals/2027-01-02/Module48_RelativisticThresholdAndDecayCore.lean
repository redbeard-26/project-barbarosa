/-
  ProjectBarbarosa.Module48
  Pure Lean 4 core (zero Mathlib dependencies, zero sorry/admit/custom axiom).

  Round 44: 1+1D Relativistic Two-Body Decay (P → k1 + k2), Källén Triangle
  Function λ(s, m1², m2²), Threshold Vanishing, and Center-of-Mass Momentum.

  Target Questions:
    - Q03: Lorentz-Invariant Energy–Momentum Balance
    - Q08: Relativistic Conservation Laws & Threshold Kinematics
    - Q10: Discrete Two-Body Decay Channels & Phase-Space Boundaries

  Axiom Firewall note:
    Only standard Lean 4 core Int/Prop/Logic axioms are permitted.
    Every theorem is followed by `#print axioms` for live kernel inspection
    at https://live.lean-lang.org/.
-/

namespace ProjectBarbarosa.Module48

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

/-- Källén triangle function λ(x, y, z) = x² + y² + z² - 2xy - 2xz - 2yz. -/
def kallen (x y z : Int) : Int :=
  x * x + y * y + z * z - 2 * x * y - 2 * x * z - 2 * y * z

/-- 1. Symmetry in the first two arguments: λ(x, y, z) = λ(y, x, z). -/
theorem kallen_symm_12 (x y z : Int) :
    kallen x y z = kallen y x z := by
  unfold kallen
  simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc,
        Int.add_comm, Int.add_left_comm, Int.add_assoc]
  omega

#print axioms kallen_symm_12

/-- 2. Symmetry in the last two arguments: λ(x, y, z) = λ(x, z, y). -/
theorem kallen_symm_23 (x y z : Int) :
    kallen x y z = kallen x z y := by
  unfold kallen
  simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc,
        Int.add_comm, Int.add_left_comm, Int.add_assoc]
  omega

#print axioms kallen_symm_23

/-- 3. Cyclic symmetry: λ(x, y, z) = λ(y, z, x). -/
theorem kallen_cyclic (x y z : Int) :
    kallen x y z = kallen y z x := by
  unfold kallen
  simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc,
        Int.add_comm, Int.add_left_comm, Int.add_assoc]
  omega

#print axioms kallen_cyclic

/-- 4. Difference-of-squares form: λ(x, y, z) = (x - y - z)² - 4*y*z. -/
theorem kallen_diff_sq_form (x y z : Int) :
    kallen x y z = (x - y - z) * (x - y - z) - 4 * y * z := by
  unfold kallen
  simp [Int.sub_mul, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms kallen_diff_sq_form

/-- 5. Production/decay threshold vanishing: λ((m1 + m2)², m1², m2²) = 0. -/
theorem kallen_threshold_zero_sum (m1 m2 : Int) :
    kallen ((m1 + m2) * (m1 + m2)) (m1 * m1) (m2 * m2) = 0 := by
  rw [kallen_diff_sq_form]
  simp [Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms kallen_threshold_zero_sum

/-- 6. Pseudothreshold vanishing: λ((m1 - m2)², m1², m2²) = 0. -/
theorem kallen_threshold_zero_diff (m1 m2 : Int) :
    kallen ((m1 - m2) * (m1 - m2)) (m1 * m1) (m2 * m2) = 0 := by
  rw [kallen_diff_sq_form]
  simp [Int.sub_mul, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms kallen_threshold_zero_diff

/-- 7. Equal-mass specialization: λ(s, m², m²) = s * (s - 4*m²). -/
theorem kallen_equal_mass (s mSq : Int) :
    kallen s mSq mSq = s * (s - 4 * mSq) := by
  unfold kallen
  simp [Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms kallen_equal_mass

/-- 8. Decay dot-product identity: P = k1 + k2 → 2*(k1·k2) = M² - m1² - m2². -/
theorem decay_dot_identity (k1 k2 : Mom2) :
    2 * dotMom k1 k2 = massSq (addMom k1 k2) - massSq k1 - massSq k2 := by
  unfold dotMom massSq addMom
  simp [Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms decay_dot_identity

/-- 9. Gram-determinant identity: λ(M², m1², m2²) = 4*((k1·k2)² - m1²*m2²). -/
theorem decay_kallen_eq_4_gram (k1 k2 : Mom2) :
    kallen (massSq (addMom k1 k2)) (massSq k1) (massSq k2) =
      4 * (dotMom k1 k2 * dotMom k1 k2 - massSq k1 * massSq k2) := by
  rw [kallen_diff_sq_form]
  have hd := decay_dot_identity k1 k2
  rw [← hd]
  simp [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.mul_sub]
  omega

#print axioms decay_kallen_eq_4_gram

/-- 10. Center-of-mass momentum identity:
    if k1.p + k2.p = 0, then λ(M², m1², m2²) = 4 * M² * k1.p². -/
theorem kallen_eq_4s_cm_p2 (k1 k2 : Mom2) (hcm : k1.p + k2.p = 0) :
    kallen (massSq (addMom k1 k2)) (massSq k1) (massSq k2) =
      4 * massSq (addMom k1 k2) * (k1.p * k1.p) := by
  rw [decay_kallen_eq_4_gram]
  have hp2 : k2.p = -k1.p := by omega
  unfold dotMom massSq addMom
  rw [hp2]
  simp [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
        Int.mul_assoc, Int.mul_left_comm, Int.mul_comm,
        Int.add_assoc, Int.add_left_comm, Int.add_comm]
  omega

#print axioms kallen_eq_4s_cm_p2

end ProjectBarbarosa.Module48
