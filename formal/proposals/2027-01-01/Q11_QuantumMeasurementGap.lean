/-
  Project Barbarosa — Pure Lean 4 Core Proposal (Q11)
  File: formal/proposals/2027-01-01/Q11_QuantumMeasurementGap.lean

  Gap Targeted (Highest-Leverage Open Gap in Q11 after Module 18B):
    Exact two-path phase interference, global U(1) watch-phase invariance,
    rank-1 pureLink boundary (det = 0), and discrete clock-origin dephasing
    to a pointer-basis mixture (det > 0) inside integer H₂(ℂ_J).

    Module 18B (Module18_BellTsirelsonAndBornUniqueness.lean) covered the
    Born exponent p = 2 uniqueness (2^p = 4 -> p = 2), anti-bunching, and
    the Chebyshev variance ceiling, but did not formalize:
      (1) the exact two-path interference cross-term in H₂(ℂ_J),
      (2) exact unit-phase invariance of Herm2.pureLink,
      (3) clock-origin superselection dephasing on Herm2 off-diagonals, or
      (4) the negative-control boundary showing dephasing yields a mixed
          state (det > 0) rather than a single rank-1 collapsed outcome (det = 0).

  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/ (no local lean/lake binary in sandbox VM).

  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Pure core `Int` / `Bool` / `Prop` arithmetic over Gaussian integers ℂ_J(ℤ)
      and integer Hermitian 2×2 blocks H₂(ℂ_J)(ℤ).
    - Explicit open boundaries (NOT derived here):
        * Dynamical derivation of which-way environment coupling & thermal rates.
        * Single-outcome selection from a decohered mixture (det > 0 ≠ rank-1 click).
        * Continuous SU(2) / ℝ / ℂ completion and empirical frequency bridge.
-/

namespace ProjectBarbarosa.Q11Proposal

/-! ## Part A: Gaussian Integers ℂ_J(ℤ) and Exact Two-Path Phase Interference -/

/-- Exact integer model of a complex clock-plane amplitude ψ = re + im·J (J² = -1). -/
structure CInt where
  re : Int
  im : Int
deriving Repr, DecidableEq

/-- Complex addition in ℂ_J(ℤ). -/
def CInt.add (z w : CInt) : CInt :=
  ⟨z.re + w.re, z.im + w.im⟩

/-- Complex multiplication in ℂ_J(ℤ) using J² = -1. -/
def CInt.mul (z w : CInt) : CInt :=
  ⟨z.re * w.re - z.im * w.im, z.re * w.im + z.im * w.re⟩

/-- Complex conjugation in ℂ_J(ℤ). -/
def CInt.conj (z : CInt) : CInt :=
  ⟨z.re, -z.im⟩

/-- Squared Born weight |ψ|² = re² + im². -/
def CInt.normSq (z : CInt) : Int :=
  z.re * z.re + z.im * z.im

/-- Commutativity of multiplication in ℂ_J(ℤ). -/
theorem cint_mul_comm (z w : CInt) : CInt.mul z w = CInt.mul w z := by
  unfold CInt.mul
  cases z; cases w
  simp [Int.mul_comm, Int.add_comm]

