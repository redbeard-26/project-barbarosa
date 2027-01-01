import EmergentSpace

/-! Proposal, 2027-01-01. Outside the canonical model. Q02, Q04, Q11.
Rule for adding paths. Along a link with delay `T`, both numbers of a flash turn by `Ω T`, where `Ω` is
the rate of the source's clock. The receiver adds the flashes of all paths and then forms the canonical
matrix `Herm2.pureLink`. -/

noncomputable section

namespace PathPhase

/-- Turn of a flash along a link with delay `T`. -/
def turn (Ω T : ℝ) : ℂ := Complex.exp ((Ω * T : ℝ) * Complex.I)

/-- Turns along a path multiply, so a path counts only through its total delay. -/
theorem turn_add (Ω S T : ℝ) : turn Ω S * turn Ω T = turn Ω (S + T) := by
  rw [turn, turn, turn, ← Complex.exp_add]; congr 1; push_cast; ring

theorem turn_path (Ω : ℝ) (l : List ℝ) : (l.map (turn Ω)).prod = turn Ω l.sum := by
  induction l with
  | nil => simp [turn]
  | cons a l ih => rw [List.map_cons, List.prod_cons, ih, List.sum_cons, turn_add]

theorem turn_normSq (Ω T : ℝ) : Complex.normSq (turn Ω T) = 1 := by
  rw [turn, Complex.normSq_eq_abs, Complex.abs_exp_ofReal_mul_I]; norm_num

/-- One path alone: the turn cannot be seen in the received matrix. -/
theorem single_path_hides_turn (Ω T : ℝ) (a b : ℂ) :
    Herm2.pureLink (turn Ω T * a) (turn Ω T * b) = Herm2.pureLink a b := by
  have h := turn_normSq Ω T
  have h' : turn Ω T * (starRingEnd ℂ) (turn Ω T) = 1 := by rw [Complex.mul_conj, h]; simp
  ext1
  · simp [Herm2.pureLink, h]
  · simp [Herm2.pureLink, h]
  · simp only [Herm2.pureLink, star_mul', Complex.star_def]
    linear_combination (a * (starRingEnd ℂ) b) * h'

/-- Two paths whose delays differ by half a turn cancel: nothing arrives. -/
theorem half_turn_cancels (Ω T : ℝ) (hΩ : Ω ≠ 0) (a b : ℂ) :
    Herm2.pureLink (turn Ω T * a + turn Ω (T + Real.pi / Ω) * a)
      (turn Ω T * b + turn Ω (T + Real.pi / Ω) * b) = ⟨0, 0, 0⟩ := by
  have h : turn Ω (T + Real.pi / Ω) = -turn Ω T := by
    rw [← turn_add]
    have : turn Ω (Real.pi / Ω) = -1 := by
      rw [turn, mul_div_cancel₀ _ hΩ, Complex.exp_pi_mul_I]
    rw [this]; ring
  rw [h]; simp [Herm2.pureLink]

/-- Adding the received matrices instead of the flashes can never cancel: the clock part only grows. -/
theorem matrices_never_cancel (a b c d : ℂ) :
    (Herm2.pureLink a b).d00 + (Herm2.pureLink c d).d00 = 0 → a = 0 ∧ c = 0 := by
  intro h
  simp only [Herm2.pureLink] at h
  have h1 := Complex.normSq_nonneg a
  have h2 := Complex.normSq_nonneg c
  exact ⟨Complex.normSq_eq_zero.mp (by linarith), Complex.normSq_eq_zero.mp (by linarith)⟩

end PathPhase

#print axioms PathPhase.turn_path
#print axioms PathPhase.single_path_hides_turn
#print axioms PathPhase.half_turn_cancels
#print axioms PathPhase.matrices_never_cancel
