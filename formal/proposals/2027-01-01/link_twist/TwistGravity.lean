import LinkObject
import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! Proposal, 2027-01-01. Outside the canonical model. Option D: links with frame changes.
Part 1: what echoes can see of a frame change. Part 2: where twist can live.
Part 3: twist = k x energy, asked of every observer. Part 4: tilts against rotations. -/

noncomputable section

open Matrix

namespace TwistGravity

/-- A frame change acting on a shift, as in `Link.carry`. -/
def act (U X : M2) : M2 := U * X * Uᴴ

theorem act_act (U V X : M2) : act U (act V X) = act (U * V) X := by
  simp only [act, conjTranspose_mul, Matrix.mul_assoc]

theorem act_add (U X Y : M2) : act U (X + Y) = act U X + act U Y := by
  simp only [act, Matrix.mul_add, Matrix.add_mul]

theorem act_zero (U : M2) : act U 0 = 0 := by simp [act]

/-! ### Part 1: one link -/

/-- A rotation leaves the clock part (trace) of a shift alone. With `Link.frame_keeps_det`, the delay
on a single link is the same with or without the rotation, so a single echo cannot see it. -/
theorem rotation_hidden_from_echo (U S : M2) (hU : Uᴴ * U = 1) : trace (act U S) = trace S := by
  rw [act, trace_mul_comm, ← Matrix.mul_assoc, hU, Matrix.one_mul]

/-- A tilt along one direction. -/
def tilt (t : ℝ) : M2 := !![(t : ℂ), 0; 0, ((t⁻¹ : ℝ) : ℂ)]

theorem tilt_det (t : ℝ) (ht : t ≠ 0) : (tilt t).det = 1 := by
  rw [tilt, Matrix.det_fin_two_of, mul_zero, sub_zero, ← Complex.ofReal_mul, mul_inv_cancel₀ ht,
    Complex.ofReal_one]

/-- A tilt multiplies the clock reading of a flash sent along it by `t²`, and of a flash sent the
other way by `t⁻²`. Echoes do see tilts, as a difference in clock rate. -/
theorem tilt_seen_by_echo (t : ℝ) :
    trace (act (tilt t) (Herm2.pureLink 1 0).toMat) = ((t ^ 2 : ℝ) : ℂ) ∧
    trace (act (tilt t) (Herm2.pureLink 0 1).toMat) = ((t⁻¹ ^ 2 : ℝ) : ℂ) := by
  constructor <;>
    simp only [act, tilt, Herm2.toMat, Herm2.pureLink, trace, diag, mul_apply, Fin.sum_univ_two,
      conjTranspose_apply] <;> simp <;> ring

/-! ### Part 2: a triangle that closes carries no twist -/

/-- If the shifts of a triangle close as read from each of its three corners, the leftover frame
change maps the first side and the second side to themselves. `U`, `V`, `W` carry the frames of
corners 2, 3, 1 to corners 1, 2, 3; `a`, `b`, `c` are the sides, each read at its own start. -/
theorem closed_triangle_fixes_sides (U V W a b c : M2)
    (h1 : a + act U b + act (U * V) c = 0)
    (h2 : b + act V c + act (V * W) a = 0)
    (h3 : c + act W a + act (W * U) b = 0) :
    act (U * V * W) a = a ∧ act (U * V * W) (act U b) = act U b := by
  have k2 : act U b + act (U * V) c + act (U * V * W) a = 0 := by
    have := congrArg (act U) h2
    rw [act_add, act_add, act_act, act_act, ← Matrix.mul_assoc, act_zero] at this; exact this
  have k3 : act (U * V) c + act (U * V * W) a + act (U * V * W) (act U b) = 0 := by
    have := congrArg (act (U * V)) h3
    rw [act_add, act_add, act_act, act_act, ← Matrix.mul_assoc, act_zero, ← act_act (U * V * W)] at this
    exact this
  have e1 : act (U * V * W) a = a := by
    have : act (U * V * W) a - a = (act U b + act (U * V) c + act (U * V * W) a) -
      (a + act U b + act (U * V) c) := by abel
    rw [k2, h1, sub_zero] at this; exact sub_eq_zero.1 this
  refine ⟨e1, ?_⟩
  rw [e1] at k3
  have : act (U * V * W) (act U b) - act U b =
      (act (U * V) c + a + act (U * V * W) (act U b)) - (a + act U b + act (U * V) c) := by abel
  rw [k3, h1, sub_zero] at this; exact sub_eq_zero.1 this