/-- Associativity of multiplication in ℂ_J(ℤ). -/
theorem cint_mul_assoc (a b c : CInt) :
    CInt.mul (CInt.mul a b) c = CInt.mul a (CInt.mul b c) := by
  unfold CInt.mul
  cases a; cases b; cases c
  simp only [CInt.mk.injEq]
  constructor
  · simp [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add,
          Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    omega
  · simp [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add,
          Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    omega

/-- Conjugation reverses complex multiplication. -/
theorem cint_conj_mul (z w : CInt) :
    CInt.conj (CInt.mul z w) = CInt.mul (CInt.conj w) (CInt.conj z) := by
  unfold CInt.conj CInt.mul
  cases z; cases w
  simp only [CInt.mk.injEq]
  constructor
  · simp [Int.mul_neg, Int.neg_mul, Int.neg_neg, Int.mul_comm]
  · simp [Int.mul_neg, Int.neg_mul, Int.neg_add, Int.add_comm, Int.mul_comm]

/-- Unit-modulus product identity: u · conj(u) = 1 when |u|² = 1. -/
theorem cint_mul_conj_unit (u : CInt) (hu : CInt.normSq u = 1) :
    CInt.mul u (CInt.conj u) = ⟨1, 0⟩ := by
  unfold CInt.mul CInt.conj
  unfold CInt.normSq at hu
  cases u
  simp only [CInt.mk.injEq]
  constructor
  · simp [Int.mul_neg, Int.sub_neg_eq_add]
    exact hu
  · simp [Int.mul_neg, Int.neg_mul, Int.mul_comm]
    omega

/-- Multiplicativity of squared norm: |z·w|² = |z|²·|w|². -/
theorem cint_normSq_mul (z w : CInt) :
    CInt.normSq (CInt.mul z w) = CInt.normSq z * CInt.normSq w := by
  unfold CInt.normSq CInt.mul
  cases z; cases w
  simp [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul,
        Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

/-- Exact two-path interference identity:
    |ψ₁ + ψ₂|² = |ψ₁|² + |ψ₂|² + 2·Re(ψ₁·conj ψ₂). -/
theorem two_path_interference_identity (ψ1 ψ2 : CInt) :
    CInt.normSq (CInt.add ψ1 ψ2) =
      CInt.normSq ψ1 + CInt.normSq ψ2 + 2 * (CInt.mul ψ1 (CInt.conj ψ2)).re := by
  unfold CInt.normSq CInt.add CInt.mul CInt.conj
  cases ψ1; cases ψ2
  simp [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
        Int.mul_neg, Int.neg_mul, Int.sub_neg_eq_add,
        Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

/-- Constructive interference witness: |(1,0) + (1,0)|² = 4 (cross term +2). -/
theorem constructive_interference_witness :
    CInt.normSq (CInt.add ⟨1, 0⟩ ⟨1, 0⟩) = 4 := by
  decide

/-- Destructive interference witness: |(1,0) + (-1,0)|² = 0 (cross term -2). -/
theorem destructive_interference_witness :
    CInt.normSq (CInt.add ⟨1, 0⟩ ⟨-1, 0⟩) = 0 := by
  decide

/-- Quadrature interference witness: |(1,0) + (0,1)|² = 1 + 1 = 2 (zero cross term). -/
theorem quadrature_zero_cross_term_witness :
    CInt.normSq (CInt.add ⟨1, 0⟩ ⟨0, 1⟩) =
      CInt.normSq ⟨1, 0⟩ + CInt.normSq ⟨0, 1⟩ ∧
    (CInt.mul ⟨1, 0⟩ (CInt.conj ⟨0, 1⟩)).re = 0 := by
  decide

/-- Negative-control boundary: any pure real amplitude (a, 0) paired with pure
    imaginary quadrature (0, b) has strictly zero real cross-term. -/
theorem real_imag_quadrature_orthogonal (a b : Int) :
    (CInt.mul ⟨a, 0⟩ (CInt.conj ⟨0, b⟩)).re = 0 := by
  unfold CInt.mul CInt.conj
  simp

/-! ## Part B: Rank-1 Pure Links in H₂(ℂ_J)(ℤ) & Global Watch-Phase Invariance -/

/-- Pure-core integer representation of a 2×2 Hermitian matrix H₂(ℂ_J). -/
structure Herm2Int where
  d00  : Int
  d11  : Int
  re01 : Int
  im01 : Int
deriving Repr, DecidableEq

/-- Rank-1 causal jump / pure link Δ = ψψ† for ψ = (ψ0, ψ1) ∈ ℂ_J(ℤ)². -/
def pureLink (ψ0 ψ1 : CInt) : Herm2Int :=
  let c := CInt.mul ψ0 (CInt.conj ψ1)
  ⟨CInt.normSq ψ0, CInt.normSq ψ1, c.re, c.im⟩

/-- Watch-trace budget Tr(Δ) = d00 + d11. -/
def trace (m : Herm2Int) : Int :=
  m.d00 + m.d11

/-- Lorentzian / Gram determinant det(Δ) = d00·d11 - (re01² + im01²). -/
def det (m : Herm2Int) : Int :=
  m.d00 * m.d11 - (m.re01 * m.re01 + m.im01 * m.im01)

/-- Total trace of a rank-1 pure link equals the Born intensity sum |ψ0|² + |ψ1|². -/
theorem pureLink_trace_eq_norm_sum (ψ0 ψ1 : CInt) :
    trace (pureLink ψ0 ψ1) = CInt.normSq ψ0 + CInt.normSq ψ1 := by
  rfl

/-- Every rank-1 pure link sits exactly on the null boundary det(ψψ†) = 0. -/
theorem pureLink_det_zero (ψ0 ψ1 : CInt) :
    det (pureLink ψ0 ψ1) = 0 := by
  unfold det pureLink CInt.normSq CInt.mul CInt.conj
  cases ψ0; cases ψ1
  simp [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
        Int.mul_neg, Int.neg_mul, Int.neg_neg,
        Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

/-- Global U(1) watch-phase invariance: multiplying both channels by any unit-modulus
    phase u ∈ ℂ_J(ℤ) (|u|² = 1) leaves Herm2.pureLink strictly unchanged. -/
theorem pureLink_unit_phase_invariant (u ψ0 ψ1 : CInt) (hu : CInt.normSq u = 1) :
    pureLink (CInt.mul u ψ0) (CInt.mul u ψ1) = pureLink ψ0 ψ1 := by
  unfold pureLink
  have h0 : CInt.normSq (CInt.mul u ψ0) = CInt.normSq ψ0 := by
    rw [cint_normSq_mul, hu, Int.one_mul]
  have h1 : CInt.normSq (CInt.mul u ψ1) = CInt.normSq ψ1 := by
    rw [cint_normSq_mul, hu, Int.one_mul]
  have hone : ∀ z : CInt, CInt.mul ⟨1, 0⟩ z = z := by
    intro z; cases z; unfold CInt.mul; simp
  have hc : CInt.mul (CInt.mul u ψ0) (CInt.conj (CInt.mul u ψ1)) =
            CInt.mul ψ0 (CInt.conj ψ1) := by
    rw [cint_conj_mul]
    rw [cint_mul_assoc u ψ0 (CInt.mul (CInt.conj ψ1) (CInt.conj u))]
    rw [cint_mul_comm (CInt.conj ψ1) (CInt.conj u)]
    rw [← cint_mul_assoc ψ0 (CInt.conj u) (CInt.conj ψ1)]
    rw [cint_mul_comm ψ0 (CInt.conj u)]
    rw [cint_mul_assoc (CInt.conj u) ψ0 (CInt.conj ψ1)]
    rw [← cint_mul_assoc u (CInt.conj u) (CInt.mul ψ0 (CInt.conj ψ1))]
    rw [cint_mul_conj_unit u hu]
    exact hone (CInt.mul ψ0 (CInt.conj ψ1))
  simp [h0, h1, hc]

/-! ## Part C: Clock-Origin Dephasing, Pointer Basis & Measurement Boundary -/

/-- Discrete half-turn clock-origin phase flip on the relative off-diagonal coherence
    (corresponds to double-frequency 2δ = π cancellation in Oct.clock_origin_superselection). -/
def clockPhaseFlip (m : Herm2Int) : Herm2Int :=
  ⟨m.d00, m.d11, -m.re01, -m.im01⟩

/-- Unnormalized two-sample phase average (m + clockPhaseFlip m). -/
def decohereSum (m : Herm2Int) : Herm2Int :=
  let f := clockPhaseFlip m
  ⟨m.d00 + f.d00, m.d11 + f.d11, m.re01 + f.re01, m.im01 + f.im01⟩

/-- Clock-origin superselection dephasing kills off-diagonal coherence identically
    while preserving (doubled, unnormalized) diagonal pointer populations. -/
theorem clock_origin_decoherence_kills_coherence (m : Herm2Int) :
    let avg := decohereSum m
    avg.d00 = 2 * m.d00 ∧
    avg.d11 = 2 * m.d11 ∧
    avg.re01 = 0 ∧
    avg.im01 = 0 := by
  unfold decohereSum clockPhaseFlip
  simp
  omega

/-- Honest Measurement Boundary (Negative Result / Non-Equivalence):
    Dephasing the equal superposition pure link ψ = (1, 1) (which has det = 0)
    produces the unnormalized diagonal pointer mixture ⟨2, 2, 0, 0⟩ with
    strictly positive determinant det = 4 > 0. Thus decoherence alone produces a
    classical mixture rather than a single rank-1 collapsed click (det = 0). -/
theorem decohered_pointer_not_rank_one :
    let pure := pureLink ⟨1, 0⟩ ⟨1, 0⟩
    let mixed := decohereSum pure
    det pure = 0 ∧
    mixed = ⟨2, 2, 0, 0⟩ ∧
    det mixed = 4 ∧
    0 < det mixed := by
  decide

/-! ## Axiom Firewall Audit Commands -/

#print axioms cint_mul_comm
#print axioms cint_mul_assoc
#print axioms cint_conj_mul
#print axioms cint_mul_conj_unit
#print axioms cint_normSq_mul
#print axioms two_path_interference_identity
#print axioms constructive_interference_witness
#print axioms destructive_interference_witness
#print axioms quadrature_zero_cross_term_witness
#print axioms real_imag_quadrature_orthogonal
#print axioms pureLink_trace_eq_norm_sum
#print axioms pureLink_det_zero
#print axioms pureLink_unit_phase_invariant
#print axioms clock_origin_decoherence_kills_coherence
#print axioms decohered_pointer_not_rank_one

end ProjectBarbarosa.Q11Proposal
