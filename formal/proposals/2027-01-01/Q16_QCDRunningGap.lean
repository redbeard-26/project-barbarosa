/-
  Project Barbarosa — Q16 Proposal (Pure Lean 4 Core, Zero Mathlib)
  Title: 2-Loop QCD Beta Coefficient (β₁ = 102 - (38/3) N_f) Exact Casimir Proof,
         Banks–Zaks Conformal Window Thresholds (9 ≤ N_f ≤ 16),
         and Standard Model Non-Fixed-Point Bound

  Question: Q16 (Why is the strong force strong? QCD running & confinement scale)
  Extends: Module26_QCDAsymptoticFreedomAndCasimirCore.lean (1-loop β₀, SU(3)_c Casimirs)
  Path: formal/proposals/2027-01-01/Q16_QCDRunningGap.lean

  Axiom Firewall Status:
  - DRAFT (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Verify via https://live.lean-lang.org/

  Explicit Firewall Boundary (what is NOT proved here):
  - Does NOT derive SU(3)_c Yang–Mills loop Feynman diagrams from Axioms 1–3.
  - Does NOT derive the empirical inputs α_s(M_Z) ≈ 0.1180 or Λ_QCD ≈ 200 MeV.
  - Does NOT derive the nonperturbative Yang–Mills mass gap, flux-tube string
    tension σ, or the true nonperturbative lower edge of the conformal window.
-/

namespace ProjectBarbarosa.Q16Proposal

/-!
  Part A — SU(3)_c Casimir Inputs (matching Module 26 Part 26A)
  Scaled by integer denominators to stay strictly in Int.
-/

/-- Number of colors N_c = 3 (matching Module 26 / Stab_{G2}(J) = SU(3)_c). -/
def nColor : Int := 3

/-- Adjoint Casimir C_A = N_c = 3. -/
def casimirA : Int := nColor

/-- Fundamental Casimir C_F = (N_c^2 - 1) / (2 * N_c) = 4/3 as (num, den). -/
def casimirFNum : Int := 4
def casimirFDen : Int := 3

/-- Dynkin index T_F = 1/2 as (num, den). -/
def dynkinTNum : Int := 1
def dynkinTDen : Int := 2

/-!
  Part B — 1-Loop Coefficient β₀ (scaled by 3, mirroring Module 26)
  and Exact 2-Loop Coefficient β₁ (scaled by 3 and by 6)

  Standard 2-loop QCD beta function (Caswell 1974; Jones 1974):
    β₀ = (11/3) C_A - (4/3) T_F N_f
    β₁ = (34/3) C_A² - (20/3) C_A T_F N_f - 4 C_F T_F N_f

  Multiplying by 6 eliminates every denominator simultaneously:
    6 β₁ = 68 C_A² - 40 C_A T_F N_f - 24 C_F T_F N_f
  For N_c = 3 (C_A = 3, C_F = 4/3, T_F = 1/2):
    6 β₁ = 612 - 76 N_f = 2 * (306 - 38 N_f)
    3 β₁ = 306 - 38 N_f
-/

/-- 3 * β₀ = 33 - 2 * N_f (matches Module26.beta0Scaled3). -/
def beta0Scaled3 (nF : Int) : Int :=
  33 - 2 * nF

/-- 6 * β₁ constructed directly from exact SU(3)_c Casimir terms (ground integer divisions):
    6 * ((34/3)*C_A² - (20/3)*C_A*T_F*N_f - 4*C_F*T_F*N_f). -/
def beta1FromCasimirs6 (nF : Int) : Int :=
  68 * (casimirA * casimirA)
  - ((40 * casimirA * dynkinTNum) / dynkinTDen) * nF
  - ((24 * casimirFNum * dynkinTNum) / (casimirFDen * dynkinTDen)) * nF

/-- Exact 6 * β₁ in reduced integer form. -/
def beta1Scaled6 (nF : Int) : Int :=
  612 - 76 * nF

/-- Exact 3 * β₁ = 306 - 38 * N_f. -/
def beta1Scaled3 (nF : Int) : Int :=
  306 - 38 * nF

/-- Theorem 1: Cross-multiplied SU(3)_c Casimir derivation of 6 * β₁ matches
    612 - 76 * N_f identically for all integer N_f (zero truncation). -/
theorem beta1_casimir_matches_scaled6 (nF : Int) :
    beta1FromCasimirs6 nF = beta1Scaled6 nF := by
  unfold beta1FromCasimirs6 beta1Scaled6 casimirA nColor
         casimirFNum casimirFDen dynkinTNum dynkinTDen
  change 612 - 60 * nF - 16 * nF = 612 - 76 * nF
  omega

/-- Theorem 2: Exact factor-of-2 reduction 6 * β₁ = 2 * (3 * β₁). -/
theorem beta1_scaled6_eq_twice_scaled3 (nF : Int) :
    beta1Scaled6 nF = 2 * beta1Scaled3 nF := by
  simp only [beta1Scaled6, beta1Scaled3]
  omega

/-- Theorem 3: Exact decomposition of the 2-loop fermion screening term:
    3 * (20/3 * C_A * T_F) = 30, 3 * (4 * C_F * T_F) = 8, total = 38. -/
theorem beta1_fermion_coeff_split :
    (30 : Int) + 8 = 38 ∧ 3 * (34 * 3) = (306 : Int) := by
  decide

/-!
  Part C — Sign Thresholds of β₁ and Exact 2-Loop Banks–Zaks Conformal Window
-/

/-- Theorem 4: 2-loop coefficient β₁ > 0 if and only if N_f ≤ 8. -/
theorem beta1_pos_iff (nF : Int) :
    beta1Scaled3 nF > 0 ↔ nF ≤ 8 := by
  simp only [beta1Scaled3]
  omega

/-- Theorem 5: 2-loop coefficient β₁ < 0 if and only if N_f ≥ 9. -/
theorem beta1_neg_iff (nF : Int) :
    beta1Scaled3 nF < 0 ↔ 9 ≤ nF := by
  simp only [beta1Scaled3]
  omega

/-- Theorem 6 (Main Q16 Gap Theorem — Exact Banks–Zaks Window):
    A perturbative 2-loop Banks–Zaks IR fixed point (β₀ > 0 ∧ β₁ < 0) exists
    if and only if 9 ≤ N_f ≤ 16. -/
theorem banks_zaks_window_iff (nF : Int) :
    (beta0Scaled3 nF > 0 ∧ beta1Scaled3 nF < 0) ↔ (9 ≤ nF ∧ nF ≤ 16) := by
  simp only [beta0Scaled3, beta1Scaled3]
  omega

/-- Theorem 7 (Standard Model Confinement-Regime Bound):
    For every N_f ≤ 6 (all physical SM flavor counts N_f = 3, 4, 5, 6),
    both β₀ > 0 and β₁ > 0: no perturbative 2-loop IR fixed point exists,
    and the 2-loop term reinforces 1-loop running toward IR strong coupling. -/
theorem sm_no_bz_fixed_point (nF : Int) (h : nF ≤ 6) :
    beta0Scaled3 nF > 0 ∧ beta1Scaled3 nF > 0 := by
  simp only [beta0Scaled3, beta1Scaled3]
  omega

/-- Theorem 8: Concrete 2-loop witnesses across SM, BZ threshold, and AF loss.
    - N_f = 3  (below charm):    3 β₁ =  192  (β₁ = 64)
    - N_f = 4  (below bottom):   3 β₁ =  154  (β₁ = 154/3)
    - N_f = 5  (at M_Z):         3 β₁ =  116  (β₁ = 116/3)
    - N_f = 6  (above top):      3 β₁ =   78  (β₁ = 26)
    - N_f = 8  (last β₁ > 0):    3 β₁ =    2  (β₁ = 2/3)
    - N_f = 9  (first BZ):       3 β₁ =  -36  (β₁ = -12)
    - N_f = 16 (last BZ / AF):   3 β₁ = -302  (β₁ = -302/3)
    - N_f = 17 (first IR-free):  3 β₁ = -340  (β₁ = -340/3) -/
theorem two_loop_flavor_witnesses :
    beta1Scaled3 3 = 192 ∧
    beta1Scaled3 4 = 154 ∧
    beta1Scaled3 5 = 116 ∧
    beta1Scaled3 6 = 78 ∧
    beta1Scaled3 8 = 2 ∧
    beta1Scaled3 9 = -36 ∧
    beta1Scaled3 16 = -302 ∧
    beta1Scaled3 17 = -340 := by
  decide

/-- Theorem 9: Adding quark flavors strictly decreases β₁. -/
theorem more_flavors_weakens_beta1 (n1 n2 : Int) (h : n1 < n2) :
    beta1Scaled3 n2 < beta1Scaled3 n1 := by
  simp only [beta1Scaled3]
  omega

/-!
  Part D — Cross-Multiplied Banks–Zaks Fixed-Point Ordering
  In the conformal window 9 ≤ N_f ≤ 16, the 2-loop IR fixed point is:
    α_s* / (4π) = -β₀ / β₁ = (3 β₀) / (-3 β₁) > 0.
  Because 3 β₀ = 33 - 2 N_f strictly decreases and (-3 β₁) = 38 N_f - 306
  strictly increases with N_f, the fixed-point coupling α_s*(N_f) strictly
  decreases as N_f rises from 9 (strong) to 16 (weakly coupled).
-/

/-- Numerator of α_s*(N_f) / (4π) = bzNum(N_f) / bzDen(N_f). -/
def bzNum (nF : Int) : Int := beta0Scaled3 nF

/-- Denominator of α_s*(N_f) / (4π) = bzNum(N_f) / bzDen(N_f). -/
def bzDen (nF : Int) : Int := -beta1Scaled3 nF

/-- Theorem 10: Inside the Banks–Zaks window, both numerator and denominator
    of the fixed-point coupling ratio are strictly positive. -/
theorem bz_fixed_point_pos (nF : Int) (hlo : 9 ≤ nF) (hhi : nF ≤ 16) :
    bzNum nF > 0 ∧ bzDen nF > 0 := by
  simp only [bzNum, bzDen, beta0Scaled3, beta1Scaled3]
  omega

/-- Theorem 11 (Cross-multiplied monotonicity of α_s*(N_f)):
    For any n1 < n2 in [9, 16], bzNum(n2) / bzDen(n2) < bzNum(n1) / bzDen(n1).
    Proved purely in Int arithmetic via numerator decrease & denominator increase. -/
theorem bz_fixed_point_strictly_decreases (n1 n2 : Int)
    (h1 : 9 ≤ n1) (h2 : n1 < n2) (h3 : n2 ≤ 16) :
    bzNum n2 * bzDen n1 < bzNum n1 * bzDen n2 := by
  have hnum_lt : bzNum n2 < bzNum n1 := by
    simp only [bzNum, beta0Scaled3]; omega
  have hden_lt : bzDen n1 < bzDen n2 := by
    simp only [bzDen, beta1Scaled3]; omega
  have hnum2_pos : 0 < bzNum n2 := by
    simp only [bzNum, beta0Scaled3]; omega
  have hden1_pos : 0 < bzDen n1 := by
    simp only [bzDen, beta1Scaled3]; omega
  have step1 : bzNum n2 * bzDen n1 < bzNum n1 * bzDen n1 :=
    Int.mul_lt_mul_of_pos_right hnum_lt hden1_pos
  have step2 : bzNum n1 * bzDen n1 < bzNum n1 * bzDen n2 :=
    Int.mul_lt_mul_of_pos_left hden_lt (Int.lt_trans hnum2_pos hnum_lt)
  exact Int.lt_trans step1 step2

/-- Theorem 12: Concrete endpoint contrast between lower edge (N_f = 9) and
    upper edge (N_f = 16) of the 2-loop Banks–Zaks window:
      N_f = 9  => α_s* / (4π) = 15 / 36  = 5 / 12
      N_f = 16 => α_s* / (4π) =  1 / 302
    Cross-multiplied: 1 * 36 = 36 < 4530 = 15 * 302 (factor > 125×). -/
theorem bz_endpoints_contrast :
    bzNum 9 = 15 ∧ bzDen 9 = 36 ∧
    bzNum 16 = 1 ∧ bzDen 16 = 302 ∧
    125 * (bzNum 16 * bzDen 9) < bzNum 9 * bzDen 16 := by
  decide

/-!
  Axiom Firewall Audit Commands (verify standard axioms only in live Lean 4 kernel)
-/
#print axioms beta1_casimir_matches_scaled6
#print axioms beta1_scaled6_eq_twice_scaled3
#print axioms beta1_fermion_coeff_split
#print axioms beta1_pos_iff
#print axioms beta1_neg_iff
#print axioms banks_zaks_window_iff
#print axioms sm_no_bz_fixed_point
#print axioms two_loop_flavor_witnesses
#print axioms more_flavors_weakens_beta1
#print axioms bz_fixed_point_pos
#print axioms bz_fixed_point_strictly_decreases
#print axioms bz_endpoints_contrast

end ProjectBarbarosa.Q16Proposal
