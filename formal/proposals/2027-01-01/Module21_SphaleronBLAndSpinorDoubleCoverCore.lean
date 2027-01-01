/-
  Project Barbarosa — Canonical Lean 4 Formalization
  Module 21: Sterile Majorana Δ(B-L)=2, Electroweak Sphaleron Conversion,
             Real-Yukawa Zero-CP Witness & Pure-Core SL(2) Spinor Double Cover
             (Pure Lean 4 Core Mirror of Modules 10B/10E & 11A–11C)
  Targets: Q21 (Baryon Asymmetry / Leptogenesis, 1/10)
           and Q12 (Spin-1/2 Double Cover & Pauli Exclusion, 3/10)


  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/.
  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - PMNS mixing matrix, Majorana CP phases, sign of eta_B (Q21), and the
      dynamical QFT Spin–Statistics Theorem (Q12) remain explicit open problems.
-/


namespace ProjectBarbarosa.Module21


/-! ## Part 21A (Q21): B-L Arithmetic, Sphaleron Conversion & Zero-CP Reality Check -/


/-- Exact 3 * (B - L) = 2 * N_Witt - 3 from the Witt ladder index. -/
def bl3 (nWitt : Int) : Int :=
  2 * nWitt - 3


/-- Exact 6 * Y = 2 * N_Witt - 3 + 3 * (2 * T_3R_odd). -/
def y6 (nWitt t3r2 : Int) : Int :=
  2 * nWitt - 3 + 3 * t3r2


/-- Exact relation Y = (B - L) / 2 + T_3R_odd scaled by 6. -/
theorem y6_eq_bl3_plus_t3r2 (nWitt t3r2 : Int) :
    y6 nWitt t3r2 = bl3 nWitt + 3 * t3r2 := by
  unfold y6 bl3
  omega


/-- Unique sterile Majorana bilinear nu_R^c * nu_R^c (nWitt = 3, t3r2 = -1, t3l2 = 0):
    Delta(Y) = 0, Delta(Q_EM) = 0, and Delta(B - L) = +2 (scaled by 3: 6). -/
theorem sterile_majorana_quantum_numbers :
    let dy6 := y6 3 (-1) + y6 3 (-1)
    let dq6 := 3 * 0 + dy6
    let dbl3 := bl3 3 + bl3 3
    dy6 = 0 ∧ dq6 = 0 ∧ dbl3 = 6 := by
  decide


/-- Electroweak sphaleron B / (B - L) conversion numerator for N_g generations, N_H Higgs doublets. -/
def sphNum (nG nH : Nat) : Nat := 8 * nG + 4 * nH


/-- Electroweak sphaleron B / (B - L) conversion denominator for N_g generations, N_H Higgs doublets. -/
def sphDen (nG nH : Nat) : Nat := 22 * nG + 13 * nH


/-- Standard Model 1-Higgs doublet sphaleron factor: c_sph(3, 1) = 28 / 79. -/
theorem sphaleron_sm_1higgs :
    79 * sphNum 3 1 = 28 * sphDen 3 1 := by
  decide


/-- Project Barbarosa 2-Higgs bidoublet sphaleron factor: c_sph(3, 2) = 32 / 92 = 8 / 23. -/
theorem sphaleron_barbarosa_2higgs :
    23 * sphNum 3 2 = 8 * sphDen 3 2 := by
  decide


/-- Exact comparison: 2-Higgs sphaleron conversion is strictly smaller than 1-Higgs (8/23 < 28/79). -/
theorem sphaleron_2higgs_lt_1higgs :
    sphNum 3 2 * sphDen 3 1 < sphNum 3 1 * sphDen 3 2 := by
  decide


/-- Imaginary part of the square of a complex number (a + bi)^2 = (a^2 - b^2) + (2ab)i. -/
def sqIm (a b : Int) : Int := 2 * a * b


/-- Reality check for leptogenesis: strictly real Yukawa entries (b = 0) yield zero CP asymmetry. -/
theorem real_yukawa_zero_cp (a : Int) :
    sqIm a 0 = 0 := by
  unfold sqIm
  simp


/-! ## Part 21B (Q12): Pure-Core SL(2) Spinor Double Cover & Pauli Exclusion -/


/-- Two-component integer chiral spinor model. -/
structure Spinor2Int where
  u0 : Int
  u1 : Int
deriving Repr, DecidableEq


/-- 2x2 integer frame-transformation matrix. -/
structure Mat2Int where
  a : Int
  b : Int
  c : Int
  d : Int
deriving Repr, DecidableEq


