/-
  Project Barbarosa — Module 30 (Pure Lean 4 Core, Zero Mathlib)
  Title: Relativistic Velocity Addition Subluminality, Invariance of c, and
         1+1D Minkowski Interval Invariance Under Rational Lorentz Boosts
  Questions: Q03 (Universal Speed Limit c & Lorentz Symmetry) & Q01 (Causal Null Cone)

  Zero overlap with canonical Lean definitions, upstream counterexamples,
  Modules 1–29, or open PRs #26, #28, #29, #31–#37, #41.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module30

/-!
  Part 30A — Q03: Exact Einstein Velocity Addition (c = 1)
  For rational velocities u = p/q and v = r/s (with q > 0, s > 0, -q < p < q, -s < r < s):
    u (+) v = (p*s + q*r) / (q*s + p*r).
-/

/-- Numerator of relativistic velocity sum (p/q) (+) (r/s). -/
def velAddNum (p q r s : Int) : Int := p * s + q * r

/-- Denominator of relativistic velocity sum (p/q) (+) (r/s). -/
def velAddDen (p q r s : Int) : Int := q * s + p * r

/-- Relativistic velocity addition is strictly commutative (numerator and denominator). -/
theorem vel_add_comm (p q r s : Int) :
    velAddNum p q r s = velAddNum r s p q ∧
    velAddDen p q r s = velAddDen r s p q := by
  simp only [velAddNum, velAddDen]
  constructor
  · have h1 : p * s = s * p := Int.mul_comm p s
    have h2 : q * r = r * q := Int.mul_comm q r
    omega
  · have h1 : q * s = s * q := Int.mul_comm q s
    have h2 : p * r = r * p := Int.mul_comm p r
    omega

/-- Algebraic factorization: (q*s + p*r) - (p*s + q*r) = (q - p) * (s - r). -/
theorem vel_add_upper_gap (p q r s : Int) :
    velAddDen p q r s - velAddNum p q r s = (q - p) * (s - r) := by
  simp only [velAddDen, velAddNum]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  omega

/-- Algebraic factorization: (q*s + p*r) + (p*s + q*r) = (q + p) * (s + r). -/
theorem vel_add_lower_gap (p q r s : Int) :
    velAddDen p q r s + velAddNum p q r s = (q + p) * (s + r) := by
  simp only [velAddDen, velAddNum]
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  omega

/-- Any two strictly subluminal velocities satisfy u (+) v < c (cross-multiplied). -/
theorem lorentz_velocity_sum_subluminal_upper (p q r s : Int)
    (hp : p < q) (hr : r < s) :
    velAddNum p q r s < velAddDen p q r s := by
  have hgap := vel_add_upper_gap p q r s
  have hpos : 0 < (q - p) * (s - r) := Int.mul_pos (by omega) (by omega)
  omega

/-- Any two strictly subluminal velocities satisfy -c < u (+) v (cross-multiplied). -/
theorem lorentz_velocity_sum_subluminal_lower (p q r s : Int)
    (hp : -q < p) (hr : -s < r) :
    -velAddDen p q r s < velAddNum p q r s := by
  have hgap := vel_add_lower_gap p q r s
  have hpos : 0 < (q + p) * (s + r) := Int.mul_pos (by omega) (by omega)
  omega

/-- Denominator q*s + p*r is strictly positive whenever both velocities are subluminal. -/
theorem lorentz_subluminal_denom_pos (p q r s : Int)
    (hpL : -q < p) (hpU : p < q) (hrL : -s < r) (hrU : r < s) :
    0 < velAddDen p q r s := by
  have hU := lorentz_velocity_sum_subluminal_upper p q r s hpU hrU
  have hL := lorentz_velocity_sum_subluminal_lower p q r s hpL hrL
  omega

/-- Universal invariance of c: composing any velocity u = p/q with c (r = s) yields c. -/
theorem lorentz_speed_of_light_invariant (p q s : Int) :
    velAddNum p q s s = velAddDen p q s s := by
  simp only [velAddNum, velAddDen]
  have h1 : q * s = s * q := Int.mul_comm q s
  have h2 : p * s = s * p := Int.mul_comm p s
  omega

/-!
  Part 30B — Q03 & Q01: 1+1D Minkowski Interval Invariance Under Rational Lorentz Boosts
  With boost beta = p/q (unnormalized t' = q*t - p*x, x' = q*x - p*t):
    t'^2 - x'^2 = (q^2 - p^2) * (t^2 - x^2).
-/

/-- Exact algebraic invariance of the 1+1D Minkowski interval under any rational Lorentz boost. -/
theorem minkowski_interval_boost_invariant (p q t x : Int) :
    (q * t - p * x) * (q * t - p * x) - (q * x - p * t) * (q * x - p * t) =
    (q * q - p * p) * (t * t - x * x) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub,
      Int.sub_mul, Int.mul_sub, Int.mul_sub,
      Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have c1 : (q * t) * (p * x) = (p * x) * (q * t) := Int.mul_comm _ _
  have c2 : (q * x) * (p * t) = (p * t) * (q * x) := Int.mul_comm _ _
  have c3 : (q * t) * (p * x) = (q * x) * (p * t) := by ac_rfl
  have c4 : (q * t) * (q * t) = (q * q) * (t * t) := by ac_rfl
  have c5 : (p * x) * (p * x) = (p * p) * (x * x) := by ac_rfl
  have c6 : (q * x) * (q * x) = (q * q) * (x * x) := by ac_rfl
  have c7 : (p * t) * (p * t) = (p * p) * (t * t) := by ac_rfl
  omega

/-- Light-cone invariance: any null ray (t^2 = x^2) remains null after any rational Lorentz boost. -/
theorem light_cone_boost_invariant (p q t x : Int) (hnull : t * t = x * x) :
    (q * t - p * x) * (q * t - p * x) = (q * x - p * t) * (q * x - p * t) := by
  have h := minkowski_interval_boost_invariant p q t x
  rw [hnull] at h
  omega

/-- Concrete witness: 0.8c (+) 0.8c = 40/41 c < c, while Galilean 0.8c + 0.8c = 8/5 c > c. -/
theorem galilean_breaks_c_lorentz_respects_c :
    velAddNum 4 5 4 5 = 40 ∧
    velAddDen 4 5 4 5 = 41 ∧
    velAddNum 4 5 4 5 < velAddDen 4 5 4 5 ∧
    (8 : Int) > 5 := by
  decide

/-!
  Axiom Firewall Audit Commands (run in Lean 4 kernel to verify standard axioms only)
-/
#print axioms vel_add_comm
#print axioms vel_add_upper_gap
#print axioms vel_add_lower_gap
#print axioms lorentz_velocity_sum_subluminal_upper
#print axioms lorentz_velocity_sum_subluminal_lower
#print axioms lorentz_subluminal_denom_pos
#print axioms lorentz_speed_of_light_invariant
#print axioms minkowski_interval_boost_invariant
#print axioms light_cone_boost_invariant
#print axioms galilean_breaks_c_lorentz_respects_c

end ProjectBarbarosa.Module30