/-- A 2x2 matrix that commutes with two matrices that do not commute with each other is a multiple
of the identity. -/
theorem commutes_with_two (H A B : M2) (hA : H * A = A * H) (hB : H * B = B * H)
    (hAB : A * B ≠ B * A) : H 0 1 = 0 ∧ H 1 0 = 0 ∧ H 0 0 = H 1 1 := by
  have a00 := congrFun (congrFun hA 0) 0
  have a01 := congrFun (congrFun hA 0) 1
  have a10 := congrFun (congrFun hA 1) 0
  have b00 := congrFun (congrFun hB 0) 0
  have b01 := congrFun (congrFun hB 0) 1
  have b10 := congrFun (congrFun hB 1) 0
  simp only [mul_apply, Fin.sum_univ_two] at a00 a01 a10 b00 b01 b10
  have key : ∀ u : ℂ, u * (A 0 1 * B 1 0 - A 1 0 * B 0 1) = 0 →
      u * (A 0 0 * B 0 1 + A 0 1 * B 1 1 - B 0 0 * A 0 1 - B 0 1 * A 1 1) = 0 →
      u * (A 1 0 * B 0 0 + A 1 1 * B 1 0 - B 1 0 * A 0 0 - B 1 1 * A 1 0) = 0 → u = 0 := by
    intro u e1 e2 e3
    by_contra hu
    apply hAB
    have f1 := (mul_eq_zero.1 e1).resolve_left hu
    have f2 := (mul_eq_zero.1 e2).resolve_left hu
    have f3 := (mul_eq_zero.1 e3).resolve_left hu
    ext i j
    fin_cases i <;> fin_cases j <;> simp [mul_apply, Fin.sum_univ_two]
    · linear_combination f1
    · linear_combination f2
    · linear_combination f3
    · linear_combination -f1
  refine ⟨key _ ?_ ?_ ?_, key _ ?_ ?_ ?_, sub_eq_zero.1 (key _ ?_ ?_ ?_)⟩
  · linear_combination -B 0 1 * a00 + A 0 1 * b00
  · linear_combination A 0 1 * b01 - B 0 1 * a01
  · linear_combination ((B 0 0 - B 1 1) * a00 - (A 0 0 - A 1 1) * b00 + A 0 1 * b10 - B 0 1 * a10 + B 1 0 * a01 - A 1 0 * b01) / 2
  · linear_combination A 1 0 * b00 - B 1 0 * a00
  · linear_combination (B 0 1 * a10 - A 0 1 * b10 - B 1 0 * a01 + A 1 0 * b01 + (B 0 0 - B 1 1) * a00 - (A 0 0 - A 1 1) * b00) / 2
  · linear_combination A 1 0 * b10 - B 1 0 * a10
  · linear_combination ((A 0 0 - A 1 1) * b00 - (B 0 0 - B 1 1) * a00 + B 1 0 * a01 - A 1 0 * b01 + B 0 1 * a10 - A 0 1 * b10) / 2
  · linear_combination (A 0 0 - A 1 1) * b01 - (B 0 0 - B 1 1) * a01
  · linear_combination (A 0 0 - A 1 1) * b10 - (B 0 0 - B 1 1) * a10

