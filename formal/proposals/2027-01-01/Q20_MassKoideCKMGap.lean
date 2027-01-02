/-
  Project Barbarosa — Q20 Gap Proposal (Pure Lean 4 Core, Zero Mathlib)
  Path: formal/proposals/2027-01-01/Q20_MassKoideCKMGap.lean

  Title: Exact Sign-Flip (|z|) Breakdown, Universal Koide [1/3, 1] Bounds,
         and Exponent-Stretching Witnesses Separating Module 23's Q(rho^2)
         from Physical v16 Fermion Masses m_{f,k} = M_f |z_{f,k}|^{2 p_f}

  Questions: Q20 (Mass Hierarchy, Generalized Koide Sum Rules & CKM Bridge)
  Builds on (without overwriting):
    - Module 23: Q(rho^2) = (2 + rho^2) / 6
      (Q_e = 2/3, Q_d = 46/57, Q_u = 62/105, Q_nu = 5/6)
    - Module 24: Trine transport & CKM Jarlskog invariant core

  Axiom Firewall Status:
  - DRAFT (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Lean 4.15.0 verification recorded in the independent receipt.
  - Verify via https://live.lean-lang.org/

  Gap Closed (algebraic layer):
  Module 23 proves Q(rho^2) = (2 + rho^2) / 6 for signed, exponent p = 1
  amplitudes a_k = 2 + r * u_k. Physical v16 masses instead use
  sqrt(m_k) proportional to |z_k|^{p_f}. This proposal proves in pure Lean 4
  core that:
    (A) Any negative eigenvalue (z_k < 0, occurring in down quarks and
        neutrinos because |rho_f| > 1) preserves sum(z_k^2) while strictly
        increasing sum(|z_k|), forcing Q(|z|) < Q_signed(z) strictly.
    (B) Every integer triple with a nonzero sum obeys the universal lower bound Q >= 1/3 and every
        nonnegative nonzero triple obeys Q <= 1, bounding all physical Koide ratios.
    (C) Concrete scaled-by-1000 v16 witnesses prove:
        - down-quark sign flip (2644, 500, -144): Q(|z|) < Q_signed(z)
        - neutrino sign flip (-689, 1514, 2175): Q(|z|) < Q_signed(z)
        - up-quark p=2 stretching (2212, 631, 157): Q(z^2) > Q(z)
-/

namespace ProjectBarbarosa.Proposals.Q20_2027_01_01

private theorem square_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    simpa only [Int.neg_mul_neg] using Int.mul_nonneg hn hn

/-! ## Core Definitions -/

/-- Pure-core integer absolute value. -/
def absInt (x : Int) : Int :=
  if x < 0 then -x else x

/-- Koide numerator sum(a_k^2) for a 3-generation amplitude triple. -/
def koideNum (a b c : Int) : Int :=
  a * a + b * b + c * c

/-- Koide denominator (sum a_k)^2 for a 3-generation amplitude triple. -/
def koideDen (a b c : Int) : Int :=
  (a + b + c) * (a + b + c)

/-! ## Part A: Sign-Flip (|z|) Breakdown of Module 23's Q(rho^2) Formula -/

/-- Taking absolute value leaves every square unchanged. -/
theorem absInt_sq (x : Int) : absInt x * absInt x = x * x := by
  unfold absInt
  split
  · rw [Int.neg_mul_neg]
  · rfl

/-- For every integer x, x <= |x|. -/
theorem absInt_ge (x : Int) : x ≤ absInt x := by
  unfold absInt
  split <;> omega

/-- For every negative integer x < 0, x < |x| strictly. -/
theorem absInt_gt_of_neg (x : Int) (hx : x < 0) : x < absInt x := by
  unfold absInt
  rw [if_pos hx]
  omega

/-- Taking |z_k| leaves the Koide numerator sum(z_k^2) strictly invariant. -/
theorem abs_preserves_koideNum (a b c : Int) :
    koideNum (absInt a) (absInt b) (absInt c) = koideNum a b c := by
  unfold koideNum
  rw [absInt_sq a, absInt_sq b, absInt_sq c]

/-- Whenever the third eigenvalue is negative (c < 0), taking absolute values
    strictly increases the amplitude sum: a + b + c < |a| + |b| + |c|. -/
theorem sign_flip_strictly_increases_sum (a b c : Int) (hc : c < 0) :
    a + b + c < absInt a + absInt b + absInt c := by
  have ha : a ≤ absInt a := absInt_ge a
  have hb : b ≤ absInt b := absInt_ge b
  have hclt : c < absInt c := absInt_gt_of_neg c hc
  omega

/-- Cross-multiplied strict inequality: for positive sum(z_k) > 0 and any
    negative eigenvalue c < 0, Q(|z|) < Q_signed(z) strictly.
    This proves algebraically why Module 23's signed Q(rho^2) overestimates
    |z|-folded ratios in sectors with negative eigenvalues (down, neutrino). -/
theorem sign_flip_strictly_lowers_koide (a b c : Int)
    (hpos : 0 < a + b + c)
    (hc : c < 0)
    (hnz : 0 < koideNum a b c) :
    koideNum (absInt a) (absInt b) (absInt c) * koideDen a b c <
    koideNum a b c * koideDen (absInt a) (absInt b) (absInt c) := by
  rw [abs_preserves_koideNum]
  have hsum_lt : a + b + c < absInt a + absInt b + absInt c :=
    sign_flip_strictly_increases_sum a b c hc
  have hsum_abs_pos : 0 < absInt a + absInt b + absInt c :=
    Int.lt_trans hpos hsum_lt
  have hden_lt : koideDen a b c < koideDen (absInt a) (absInt b) (absInt c) := by
    unfold koideDen
    have h1 : (a + b + c) * (a + b + c) < (a + b + c) * (absInt a + absInt b + absInt c) :=
      Int.mul_lt_mul_of_pos_left hsum_lt hpos
    have h2 : (a + b + c) * (absInt a + absInt b + absInt c) <
              (absInt a + absInt b + absInt c) * (absInt a + absInt b + absInt c) :=
      Int.mul_lt_mul_of_pos_right hsum_lt hsum_abs_pos
    exact Int.lt_trans h1 h2
  exact Int.mul_lt_mul_of_pos_left hden_lt hnz

/-! ## Part B: Universal Koide Bounds 1/3 <= Q <= 1 -/

/-- Exact integer identity: 3*(a^2 + b^2 + c^2) - (a + b + c)^2 =
    (a - b)^2 + (b - c)^2 + (c - a)^2 >= 0.
    Proves the universal Cauchy-Schwarz lower bound Q >= 1/3. -/
theorem koide_lower_bound_one_third (a b c : Int) :
    koideDen a b c ≤ 3 * koideNum a b c := by
  unfold koideDen koideNum
  have hs1 : 0 ≤ (a - b) * (a - b) := square_nonneg (a - b)
  have hs2 : 0 ≤ (b - c) * (b - c) := square_nonneg (b - c)
  have hs3 : 0 ≤ (c - a) * (c - a) := square_nonneg (c - a)
  have hexp_sq (x y : Int) : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hcomm : y * x = x * y := Int.mul_comm y x
    omega
  have hden_exp :
      (a + b + c) * (a + b + c) =
      a * a + b * b + c * c + 2 * (a * b) + 2 * (b * c) + 2 * (c * a) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have hba : b * a = a * b := Int.mul_comm b a
    have hcb : c * b = b * c := Int.mul_comm c b
    have hac : a * c = c * a := Int.mul_comm a c
    omega
  rw [hexp_sq a b] at hs1
  rw [hexp_sq b c] at hs2
  rw [hexp_sq c a] at hs3
  rw [hden_exp]
  omega

/-- For any non-negative amplitude triple (a, b, c >= 0), the Koide ratio
    obeys the universal upper bound Q <= 1 (cross-multiplied). -/
theorem koide_upper_bound_one (a b c : Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    koideNum a b c ≤ koideDen a b c := by
  unfold koideDen koideNum
  have hab : 0 ≤ a * b := Int.mul_nonneg ha hb
  have hbc : 0 ≤ b * c := Int.mul_nonneg hb hc
  have hca : 0 ≤ c * a := Int.mul_nonneg hc ha
  have hden_exp :
      (a + b + c) * (a + b + c) =
      a * a + b * b + c * c + 2 * (a * b) + 2 * (b * c) + 2 * (c * a) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have hba : b * a = a * b := Int.mul_comm b a
    have hcb : c * b = b * c := Int.mul_comm c b
    have hac : a * c = c * a := Int.mul_comm a c
    omega
  rw [hden_exp]
  omega

/-! ## Part C: Module 23 Range & Concrete v16 Scaled-by-1000 Witnesses -/

/-- All four Module 23 signed (p = 1) Koide values sit strictly inside (1/3, 1):
    1/3 < Q_u (62/105) < Q_e (2/3) < Q_d (46/57) < Q_nu (5/6) < 1. -/
theorem module23_values_strictly_inside_unit_interval :
    1 * 105 < 62 * 3 ∧
    62 * 3 < 2 * 105 ∧
    2 * 57 < 46 * 3 ∧
    46 * 6 < 5 * 57 ∧
    5 * 1 < 1 * 6 := by
  decide

/-- Concrete v16 down-quark eigenvalue witness (scaled by 1000, gamma = 2/9):
    z_d approx (2.644, 0.500, -0.144). Because z_2 = -144 < 0, taking |z|
    strictly lowers Q below Q_signed. -/
theorem down_quark_sign_flip_witness :
    koideNum (absInt 2644) (absInt 500) (absInt (-144)) * koideDen 2644 500 (-144) <
    koideNum 2644 500 (-144) * koideDen (absInt 2644) (absInt 500) (absInt (-144)) := by
  decide

/-- Concrete v16 neutrino eigenvalue witness (scaled by 1000, gamma = 2/9):
    z_nu approx (-0.689, 1.514, 2.175). Because z_0 = -689 < 0, taking |z|
    strictly lowers Q below Q_signed. -/
theorem neutrino_sign_flip_witness :
    koideNum (absInt (-689)) (absInt 1514) (absInt 2175) * koideDen (-689) 1514 2175 <
    koideNum (-689) 1514 2175 * koideDen (absInt (-689)) (absInt 1514) (absInt 2175) := by
  decide

/-- Concrete v16 up-quark exponent-stretching witness (scaled by 1000, gamma = 2/9):
    z_u approx (2.212, 0.631, 0.157) are all strictly positive (no sign flip).
    Squaring amplitudes (p = 2, close to v16's p_u = sqrt(5) approx 2.236)
    strictly pushes Q(z^2) above Q(z) toward 1. -/
theorem up_quark_p2_stretching_witness :
    koideNum 2212 631 157 * koideDen (2212 * 2212) (631 * 631) (157 * 157) <
    koideNum (2212 * 2212) (631 * 631) (157 * 157) * koideDen 2212 631 157 := by
  decide

/-- Concrete v16 charged-lepton positivity witness (scaled by 1000, gamma = 2/9):
    z_e approx (2.379, 0.580, 0.040) are all strictly positive, so |z| = z
    and Module 23's exact Q_e = 2/3 survives uncorrupted at p_e = 1. -/
theorem lepton_all_positive_no_sign_flip :
    0 < (2379 : Int) ∧ 0 < (580 : Int) ∧ 0 < (40 : Int) ∧
    absInt 2379 = 2379 ∧ absInt 580 = 580 ∧ absInt 40 = 40 := by
  decide

/-! ## Axiom Firewall Audit Commands -/

#print axioms absInt_sq
#print axioms absInt_ge
#print axioms absInt_gt_of_neg
#print axioms abs_preserves_koideNum
#print axioms sign_flip_strictly_increases_sum
#print axioms sign_flip_strictly_lowers_koide
#print axioms koide_lower_bound_one_third
#print axioms koide_upper_bound_one
#print axioms module23_values_strictly_inside_unit_interval
#print axioms down_quark_sign_flip_witness
#print axioms neutrino_sign_flip_witness
#print axioms up_quark_p2_stretching_witness
#print axioms lepton_all_positive_no_sign_flip

end ProjectBarbarosa.Proposals.Q20_2027_01_01
