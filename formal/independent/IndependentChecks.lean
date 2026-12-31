import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Independent checks, 2026-12-31. No imported project theorem is used. -/

open Matrix

/-- B-TEST-003-08. The natural-number statement of `unique_two_channel_match` in the
2026-12-31 source revision is false: k = 1 satisfies the equation by truncated subtraction. -/
theorem nat_channel_sieve_is_false :
    ¬ ∀ k : ℕ, 1 ≤ k → (2 * k - 2 = k ^ 2 - 2 ↔ k = 2) := by
  intro h
  have h1 : (1 : ℕ) = 2 := (h 1 le_rfl).1 (by norm_num)
  exact absurd h1 (by norm_num)

/-- B-TEST-003-09. Positivity alone is equivalent to λ ≤ 1/2; it does not select λ = 1/2. -/
theorem positivity_iff_le_half (lam : ℝ) :
    (∀ D T S : ℝ, 0 ≤ D ^ 2 + 2 * T ^ 2 + (1 - 2 * lam) * S ^ 2) ↔ lam ≤ 1 / 2 := by
  constructor
  · intro h
    linarith [h 0 0 1]
  · intro h D T S
    have hS : 0 ≤ (1 - 2 * lam) * S ^ 2 := mul_nonneg (by linarith) (sq_nonneg S)
    linarith [sq_nonneg D, sq_nonneg T]

/-- The conclusion of `positivity_boundary_pins_GR` follows without its positivity premise. -/
theorem gamma_one_without_positivity (lam : ℝ) (h : 1 - 2 * lam = 0) :
    lam ≤ 1 / 2 ∧ lam / (1 - lam) = 1 := by
  have h' : lam = 1 / 2 := by linarith
  subst h'
  norm_num

/-- λ = 0 satisfies positivity and gives γ = 0, so positivity permits a non-GR value. -/
theorem positivity_allows_gamma_zero :
    (∀ D T S : ℝ, 0 ≤ D ^ 2 + 2 * T ^ 2 + (1 - 2 * (0 : ℝ)) * S ^ 2) ∧
      (0 : ℝ) / (1 - 0) = 0 :=
  ⟨(positivity_iff_le_half 0).2 (by norm_num), by norm_num⟩

/-- B-TEST-003-10. If n rank-one legs close to a nonzero scalar clock interval
on k channels, then k ≤ n. No orthogonality, positivity or choice of basis is used. -/
theorem closed_loop_channel_bound {k n : ℕ} (ψ χ : Fin n → Fin k → ℂ) (T : ℂ) (hT : T ≠ 0)
    (h : ∑ i, vecMulVec (ψ i) (χ i) = T • (1 : Matrix (Fin k) (Fin k) ℂ)) : k ≤ n := by
  let W : Matrix (Fin k) (Fin n) ℂ := fun a i => ψ i a
  let V : Matrix (Fin n) (Fin k) ℂ := fun i b => T⁻¹ * χ i b
  have hWV : W * V = 1 := by
    ext a b
    have hab := congrFun (congrFun h a) b
    rw [Matrix.sum_apply] at hab
    simp only [vecMulVec_apply, Matrix.smul_apply, smul_eq_mul] at hab
    calc (W * V) a b = T⁻¹ * ∑ i, ψ i a * χ i b := by
          rw [Matrix.mul_apply, Finset.mul_sum]
          exact Finset.sum_congr rfl fun i _ => by simp only [W, V]; ring
      _ = (1 : Matrix (Fin k) (Fin k) ℂ) a b := by
          rw [hab, ← mul_assoc, inv_mul_cancel₀ hT, one_mul]
  have hk : (1 : Matrix (Fin k) (Fin k) ℂ).rank = k := by simp
  calc k = (W * V).rank := by rw [hWV, hk]
    _ ≤ W.rank := Matrix.rank_mul_le_left W V
    _ ≤ n := Matrix.rank_le_width W

/-- A two-leg pure radar echo between comoving clocks with nonzero duration needs k ≤ 2. -/
theorem pure_echo_channel_bound {k : ℕ} (ψ φ : Fin k → ℂ) (T : ℂ) (hT : T ≠ 0)
    (h : vecMulVec ψ (star ψ) + vecMulVec φ (star φ) =
      T • (1 : Matrix (Fin k) (Fin k) ℂ)) : k ≤ 2 := by
  apply closed_loop_channel_bound ![ψ, φ] ![star ψ, star φ] T hT
  simpa [Fin.sum_univ_two] using h

/-- The bound is sharp: k legs close on k channels. In particular a pure triangle closes
at k = 3, so triangle closure by itself does not exclude three channels. -/
theorem k_legs_close (k : ℕ) :
    ∑ i : Fin k, vecMulVec (Pi.single i (1 : ℂ)) (star (Pi.single i (1 : ℂ))) =
      (1 : Matrix (Fin k) (Fin k) ℂ) := by
  ext a b
  rw [Matrix.sum_apply]
  simp only [vecMulVec_apply, Pi.star_apply]
  by_cases hab : a = b
  · subst hab
    rw [Finset.sum_eq_single a]
    · simp
    · intro i _ hi
      simp [Pi.single_apply, Ne.symm hi]
    · simp
  · rw [Matrix.one_apply_ne hab]
    refine Finset.sum_eq_zero fun i _ => ?_
    by_cases hai : a = i
    · subst hai
      simp [Pi.single_apply, Ne.symm hab]
    · simp [Pi.single_apply, hai]

#print axioms nat_channel_sieve_is_false
#print axioms positivity_iff_le_half
#print axioms gamma_one_without_positivity
#print axioms positivity_allows_gamma_zero
#print axioms closed_loop_channel_bound
#print axioms pure_echo_channel_bound
#print axioms k_legs_close