/-- **Three nodes cannot hold twist.** If a triangle of rotations closes from every corner and its
sides do not lie on one line, its leftover is `1` or `-1`, which does nothing to any block. -/
theorem closed_triangle_no_twist (U V W a b c : M2)
    (hH : (U * V * W)ᴴ * (U * V * W) = 1) (hdet : (U * V * W).det = 1)
    (h1 : a + act U b + act (U * V) c = 0)
    (h2 : b + act V c + act (V * W) a = 0)
    (h3 : c + act W a + act (W * U) b = 0)
    (hline : a * act U b ≠ act U b * a) :
    U * V * W = 1 ∨ U * V * W = -1 := by
  obtain ⟨e1, e2⟩ := closed_triangle_fixes_sides U V W a b c h1 h2 h3
  set H := U * V * W
  have comm : ∀ X, act H X = X → H * X = X * H := fun X hX => by
    have := congrArg (· * H) hX
    simpa [act, Matrix.mul_assoc, hH] using this
  obtain ⟨z1, z2, z3⟩ := commutes_with_two H a (act U b) (comm _ e1) (comm _ e2) hline
  rw [Matrix.det_fin_two, z1, z2, ← z3, mul_zero, sub_zero] at hdet
  rcases mul_self_eq_one_iff.1 hdet with h | h
  · left; ext i j; fin_cases i <;> fin_cases j <;> simp [z1, z2, ← z3, h]
  · right; ext i j; fin_cases i <;> fin_cases j <;> simp [z1, z2, ← z3, h]

/-! ### Part 3: the rule for every observer -/

/-- The reading an observer moving along `u` makes of a symmetric 4x4 array. -/
def reading (Q : Matrix (Fin 4) (Fin 4) ℝ) (u : Fin 4 → ℝ) : ℝ := ∑ i, ∑ j, u i * Q i j * u j

/-- Directions a clock can move in. -/
def ClockDir (u : Fin 4 → ℝ) : Prop := 0 < u 0 ∧ u 1 ^ 2 + u 2 ^ 2 + u 3 ^ 2 < u 0 ^ 2

/-- If two symmetric arrays give the same reading to every moving clock, they are equal. -/
theorem same_for_every_clock (Q : Matrix (Fin 4) (Fin 4) ℝ) (hs : ∀ i j, Q i j = Q j i)
    (h : ∀ u, ClockDir u → reading Q u = 0) : Q = 0 := by
  have r : ∀ x y z : ℝ, x ^ 2 + y ^ 2 + z ^ 2 < 2 ^ 2 → reading Q ![2, x, y, z] = 0 :=
    fun x y z hh => h _ ⟨by simp, by simpa using hh⟩
  have q0 := r 0 0 0 (by norm_num)
  have p1 := r 1 0 0 (by norm_num)
  have m1 := r (-1) 0 0 (by norm_num)
  have p2 := r 0 1 0 (by norm_num)
  have m2 := r 0 (-1) 0 (by norm_num)
  have p3 := r 0 0 1 (by norm_num)
  have m3 := r 0 0 (-1) (by norm_num)
  have p12 := r 1 1 0 (by norm_num)
  have p13 := r 1 0 1 (by norm_num)
  have p23 := r 0 1 1 (by norm_num)
  simp [reading, Fin.sum_univ_four] at q0 p1 m1 p2 m2 p3 m3 p12 p13 p23
  have s10 := hs 1 0; have s20 := hs 2 0; have s30 := hs 3 0
  have s21 := hs 2 1; have s31 := hs 3 1; have s32 := hs 3 2
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> linarith

/-- **The rule fixes everything.** `G` holds the total leftover twist of the three space loops as read
by each clock, `T` holds the energy as read by each clock. If twist = `k` x energy for every clock,
then all ten components agree, not only the energy one. With `G` the Einstein array of a smooth
space this is Einstein's equation. -/
theorem rule_for_every_clock (G T : Matrix (Fin 4) (Fin 4) ℝ) (k : ℝ)
    (hG : ∀ i j, G i j = G j i) (hT : ∀ i j, T i j = T j i)
    (h : ∀ u, ClockDir u → reading G u = k * reading T u) : G = k • T := by
  apply sub_eq_zero.1
  apply same_for_every_clock
  · intro i j; simp [hG i j, hT i j]
  · intro u hu
    have := h u hu
    have e : reading (G - k • T) u = reading G u - k * reading T u := by
      simp only [reading, Fin.sum_univ_four, sub_apply, smul_apply, smul_eq_mul]; ring
    rw [e, this, sub_self]

