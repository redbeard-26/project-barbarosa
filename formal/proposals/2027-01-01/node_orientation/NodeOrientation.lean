import LinkObject
import Mathlib.Data.Complex.Exponential
import Mathlib.Analysis.Normed.Operator.LinearIsometry

/-! Proposal, 2027-01-01. Outside the canonical model. Q01, Q03, Q04.
Option E: each node has a 2x2 state and an orientation. Comparing two orientations gives a turn `Q`,
and the link is the receiver's state minus the sender's state after that turn. -/

noncomputable section

open Matrix

namespace NodeOrientation

/-- The link from state `X` to state `Y` when the two orientations differ by `Q`. -/
def step (Q X Y : M2) : M2 := Y - Link.carry ⟨Q, 0⟩ X

/-- With equal orientations this is the canonical link. -/
theorem step_canonical (X Y : Herm2) : step 1 X.toMat Y.toMat = (Herm2.sub Y X).toMat := by
  simp [step, Link.carry, Herm2.toMat_sub]

/-- What a common shift of all states does to a link. -/
theorem shift_change (Q X Y C : M2) :
    step Q (X + C) (Y + C) = step Q X Y + (C - Q * C * Qᴴ) := by
  simp only [step, Link.carry, Matrix.mul_add, Matrix.add_mul, add_zero]; abel

/-- A link ignores every common shift exactly when its turn does nothing to any block. -/
theorem shift_free_iff (Q : M2) :
    (∀ X Y C, step Q (X + C) (Y + C) = step Q X Y) ↔ ∀ C, Q * C * Qᴴ = C := by
  constructor
  · intro h C
    have := h 0 0 C
    rw [shift_change, add_right_eq_self, sub_eq_zero] at this
    exact this.symm
  · intro h X Y C
    rw [shift_change, h C, sub_self, add_zero]

/-- So a shift-free link is the canonical difference of states. -/
theorem shift_free_is_canonical (Q : M2)
    (h : ∀ X Y C, step Q (X + C) (Y + C) = step Q X Y) (X Y : M2) : step Q X Y = Y - X := by
  simp [step, Link.carry, (shift_free_iff Q).1 h X]

/-- Changing each node's private axes only conjugates the link. -/
theorem private_axes (Q X Y g h : M2) (hg : gᴴ * g = 1) :
    step (h * Q * gᴴ) (g * X * gᴴ) (h * Y * hᴴ) = h * step Q X Y * hᴴ := by
  have e : h * Q * gᴴ * (g * X * gᴴ) * (h * Q * gᴴ)ᴴ = h * (Q * X * Qᴴ) * hᴴ := by
    simp only [conjTranspose_mul, conjTranspose_conjTranspose]
    calc _ = h * Q * (gᴴ * g) * X * (gᴴ * g) * (Qᴴ * hᴴ) := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hg]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  simp only [step, Link.carry, add_zero, e, Matrix.mul_sub, Matrix.sub_mul]

/-- A turn without tilt never changes the clock part (the trace) of a link. -/
theorem turn_keeps_clock (Q X Y : M2) (hQ : Qᴴ * Q = 1) :
    trace (step Q X Y) = trace Y - trace X := by
  simp only [step, Link.carry, add_zero, trace_sub]
  rw [trace_mul_comm, ← Matrix.mul_assoc, hQ, Matrix.one_mul]

/-- Tilting any number of nodes the same way into the extra dimensions, by any amounts, gives an
overlap that is a plain number: no turn. -/
theorem same_way_no_turn (B : M2) (hB : Bᴴ * B = 1) (c s c' s' : ℝ) :
    ((c' : ℂ) • (1 : M2))ᴴ * ((c : ℂ) • (1 : M2)) + ((s' : ℂ) • B)ᴴ * ((s : ℂ) • B)
      = ((c' * c + s' * s : ℝ) : ℂ) • (1 : M2) := by
  simp only [conjTranspose_smul, conjTranspose_one, Matrix.smul_mul, Matrix.mul_smul, hB,
    Matrix.one_mul, smul_smul, ← add_smul, Complex.star_def, Complex.conj_ofReal]
  push_cast; ring_nf

/-- Without extra dimensions orientations add nothing: in common axes the link is a plain difference. -/
theorem no_extra_dimensions (Ui Uj X Y : M2) (hj : Uj * Ujᴴ = 1) :
    Uj * step (Ujᴴ * Ui) X Y * Ujᴴ = Uj * Y * Ujᴴ - Ui * X * Uiᴴ := by
  have e : Uj * (Ujᴴ * Ui * X * (Ujᴴ * Ui)ᴴ) * Ujᴴ = Ui * X * Uiᴴ := by
    simp only [conjTranspose_mul, conjTranspose_conjTranspose]
    calc _ = (Uj * Ujᴴ) * Ui * X * Uiᴴ * (Uj * Ujᴴ) := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hj]; simp only [Matrix.one_mul, Matrix.mul_one]
  simp only [step, Link.carry, add_zero, Matrix.mul_sub, Matrix.sub_mul, e]

