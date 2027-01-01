/-
  Project Barbarosa — Module 24 (Pure Lean 4 Core, Zero Mathlib)
  Title: Trine Transport Doubly-Stochastic Ledger, CKM Unitarity Triangle Area
         Invariance & Jarlskog CP-Violation Core
  Questions: Q20 (CKM Trine Mixing), Q19 (S3 3-Family Transport),
             Q21 (Sakharov Condition 2 — CP Violation)


  Axiom Firewall Status:
  - DRAFT (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Check via https://live.lean-lang.org/
-/


namespace ProjectBarbarosa.Module24


/-!
  Part 24A — Q20 & Q19: Trine Transmission 3/4 Ledger & S3 Doubly-Stochastic Matrix
  Scaled by denominator 8 so every entry is an exact integer:
    T_scaled = [[2, 3, 3],
                [3, 2, 3],
                [3, 3, 2]]
  corresponding to reflection R = 2/8 = 1/4 on the diagonal and
  symmetric transmission 3/8 per off-diagonal channel (total 6/8 = 3/4).
-/


/-- Exact rational trine transmission (3/4) and reflection (1/4) scaled by 4. -/
def trineTrans4 : Nat := 3
def trineRefl4  : Nat := 1


/-- Exact conservation T + R = 1 and 3:1 transmission-to-reflection ratio. -/
theorem trine_conservation_and_ratio :
    trineTrans4 + trineRefl4 = 4 ∧ trineTrans4 = 3 * trineRefl4 := by
  decide


/-- 3x3 integer matrix represented as three rows. -/
structure Mat3 where
  r0 : Int × Int × Int
  r1 : Int × Int × Int
  r2 : Int × Int × Int
deriving Repr, DecidableEq


/-- Canonical S3-symmetric trine transport matrix scaled by 8. -/
def trineMat8 : Mat3 :=
  { r0 := (2, 3, 3)
    r1 := (3, 2, 3)
    r2 := (3, 3, 2) }


/-- Row sums and column sums of trineMat8 all equal 8 (exact doubly-stochastic = 1). -/
theorem trine_doubly_stochastic_8 :
    (trineMat8.r0.1 + trineMat8.r0.2.1 + trineMat8.r0.2.2 = 8) ∧
    (trineMat8.r1.1 + trineMat8.r1.2.1 + trineMat8.r1.2.2 = 8) ∧
    (trineMat8.r2.1 + trineMat8.r2.2.1 + trineMat8.r2.2.2 = 8) ∧
    (trineMat8.r0.1 + trineMat8.r1.1 + trineMat8.r2.1 = 8) ∧
    (trineMat8.r0.2.1 + trineMat8.r1.2.1 + trineMat8.r2.2.1 = 8) ∧
    (trineMat8.r0.2.2 + trineMat8.r1.2.2 + trineMat8.r2.2.2 = 8) := by
  decide


/-- Matrix trace equals 6 (i.e. 6/8 = 3/4, matching trine transmission T = 3/4). -/
theorem trine_trace_eq_transmission :
    (trineMat8.r0.1 + trineMat8.r1.2.1 + trineMat8.r2.2.2) * 4 = trineTrans4 * 8 := by
  decide


/-- Off-diagonal channel sum per row equals 6 (total transmission 6/8 = 3/4). -/
theorem trine_offdiag_sum_eq_6 :
    trineMat8.r0.2.1 + trineMat8.r0.2.2 = 6 ∧
    trineMat8.r1.1 + trineMat8.r1.2.2 = 6 ∧
    trineMat8.r2.1 + trineMat8.r2.2.1 = 6 := by
  decide


/-!
  Part 24B — Q20 & Q21: Jarlskog CP-Violation Invariant & Unitarity Triangle Area
-/


/-- Scaled Jarlskog CP-violation invariant J = c12 s12 c23 s23 c13^2 s13 sin(delta). -/
def jarlskog (c12 s12 c23 s23 c13 s13 sinDelta : Int) : Int :=
  c12 * s12 * c23 * s23 * (c13 * c13) * s13 * sinDelta


/-- Real CKM phase (sin(delta) = 0) forces zero Jarlskog CP violation. -/
theorem jarlskog_vanishes_real_phase (c12 s12 c23 s23 c13 s13 : Int) :
    jarlskog c12 s12 c23 s23 c13 s13 0 = 0 := by
  simp [jarlskog]


/-- Vanishing any single mixing sine kills the Jarlskog invariant. -/
theorem jarlskog_vanishes_if_zero_mixing (c12 s12 c23 s23 c13 s13 sinDelta : Int)
    (h : s12 = 0 ∨ s23 = 0 ∨ s13 = 0) :
    jarlskog c12 s12 c23 s23 c13 s13 sinDelta = 0 := by
  rcases h with h12 | h23 | h13 <;> simp [jarlskog, h12, h23, h13]


/-- CP conjugation (delta -> -delta) strictly negates the Jarlskog invariant. -/
theorem jarlskog_flips_under_cp (c12 s12 c23 s23 c13 s13 sinDelta : Int) :
    jarlskog c12 s12 c23 s23 c13 s13 (-sinDelta) =
    -(jarlskog c12 s12 c23 s23 c13 s13 sinDelta) := by
  simp [jarlskog]


/-- Joint sign flip of s13 and sin(delta) leaves the Jarlskog invariant unchanged. -/
theorem jarlskog_invariant_double_flip (c12 s12 c23 s23 c13 s13 sinDelta : Int) :
    jarlskog c12 s12 c23 s23 c13 (-s13) (-sinDelta) =
    jarlskog c12 s12 c23 s23 c13 s13 sinDelta := by
  simp [jarlskog]


/-- 2D signed cross product (twice the signed triangle area). -/
def area2 (u v : Int × Int) : Int :=
  u.1 * v.2 - u.2 * v.1


/-- Universal Unitarity Triangle area invariance:
    whenever three complex sides close (z1 + z2 + z3 = 0),
    all three cyclic corner areas agree identically:
      area2(z1, z2) = area2(z2, z3) = area2(z3, z1). -/
theorem unitarity_triangle_area_invariant (z1 z2 z3 : Int × Int)
    (hx : z1.1 + z2.1 + z3.1 = 0)
    (hy : z1.2 + z2.2 + z3.2 = 0) :
    area2 z1 z2 = area2 z2 z3 ∧ area2 z2 z3 = area2 z3 z1 := by
  have hz3x : z3.1 = -(z1.1 + z2.1) := by omega
  have hz3y : z3.2 = -(z1.2 + z2.2) := by omega
  constructor
  · simp only [area2, hz3x, hz3y]
    rw [Int.mul_neg, Int.mul_neg, Int.mul_add, Int.mul_add]
    have hcomm : z2.1 * z1.2 = z1.2 * z2.1 := Int.mul_comm z2.1 z1.2
    have hcomm2 : z2.2 * z1.1 = z1.1 * z2.2 := Int.mul_comm z2.2 z1.1
    omega
  · simp only [area2, hz3x, hz3y]
    rw [Int.mul_neg, Int.mul_neg, Int.neg_mul, Int.neg_mul,
        Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul]
    have hc1 : z2.1 * z1.2 = z1.2 * z2.1 := Int.mul_comm z2.1 z1.2
    have hc2 : z2.2 * z1.1 = z1.1 * z2.2 := Int.mul_comm z2.2 z1.1
    omega


/-!
  Axiom Firewall Audit Commands (run in Lean 4 kernel to verify standard axioms only)
-/
#print axioms trine_conservation_and_ratio
#print axioms trine_doubly_stochastic_8
#print axioms trine_trace_eq_transmission
#print axioms trine_offdiag_sum_eq_6
#print axioms jarlskog_vanishes_real_phase
#print axioms jarlskog_vanishes_if_zero_mixing
#print axioms jarlskog_flips_under_cp
#print axioms jarlskog_invariant_double_flip
#print axioms unitarity_triangle_area_invariant


end ProjectBarbarosa.Module24
