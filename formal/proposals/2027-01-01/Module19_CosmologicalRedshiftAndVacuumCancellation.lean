/-
  Project Barbarosa — Canonical Lean 4 Formalization
  Module 19: Adjugate FLRW Redshift Law, Uniform Vacuum Offset Cancellation
             & Horizon Positivity Floor Scaling (Pure Lean 4 Core Mirror of Module 9D–9E)
  Targets: Q05 (Cosmological Expansion / FLRW Redshift, 3/10)
           and Q06 (Vacuum Energy / Cosmological Constant, 3/10)


  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/.
  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Homogeneous trace-reversed Schur factor u(T), Lorentzian conformal kinetic
      sign, and inhomogeneous EW/QCD condensate immunity remain explicit open
      physical inputs, NOT claimed as derived from primitive substrate T.
-/


namespace ProjectBarbarosa.Module19


/-! ## Part 19A (Q05): Adjugate FLRW Scale Factor, Monotonicity & Lemaître Redshift -/


/-- Numerator of emergent FLRW scale factor a(n/d) = (d + n) / (d - n). -/
def flrwNum (n d : Int) : Int := d + n


/-- Denominator of emergent FLRW scale factor a(n/d) = (d + n) / (d - n). -/
def flrwDen (n d : Int) : Int := d - n


/-- Strict positivity of both numerator and denominator for sub-unity Schur factor |n| < d. -/
theorem flrw_scale_pos (n d : Int) (hlo : -d < n) (hhi : n < d) :
    0 < flrwNum n d ∧ 0 < flrwDen n d := by
  unfold flrwNum flrwDen
  omega


/-- Strict monotonicity of the adjugate scale factor a(u) = (1 + u)/(1 - u):
    for two sub-unity rational factors n1/d1 < n2/d2 (cross-multiplied),
    we have a(u1) < a(u2) cross-multiplied. -/
theorem flrw_scale_strictly_increasing (n1 d1 n2 d2 : Int)
    (hlt : n1 * d2 < n2 * d1) :
    flrwNum n1 d1 * flrwDen n2 d2 < flrwNum n2 d2 * flrwDen n1 d1 := by
  unfold flrwNum flrwDen
  have hdiff :
      (d2 + n2) * (d1 - n1) - (d1 + n1) * (d2 - n2) =
        2 * (n2 * d1 - n1 * d2) := by
    simp [Int.mul_sub, Int.add_mul, Int.sub_mul, Int.mul_add]
    omega
  omega


/-- Exact concrete redshift witness: u_emit = 1/5 (a = 3/2) to u_recv = 1/2 (a = 3)
    yields exact redshift factor 1 + z = a_recv / a_emit = 2 (z = 1). -/
theorem flrw_redshift_witness_z_eq_1 :
    flrwNum 1 2 * flrwDen 1 5 = 2 * (flrwNum 1 5 * flrwDen 1 2) := by
  unfold flrwNum flrwDen
  decide


/-- Cross-multiplied Lemaître redshift identity from constant comoving radar radius R:
    if dT_emit * (d_e - n_e) = R * (d_e + n_e) and dT_recv * (d_r - n_r) = R * (d_r + n_r),
    then dT_recv / dT_emit = a_recv / a_emit identically. -/
theorem flrw_lemaitre_redshift_cross (R dTe dTr ne de nr dr : Int)
    (he : dTe * flrwDen ne de = R * flrwNum ne de)
    (hr : dTr * flrwDen nr dr = R * flrwNum nr dr) :
    dTr * flrwNum ne de * flrwDen nr dr = dTe * flrwNum nr dr * flrwDen ne de := by
  calc
    dTr * flrwNum ne de * flrwDen nr dr
        = (dTr * flrwDen nr dr) * flrwNum ne de := by
            simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    _ = (R * flrwNum nr dr) * flrwNum ne de := by rw [hr]
    _ = (R * flrwNum ne de) * flrwNum nr dr := by
            simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    _ = (dTe * flrwDen ne de) * flrwNum nr dr := by rw [← he]
    _ = dTe * flrwNum nr dr * flrwDen ne de := by
            simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]


/-! ## Part 19B (Q06): Uniform Vacuum Offset Cancellation & Horizon Positivity Floor -/


/-- Pure-core integer representation of a 2x2 Hermitian interrogation matrix H₂(ℂ). -/
structure Herm2Int where
  d00 : Int
  d11 : Int
  re01 : Int
  im01 : Int
deriving Repr, DecidableEq


/-- Uniform vacuum baseline shift H ↦ H + E_vac I₂. -/
def shiftVac (eVac : Int) (x : Herm2Int) : Herm2Int :=
  ⟨x.d00 + eVac, x.d11 + eVac, x.re01, x.im01⟩


/-- Relational event difference Δ_BA = X_B - X_A. -/
def diff (b a : Herm2Int) : Herm2Int :=
  ⟨b.d00 - a.d00, b.d11 - a.d11, b.re01 - a.re01, b.im01 - a.im01⟩


/-- Theorem (Q06): Any uniform vacuum baseline offset E_vac cancels identically
    in every relational event difference (including E_vac = 10^12 or 10^120). -/
theorem uniform_vacuum_offset_cancels (eVac : Int) (b a : Herm2Int) :
    diff (shiftVac eVac b) (shiftVac eVac a) = diff b a := by
  unfold diff shiftVac
  cases b
  cases a
  simp
  omega


/-- Concrete huge-offset witness: E_vac = 10^12 cancels identically. -/
theorem huge_vacuum_offset_witness :
    diff (shiftVac 1000000000000 ⟨12, 30, 5, -7⟩) (shiftVac 1000000000000 ⟨10, 22, 1, -3⟩) =
      ⟨2, 8, 4, -4⟩ := by
  decide


/-- Horizon positivity floor scaling: if λ_min(R_H) * R_H² = c, then doubling the
    causal horizon radius R_H ↦ 2 * R_H reduces λ_min by an exact factor of 4. -/
theorem horizon_floor_double_radius_quarters_lambda (lam1 lam2 rH : Int)
    (hr : 0 < rH)
    (h1 : lam1 * (rH * rH) = lam2 * ((2 * rH) * (2 * rH))) :
    lam1 = 4 * lam2 := by
  have hr2_pos : 0 < rH * rH := Int.mul_pos hr hr
  have hr2_ne : rH * rH ≠ 0 := Int.ne_of_gt hr2_pos
  have h2 : lam1 * (rH * rH) = (4 * lam2) * (rH * rH) := by
    calc
      lam1 * (rH * rH) = lam2 * ((2 * rH) * (2 * rH)) := h1
      _ = (4 * lam2) * (rH * rH) := by
            simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  exact Int.eq_of_mul_eq_mul_right hr2_ne h2


/-- Lunar Laser Ranging zero-drift balance: if effective stiffness load
    K = (rho_m + rho_floor) * R_H² is conserved across two eras, drift K2 - K1 = 0. -/
theorem llr_zero_drift_balance (k1 k2 : Int) (h : k1 = k2) :
    k2 - k1 = 0 := by
  omega


/-! ## Axiom Firewall Audit Commands -/


#print axioms flrw_scale_pos
#print axioms flrw_scale_strictly_increasing
#print axioms flrw_redshift_witness_z_eq_1
#print axioms flrw_lemaitre_redshift_cross
#print axioms uniform_vacuum_offset_cancels
#print axioms huge_vacuum_offset_witness
#print axioms horizon_floor_double_radius_quarters_lambda
#print axioms llr_zero_drift_balance


end ProjectBarbarosa.Module19
