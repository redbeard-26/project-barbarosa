import InternalCircle

/-! Proposal, 2027-01-01. Outside the canonical model. Q02, Q03, Q04.
Three clues found in the repo for the assumptions of option C. -/

noncomputable section

namespace GapClues

/-- A flash from a mass at rest (canonical state zero, sent at clock reading `s`) reaches a node whose
three canonical numbers are `c1 c2 c3` after a clock time equal to its distance. Positivity picks the
later time. -/
theorem flash_time_is_distance (s t r : ℝ) (X : Herm2) (ψ0 ψ1 : ℂ) (hr : 0 ≤ r)
    (h0 : X.d00 + X.d11 = 0) (hd : Herm2.c1 X ^ 2 + Herm2.c2 X ^ 2 + Herm2.c3 X ^ 2 = r ^ 2)
    (h : Herm2.sub (Herm2.clockShift t X) (Herm2.clockShift s ⟨0, 0, 0⟩) = Herm2.pureLink ψ0 ψ1) :
    t - s = r := by
  have a := congr_arg Herm2.d00 h
  have b := congr_arg Herm2.d11 h
  have c : Herm2.det (Herm2.sub (Herm2.clockShift t X) (Herm2.clockShift s ⟨0, 0, 0⟩)) = 0 := by
    rw [h, Herm2.det_pureLink]
  simp only [Herm2.sub, Herm2.clockShift, Herm2.pureLink, Herm2.det, Herm2.c1, Herm2.c2, Herm2.c3,
    Complex.normSq_apply, sub_zero, zero_add] at a b c hd
  have p : 0 ≤ t - s := by
    nlinarith [mul_self_nonneg ψ0.re, mul_self_nonneg ψ0.im, mul_self_nonneg ψ1.re,
      mul_self_nonneg ψ1.im]
  have q : (t - s - r) * (t - s + r) = 0 := by
    have e : X.d11 = -X.d00 := by linarith
    rw [e] at c hd
    linear_combination c + hd
  rcases mul_eq_zero.mp q with h1 | h1 <;> linarith

/-- So if a node copies the angle `w s` that the mass had when it sent the flash, its angle at clock
reading `t` is `w (t - r)`: the phase moves at light speed, outward. -/
theorem copied_angle (w s t r : ℝ) (h : t - s = r) : w * s = w * (t - r) := by
  rw [← h]; ring

/-- The circling does not disturb this: along such a flash the internal numbers do not turn, and the
step stays null at the same delay for every circling speed `v`. -/
theorem flash_ignores_circling (v φ r : ℝ) : (InternalCircle.step v φ r (-r) 0).det = 0 := by
  rw [InternalCircle.step_det]; ring

/-- A mass moving steadily along the line to the node. Changing to its view multiplies `T + R` by `k`
and divides `T - R` by `k`. The step keeps its form and its determinant, with `v` replaced by `v / k`. -/
theorem moving_mass (v φ T R S k : ℝ) (hk : k ≠ 0) :
    (InternalCircle.step (v / k) φ ((k * (T + R) + (T - R) / k) / 2)
      ((k * (T + R) - (T - R) / k) / 2) S).det = (InternalCircle.step v φ T R S).det := by
  rw [InternalCircle.step_det, InternalCircle.step_det]; field_simp; ring

/-- A link out to a partner and back: the phase cancels and the result is positive. So this part of the
pull has one sign, whatever the phase, and vanishes only if the link or the response does. -/
theorem there_and_back_positive (g : ℂ) (d θ : ℝ) (hg : g ≠ 0) (hd : 0 < d) :
    (g * Complex.exp (θ * Complex.I)) * star (g * Complex.exp (θ * Complex.I)) / d
      = ((Complex.normSq g / d : ℝ) : ℂ) ∧ 0 < Complex.normSq g / d := by
  refine ⟨?_, div_pos (Complex.normSq_pos.mpr hg) hd⟩
  rw [Complex.star_def, Complex.mul_conj, Complex.normSq_mul, Complex.normSq_eq_abs (Complex.exp _),
    Complex.abs_exp_ofReal_mul_I]
  push_cast; ring

end GapClues

#print axioms GapClues.flash_time_is_distance
#print axioms GapClues.copied_angle
#print axioms GapClues.flash_ignores_circling
#print axioms GapClues.moving_mass
#print axioms GapClues.there_and_back_positive