/-- The same rule holds for any `k`, so asking it of every clock does not fix the strength. -/
theorem every_k_allowed (T : Matrix (Fin 4) (Fin 4) ℝ) (k : ℝ) (u : Fin 4 → ℝ) :
    reading (k • T) u = k * reading T u := by
  simp only [reading, Fin.sum_univ_four, smul_apply, smul_eq_mul]; ring

/-! ### Part 4: tilts against rotations -/

/-- For nodes at rest, `R` holds the leftover rotation of each space loop and `E` the leftover tilt of
each loop made of a clock tick and a space step. The space part of the rule with no stress reads
`δ (tr R - k ρ / 2) - R - E = 0`, and the clock part reads `tr R = k ρ`. Then the total tilt is half
the total rotation. -/
theorem tilt_is_half_rotation (R E : Matrix (Fin 3) (Fin 3) ℝ) (k ρ : ℝ) (hc : trace R = k * ρ)
    (hs : (trace R - k * ρ / 2) • (1 : Matrix (Fin 3) (Fin 3) ℝ) - R - E = 0) :
    trace E = trace R / 2 := by
  have := congrArg trace hs
  simp only [trace_sub, trace_smul, trace_one, Fintype.card_fin, smul_eq_mul, trace_zero] at this
  push_cast at this
  linarith

/-- In empty space the same rules say that each tilt is minus the rotation of the loop across it,
and both totals are zero. -/
theorem empty_space_tilt_rotation (R E : Matrix (Fin 3) (Fin 3) ℝ) :
    (trace R = 0 ∧ trace R • (1 : Matrix (Fin 3) (Fin 3) ℝ) - R - E = 0) ↔
      (trace R = 0 ∧ E = -R) := by
  constructor
  · rintro ⟨h, e⟩
    refine ⟨h, ?_⟩
    rw [h, zero_smul, zero_sub] at e
    exact (sub_eq_zero.1 e).symm
  · rintro ⟨h, rfl⟩
    exact ⟨h, by rw [h]; simp⟩

/-- Rotations can rest at discrete values because a turn can close on itself. A tilt cannot: if `n`
equal tilts bring a clock back to its own rate, each tilt is trivial. -/
theorem no_discrete_resting_tilt (t : ℝ) (ht : 0 < t) (n : ℕ) (hn : n ≠ 0) (h : t ^ n = 1) :
    t = 1 := (pow_eq_one_iff_of_nonneg ht.le hn).1 h

/-- Leftover twist has one size that does not depend on private frames, `tr (X * X)`. It is negative
for a rotation and positive for a tilt, so "least squared twist" has no lowest value once tilts
are allowed. -/
theorem twist_size_has_no_floor (s : ℝ) :
    trace ((!![(s * Complex.I : ℂ), 0; 0, -(s * Complex.I)] : M2) *
      !![(s * Complex.I : ℂ), 0; 0, -(s * Complex.I)]) = ((-(2 * s ^ 2) : ℝ) : ℂ) ∧
    trace ((!![(s : ℂ), 0; 0, -(s : ℂ)] : M2) * !![(s : ℂ), 0; 0, -(s : ℂ)]) =
      ((2 * s ^ 2 : ℝ) : ℂ) := by
  constructor
  · simp [trace, mul_apply, Fin.sum_univ_two]
    linear_combination (2 * (s : ℂ) ^ 2) * Complex.I_mul_I
  · simp [trace, mul_apply, Fin.sum_univ_two]; ring

end TwistGravity

#print axioms TwistGravity.act_act
#print axioms TwistGravity.act_add
#print axioms TwistGravity.rotation_hidden_from_echo
#print axioms TwistGravity.tilt_det
#print axioms TwistGravity.tilt_seen_by_echo
#print axioms TwistGravity.closed_triangle_fixes_sides
#print axioms TwistGravity.commutes_with_two
#print axioms TwistGravity.closed_triangle_no_twist
#print axioms TwistGravity.same_for_every_clock
#print axioms TwistGravity.rule_for_every_clock
#print axioms TwistGravity.every_k_allowed
#print axioms TwistGravity.tilt_is_half_rotation
#print axioms TwistGravity.empty_space_tilt_rotation
#print axioms TwistGravity.no_discrete_resting_tilt
#print axioms TwistGravity.twist_size_has_no_floor