/-- The special origin: a delay is never shorter than the difference of the two states' sizes,
whatever the turn `R` is. -/
theorem size_bound {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (R : V →ₗᵢ[ℝ] V) (x y : V) :
    |‖y‖ - ‖x‖| ≤ ‖y - R x‖ := by
  simpa [R.norm_map] using abs_norm_sub_norm_le y (R x)

/-- Option C's circling has option E's form: the internal part of a link is a difference after a turn
by the phase difference. -/
theorem circle_is_turn (a b α β : ℝ) :
    Complex.abs (b * Complex.exp (β * Complex.I) - a * Complex.exp (α * Complex.I)) =
      Complex.abs (b - Complex.exp (((α - β : ℝ) : ℂ) * Complex.I) * a) := by
  have h : (b : ℂ) * Complex.exp (β * Complex.I) - a * Complex.exp (α * Complex.I) =
      Complex.exp (β * Complex.I) * (b - Complex.exp (((α - β : ℝ) : ℂ) * Complex.I) * a) := by
    have : Complex.exp (α * Complex.I) =
        Complex.exp (β * Complex.I) * Complex.exp (((α - β : ℝ) : ℂ) * Complex.I) := by
      rw [← Complex.exp_add]; congr 1; push_cast; ring
    rw [this]; ring
  rw [h, Complex.abs.map_mul, Complex.abs_exp_ofReal_mul_I, one_mul]

/-- Option C's turns always cancel around a triangle. -/
theorem circle_turns_close (α β γ : ℝ) :
    Complex.exp (((γ - α : ℝ) : ℂ) * Complex.I) * Complex.exp (((β - γ : ℝ) : ℂ) * Complex.I) *
      Complex.exp (((α - β : ℝ) : ℂ) * Complex.I) = 1 := by
  rw [← Complex.exp_add, ← Complex.exp_add, ← Complex.exp_zero]; congr 1; push_cast; ring

/-- The pairing of two halves, as a matrix. -/
def eps : M2 := !![0, 1; -1, 0]

/-- Compare orientations with the pairing of halves instead of the usual overlap. The overlap read
the other way is then `-Mᵀ`, and the two turns are inverse up to `det M`. Tilts are allowed. -/
theorem pairing_reciprocal (M : M2) : (eps * -Mᵀ) * (eps * M) = M.det • (1 : M2) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [eps, Matrix.mul_apply, Fin.sum_univ_two, Matrix.det_fin_two, Matrix.vecMul, dotProduct,
      Matrix.vecHead, Matrix.vecTail] <;> ring

/-- A node at rest whose orientation tilts along its own state between two ticks: its link to itself
has this determinant, which is never negative. `tilt_clock_pos_iff` says when it is above zero. -/
theorem tilt_runs_clock (l q : ℝ) (hq : q ≠ 0) :
    (step !![(q : ℂ), 0; 0, (q : ℂ)⁻¹] !![(l : ℂ), 0; 0, -(l : ℂ)] !![(l : ℂ), 0; 0, -(l : ℂ)]).det =
      ((l * (q⁻¹ - q) : ℝ) : ℂ) ^ 2 := by
  have h : (q : ℂ) ≠ 0 := by exact_mod_cast hq
  simp [step, Link.carry, Matrix.det_fin_two, Matrix.mul_apply, Fin.sum_univ_two,
    conjTranspose_apply, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail]
  field_simp; ring

/-- The tilt runs the clock exactly when the state is not zero and there is a tilt. At `q = 1` and
`q = -1` the block is carried unchanged. -/
theorem tilt_clock_pos_iff (l q : ℝ) (hq : q ≠ 0) :
    0 < (l * (q⁻¹ - q)) ^ 2 ↔ l ≠ 0 ∧ q ≠ 1 ∧ q ≠ -1 := by
  have h : q⁻¹ - q = 0 ↔ q = 1 ∨ q = -1 := by
    rw [← mul_self_eq_one_iff, sub_eq_zero]
    constructor
    · intro e; nth_rewrite 1 [← e]; exact inv_mul_cancel₀ hq
    · intro e; exact inv_eq_of_mul_eq_one_right e
  rw [sq_pos_iff, mul_ne_zero_iff, ne_eq (q⁻¹ - q), h, not_or]

end NodeOrientation

#print axioms NodeOrientation.step_canonical
#print axioms NodeOrientation.shift_change
#print axioms NodeOrientation.shift_free_iff
#print axioms NodeOrientation.shift_free_is_canonical
#print axioms NodeOrientation.private_axes
#print axioms NodeOrientation.turn_keeps_clock
#print axioms NodeOrientation.same_way_no_turn
#print axioms NodeOrientation.no_extra_dimensions
#print axioms NodeOrientation.size_bound
#print axioms NodeOrientation.circle_is_turn
#print axioms NodeOrientation.circle_turns_close
#print axioms NodeOrientation.pairing_reciprocal
#print axioms NodeOrientation.tilt_runs_clock
#print axioms NodeOrientation.tilt_clock_pos_iff
