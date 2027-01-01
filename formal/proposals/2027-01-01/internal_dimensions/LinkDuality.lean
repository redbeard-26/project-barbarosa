import EmergentSpace
import InternalCircle

/-! Proposal, 2027-01-01. Outside the canonical model. Q01, Q02, Q04.
Links and nodes as two descriptions of one thing. A flash is a pair `(a, b)` of two-number columns. It
belongs to the node with Hermitian matrix `X` when `a = X b`. This is the plane of
`Herm2.basis_free_null_incidence` written in one chart. -/

noncomputable section

namespace LinkDuality

open Matrix

abbrev M2 := Matrix (Fin 2) (Fin 2) ℂ

/-- The canonical block as a matrix. -/
def toMat (X : Herm2) : M2 := !![(X.d00 : ℂ), X.d01; star X.d01, (X.d11 : ℂ)]

/-- A flash `(a, b)` belongs to node `X`. -/
def Meets (X : Herm2) (a b : Fin 2 → ℂ) : Prop := a = toMat X *ᵥ b

theorem row0 (X : Herm2) (b : Fin 2 → ℂ) : (toMat X *ᵥ b) 0 = X.d00 * b 0 + X.d01 * b 1 := by
  simp [toMat, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

theorem row1 (X : Herm2) (b : Fin 2 → ℂ) : (toMat X *ᵥ b) 1 = star X.d01 * b 0 + X.d11 * b 1 := by
  simp [toMat, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

/-! ### Two nodes fix one flash -/

/-- Two nodes share a flash exactly when the determinant of their difference is zero. -/
theorem share_flash_iff (X Y : Herm2) :
    (∃ a b : Fin 2 → ℂ, b ≠ 0 ∧ Meets X a b ∧ Meets Y a b) ↔ (Herm2.sub Y X).det = 0 := by
  have hd : ((Herm2.sub Y X).det : ℂ) = ((Y.d00 : ℂ) - X.d00) * ((Y.d11 : ℂ) - X.d11) -
      (Y.d01 - X.d01) * (star Y.d01 - star X.d01) := by
    rw [← star_sub]; simp [Herm2.det, Herm2.sub, ← Complex.mul_conj]
  constructor
  · rintro ⟨a, b, hb, hX, hY⟩
    have e : toMat X *ᵥ b = toMat Y *ᵥ b := hX.symm.trans hY
    have g0 := congrFun e 0
    have g1 := congrFun e 1
    rw [row0, row0] at g0
    rw [row1, row1] at g1
    by_contra hne
    have hne' : ((Herm2.sub Y X).det : ℂ) ≠ 0 := by exact_mod_cast hne
    apply hb
    ext i
    fin_cases i
    · show b 0 = 0
      apply (mul_eq_zero.mp (?_ : ((Herm2.sub Y X).det : ℂ) * b 0 = 0)).resolve_left hne'
      rw [hd]; linear_combination (-((Y.d11 : ℂ) - X.d11)) * g0 + (Y.d01 - X.d01) * g1
    · show b 1 = 0
      apply (mul_eq_zero.mp (?_ : ((Herm2.sub Y X).det : ℂ) * b 1 = 0)).resolve_left hne'
      rw [hd]; linear_combination (star Y.d01 - star X.d01) * g0 - ((Y.d00 : ℂ) - X.d00) * g1
  · intro h
    have h' : ((Y.d00 : ℂ) - X.d00) * ((Y.d11 : ℂ) - X.d11) -
      (Y.d01 - X.d01) * (star Y.d01 - star X.d01) = 0 := by rw [← hd, h]; simp
    have key : ∀ b : Fin 2 → ℂ, b ≠ 0 →
        ((Y.d00 : ℂ) - X.d00) * b 0 + (Y.d01 - X.d01) * b 1 = 0 →
        (star Y.d01 - star X.d01) * b 0 + ((Y.d11 : ℂ) - X.d11) * b 1 = 0 →
        ∃ a b : Fin 2 → ℂ, b ≠ 0 ∧ Meets X a b ∧ Meets Y a b := by
      intro b hb p q
      refine ⟨toMat X *ᵥ b, b, hb, rfl, ?_⟩
      funext i
      fin_cases i
      · show (toMat X *ᵥ b) 0 = (toMat Y *ᵥ b) 0
        rw [row0, row0]; linear_combination -p
      · show (toMat X *ᵥ b) 1 = (toMat Y *ᵥ b) 1
        rw [row1, row1]; linear_combination -q
    by_cases c : Y.d01 - X.d01 = 0
    · have c' : star Y.d01 - star X.d01 = 0 := by rw [← star_sub, c, star_zero]
      rw [c, zero_mul, sub_zero] at h'
      rcases mul_eq_zero.mp h' with z | z
      · refine key ![1, 0] (fun e => one_ne_zero (congrFun e 0)) ?_ ?_
        · simp [z]
        · simpa using c'
      · refine key ![0, 1] (fun e => one_ne_zero (congrFun e 1)) ?_ ?_
        · simpa using c
        · simp [z]
    · refine key ![Y.d01 - X.d01, -((Y.d00 : ℂ) - X.d00)] (fun e => c (congrFun e 0)) ?_ ?_
      · show ((Y.d00 : ℂ) - X.d00) * (Y.d01 - X.d01) + (Y.d01 - X.d01) * -((Y.d00 : ℂ) - X.d00) = 0
        ring
      · show (star Y.d01 - star X.d01) * (Y.d01 - X.d01) +
          ((Y.d11 : ℂ) - X.d11) * -((Y.d00 : ℂ) - X.d00) = 0
        linear_combination -h'

/-- If two different nodes share two flashes, the flashes are the same up to a factor. -/
theorem shared_flash_unique (X Y : Herm2) (hne : X ≠ Y) (a b a' b' : Fin 2 → ℂ)
    (hX : Meets X a b) (hY : Meets Y a b) (hX' : Meets X a' b') (hY' : Meets Y a' b') :
    b 0 * b' 1 = b 1 * b' 0 := by
  by_contra hc
  apply hne
  have e : toMat X *ᵥ b = toMat Y *ᵥ b := hX.symm.trans hY
  have e' : toMat X *ᵥ b' = toMat Y *ᵥ b' := hX'.symm.trans hY'
  have hc' : b 0 * b' 1 - b 1 * b' 0 ≠ 0 := sub_ne_zero.mpr hc
  have g0 := congrFun e 0
  have g1 := congrFun e 1
  have k0 := congrFun e' 0
  have k1 := congrFun e' 1
  rw [row0, row0] at g0 k0
  rw [row1, row1] at g1 k1
  have p : (X.d00 : ℂ) = Y.d00 := by
    apply mul_left_cancel₀ hc'; linear_combination b' 1 * g0 - b 1 * k0
  have q : X.d01 = Y.d01 := by
    apply mul_left_cancel₀ hc'; linear_combination b 0 * k0 - b' 0 * g0
  have r : (X.d11 : ℂ) = Y.d11 := by
    apply mul_left_cancel₀ hc'; linear_combination b 0 * k1 - b' 0 * g1
  ext1
  · exact_mod_cast p
  · exact_mod_cast r
  · exact q

/-! ### Two flashes fix one node -/

/-- When two flashes can meet: the columns of `A`, `B` hold the two flashes, and this says that each
one is light-like and that the pair fits together. -/
def CanMeet (A B : M2) : Prop := Bᴴ * A = Aᴴ * B

/-- Flashes of one node always satisfy the condition. -/
theorem node_flashes_can_meet (X : Herm2) (B : M2) : CanMeet (toMat X * B) B := by
  have hX : (toMat X)ᴴ = toMat X := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [toMat]
  rw [CanMeet, Matrix.conjTranspose_mul, hX, Matrix.mul_assoc]

/-- Two different flashes that can meet belong to exactly one node. -/
theorem two_flashes_fix_node (A B : M2) (hB : B.det ≠ 0) (h : CanMeet A B) :
    ∃! X : Herm2, toMat X * B = A := by
  have u : IsUnit B.det := isUnit_iff_ne_zero.mpr hB
  set M : M2 := A * B⁻¹ with hM
  have hMB : M * B = A := by rw [hM, Matrix.mul_assoc, Matrix.nonsing_inv_mul _ u, Matrix.mul_one]
  have uH : IsUnit (Bᴴ).det := by rw [Matrix.det_conjTranspose]; exact u.star
  have hH : Mᴴ = M := by
    have e : Bᴴ * Mᴴ * B = Bᴴ * M * B := by
      have l : Bᴴ * Mᴴ = Aᴴ := by rw [← Matrix.conjTranspose_mul, hMB]
      rw [l, Matrix.mul_assoc, hMB]; exact h.symm
    have e2 := congrArg (fun Z => (Bᴴ)⁻¹ * (Z * B⁻¹)) e
    simpa [Matrix.mul_assoc, Matrix.mul_nonsing_inv _ u, Matrix.nonsing_inv_mul_cancel_left _ _ uH]
      using e2
  have h00 := congrFun (congrFun hH 0) 0
  have h11 := congrFun (congrFun hH 1) 1
  have h10 := congrFun (congrFun hH 1) 0
  simp only [Matrix.conjTranspose_apply] at h00 h11 h10
  have mX : toMat ⟨(M 0 0).re, (M 1 1).re, M 0 1⟩ = M := by
    ext i j
    fin_cases i <;> fin_cases j
    · simpa [toMat] using (Complex.conj_eq_iff_re.mp h00)
    · simp [toMat]
    · simpa [toMat] using h10
    · simpa [toMat] using (Complex.conj_eq_iff_re.mp h11)
  refine ⟨⟨(M 0 0).re, (M 1 1).re, M 0 1⟩, by simpa [mX] using hMB, fun Y hY => ?_⟩
  have e : toMat Y = M := by
    rw [hM, ← hY, Matrix.mul_assoc, Matrix.mul_nonsing_inv _ u, Matrix.mul_one]
  have a := congrFun (congrFun e 0) 0
  have b := congrFun (congrFun e 1) 1
  have c := congrFun (congrFun e 0) 1
  simp [toMat] at a b c
  ext1
  · simp [← a]
  · simp [← b]
  · simp [← c]

/-! ### One kind of link in option C -/

/-- A particle's tick and light between particles are the same step with different parts. With `R` and
`S` zero the step is the particle's link to itself, and it is timelike while `v² < 1`. -/
theorem tick_is_timelike (v φ T : ℝ) (hT : 0 < T) (hv : v ^ 2 < 1) :
    0 < (InternalCircle.step v φ T 0 0).det := by
  rw [InternalCircle.own_clock]; have := pow_pos hT 2; nlinarith

/-- When the circling reaches the speed of light, the particle's link to itself is a light link. -/
theorem tick_at_light_speed (φ T : ℝ) : (InternalCircle.step 1 φ T 0 0).det = 0 := by
  rw [InternalCircle.own_clock]; ring

/-! ### Sides 3 and diagonals 4 are flat -/

/-- Four canonical states, a square folded along a diagonal. -/
def folded : Fin 4 → Herm2 :=
  ![⟨1 / 2, -1 / 2, 2⟩, ⟨-1 / 2, 1 / 2, ⟨0, 2⟩⟩, ⟨1 / 2, -1 / 2, -2⟩, ⟨-1 / 2, 1 / 2, ⟨0, -2⟩⟩]

/-- Their squared distances are 9 on the sides and 16 on the diagonals, so these numbers need no
curvature. -/
theorem sides3_diagonals4_flat :
    (∀ i : Fin 4, (Herm2.sub (folded (i + 1)) (folded i)).det = -9) ∧
      (Herm2.sub (folded 2) (folded 0)).det = -16 ∧
      (Herm2.sub (folded 3) (folded 1)).det = -16 := by
  refine ⟨fun i => ?_, ?_, ?_⟩
  · fin_cases i <;> simp [folded, Herm2.sub, Herm2.det, Complex.normSq_apply] <;> norm_num
  · simp [folded, Herm2.sub, Herm2.det, Complex.normSq_apply]; norm_num
  · simp [folded, Herm2.sub, Herm2.det, Complex.normSq_apply]; norm_num

end LinkDuality

#print axioms LinkDuality.share_flash_iff
#print axioms LinkDuality.shared_flash_unique
#print axioms LinkDuality.node_flashes_can_meet
#print axioms LinkDuality.two_flashes_fix_node
#print axioms LinkDuality.tick_is_timelike
#print axioms LinkDuality.tick_at_light_speed
#print axioms LinkDuality.sides3_diagonals4_flat