/-- Determinant of a 2x2 matrix. -/
def det2 (m : Mat2Int) : Int :=
  m.a * m.d - m.b * m.c


/-- Action of a 2x2 matrix on a 2-component spinor. -/
def act (m : Mat2Int) (u : Spinor2Int) : Spinor2Int :=
  ⟨m.a * u.u0 + m.b * u.u1, m.c * u.u0 + m.d * u.u1⟩


/-- Negative identity matrix -I₂ ∈ SL(2, ℤ) (represents 2π spinor rotation). -/
def negId2 : Mat2Int := ⟨-1, 0, 0, -1⟩


/-- Spinor negation u ↦ -u. -/
def negS (u : Spinor2Int) : Spinor2Int := ⟨-u.u0, -u.u1⟩


/-- Antisymmetric SL(2)-invariant spinor pairing ε(u, v) = u0*v1 - u1*v0. -/
def eps (u v : Spinor2Int) : Int :=
  u.u0 * v.u1 - u.u1 * v.u0


/-- Double cover property: det(-I₂) = 1, -I₂ flips spinors, and outer-product
    rank-1 observable components remain strictly invariant under u ↦ -u. -/
theorem sl2_neg_id_double_cover (u : Spinor2Int) :
    det2 negId2 = 1 ∧
    act negId2 u = negS u ∧
    (-u.u0) * (-u.u0) = u.u0 * u.u0 ∧
    (-u.u1) * (-u.u1) = u.u1 * u.u1 ∧
    (-u.u0) * (-u.u1) = u.u0 * u.u1 := by
  refine ⟨by decide, ?_, ?_, ?_, ?_⟩
  · cases u
    simp [act, negId2, negS]
  · exact Int.neg_mul_neg u.u0 u.u0
  · exact Int.neg_mul_neg u.u1 u.u1
  · exact Int.neg_mul_neg u.u0 u.u1


/-- Antisymmetry, kinematic Pauli exclusion (ε(u, u) = 0), and SL(2) covariance of ε. -/
theorem spinor_eps_antisym_pauli_and_sl2 (m : Mat2Int) (u v : Spinor2Int) :
    eps v u = -eps u v ∧
    eps u u = 0 ∧
    eps (act m u) (act m v) = det2 m * eps u v := by
  refine ⟨?_, ?_, ?_⟩
  · unfold eps
    simp [Int.mul_comm]
    omega
  · unfold eps
    simp [Int.mul_comm]
  · unfold eps act det2
    simp [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
          Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    omega


/-- Component-wise 2-particle tensor product u ⊗ v. -/
def tensor2 (u v : Spinor2Int) : Int × Int × Int × Int :=
  (u.u0 * v.u0, u.u0 * v.u1, u.u1 * v.u0, u.u1 * v.u1)


/-- Fermionic (antisymmetrized) 2-particle state u ⊗ v - v ⊗ u. -/
def antisym2 (u v : Spinor2Int) : Int × Int × Int × Int :=
  let (a0, a1, a2, a3) := tensor2 u v
  let (b0, b1, b2, b3) := tensor2 v u
  (a0 - b0, a1 - b1, a2 - b2, a3 - b3)


/-- Bosonic (symmetrized) 2-particle state u ⊗ v + v ⊗ u. -/
def sym2 (u v : Spinor2Int) : Int × Int × Int × Int :=
  let (a0, a1, a2, a3) := tensor2 u v
  let (b0, b1, b2, b3) := tensor2 v u
  (a0 + b0, a1 + b1, a2 + b2, a3 + b3)


/-- Same-state exchange algebra: antisymmetric fermions vanish identically,
    while symmetric bosons double constructively. -/
theorem exchange_symmetry_fermion_vs_boson (u : Spinor2Int) :
    antisym2 u u = (0, 0, 0, 0) ∧
    sym2 u u = (2 * (u.u0 * u.u0), 2 * (u.u0 * u.u1),
                2 * (u.u1 * u.u0), 2 * (u.u1 * u.u1)) := by
  constructor
  · simp [antisym2, tensor2]
  · simp [sym2, tensor2]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> omega


/-! ## Axiom Firewall Audit Commands -/


#print axioms y6_eq_bl3_plus_t3r2
#print axioms sterile_majorana_quantum_numbers
#print axioms sphaleron_sm_1higgs
#print axioms sphaleron_barbarosa_2higgs
#print axioms sphaleron_2higgs_lt_1higgs
#print axioms real_yukawa_zero_cp
#print axioms sl2_neg_id_double_cover
#print axioms spinor_eps_antisym_pauli_and_sl2
#print axioms exchange_symmetry_fermion_vs_boson


end ProjectBarbarosa.Module21
