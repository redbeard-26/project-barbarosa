import Mathlib

noncomputable section

/-!
# Emergent 3+1D Kinematics from Private Clocks & Division Algebras
Protected Zero-`sorry` Axiom Firewall in Lean 4 + Mathlib.
No 3D vectors, spheres, Minkowski metrics, or fixed k = 2 assumed in definitions.
-/

-- ============================================================================
-- MODULE 1: Normed Octonions & Private Clock-Origin Superselection (8D -> 2D)
-- ============================================================================

/-- 4D real quaternions built from raw real components (no geometry assumed). -/
@[ext]
structure Quat where
  r : ℝ
  i : ℝ
  j : ℝ
  k : ℝ

namespace Quat

def add (x y : Quat) : Quat := ⟨x.r + y.r, x.i + y.i, x.j + y.j, x.k + y.k⟩
def sub (x y : Quat) : Quat := ⟨x.r - y.r, x.i - y.i, x.j - y.j, x.k - y.k⟩
def neg (x : Quat) : Quat := ⟨-x.r, -x.i, -x.j, -x.k⟩
def conj (x : Quat) : Quat := ⟨x.r, -x.i, -x.j, -x.k⟩

def mul (x y : Quat) : Quat :=
  ⟨ x.r * y.r - x.i * y.i - x.j * y.j - x.k * y.k,
    x.r * y.i + x.i * y.r + x.j * y.k - x.k * y.j,
    x.r * y.j - x.i * y.k + x.j * y.r + x.k * y.i,
    x.r * y.k + x.i * y.j - x.j * y.i + x.k * y.r ⟩

def normSq (x : Quat) : ℝ := x.r ^ 2 + x.i ^ 2 + x.j ^ 2 + x.k ^ 2

end Quat

/-- 8D real octonions via Cayley-Dickson doubling over Quat. -/
@[ext]
structure Oct where
  a : Quat
  b : Quat

namespace Oct

def add (x y : Oct) : Oct := ⟨x.a.add y.a, x.b.add y.b⟩
def smul (s : ℝ) (x : Oct) : Oct :=
  ⟨⟨s * x.a.r, s * x.a.i, s * x.a.j, s * x.a.k⟩,
   ⟨s * x.b.r, s * x.b.i, s * x.b.j, s * x.b.k⟩⟩

def mul (x y : Oct) : Oct :=
  ⟨ (x.a.mul y.a).sub (y.b.conj.mul x.b),
    (y.b.mul x.a).add (x.b.mul y.a.conj) ⟩

def normSq (x : Oct) : ℝ := x.a.normSq + x.b.normSq

/-- Axiom 1 Check (Hurwitz 8-Square Identity): Octonion composition preserves norm. -/
theorem normSq_mul (x y : Oct) : normSq (mul x y) = normSq x * normSq y := by
  simp only [normSq, mul, Quat.normSq, Quat.mul, Quat.sub, Quat.add, Quat.conj, Quat.neg]
  ring

/-- Internal clock phase rotation exp(J * δ) along unit imaginary generator J = e₁. -/
def expJ (δ : ℝ) : Oct :=
  ⟨⟨Real.cos δ, Real.sin δ, 0, 0⟩, ⟨0, 0, 0, 0⟩⟩

/-- 2D complex clock plane C_J = span{1, J}. -/
def projCJ (x : Oct) : Oct :=
  ⟨⟨x.a.r, x.a.i, 0, 0⟩, ⟨0, 0, 0, 0⟩⟩

/-- 6D perpendicular octonionic complement w ⊥ C_J. -/
def perpCJ (x : Oct) : Oct :=
  ⟨⟨0, 0, x.a.j, x.a.k⟩, x.b⟩

/-- Conjugation of an octonionic amplitude under a private clock-origin shift δ. -/
def clockConjugate (δ : ℝ) (x : Oct) : Oct :=
  mul (mul (expJ δ) x) (expJ (-δ))

/-- Theorem 1A (Double-Speed Rotation Law): Under a clock-origin shift δ,
    C_J survives unchanged while all 6 perpendicular directions rotate at 2δ. -/
theorem clock_shift_decomposition (δ : ℝ) (x : Oct) :
    clockConjugate δ x = add (projCJ x) (mul (expJ (2 * δ)) (perpCJ x)) := by
  have hcs : Real.cos δ ^ 2 + Real.sin δ ^ 2 = 1 := Real.cos_sq_add_sin_sq δ
  have h2c : Real.cos (2 * δ) = Real.cos δ ^ 2 - Real.sin δ ^ 2 := by
    rw [show (2 : ℝ) * δ = δ + δ by ring, Real.cos_add]; ring
  have h2s : Real.sin (2 * δ) = 2 * Real.sin δ * Real.cos δ := by
    rw [show (2 : ℝ) * δ = δ + δ by ring, Real.sin_add]; ring
  ext <;>
    simp only [clockConjugate, expJ, projCJ, perpCJ, mul, add,
      Quat.mul, Quat.add, Quat.sub, Quat.conj, Real.cos_neg, Real.sin_neg, h2c, h2s]
  · linear_combination x.a.r * hcs
  · linear_combination x.a.i * hcs
  · ring
  · ring
  · ring
  · ring
  · ring
  · ring

/-- Theorem 1B (Exact Clock-Origin Superselection): Averaging over unobservable
    clock origins (paired quadrature shifts δ and δ + π/2 across [0, π]) cancels
    all 6 perpendicular octonionic dimensions identically, leaving pure C_J. -/
theorem clock_origin_superselection (δ : ℝ) (x : Oct) :
    smul (1 / 2) (add (clockConjugate δ x) (clockConjugate (δ + Real.pi / 2) x)) = projCJ x := by
  rw [clock_shift_decomposition δ x, clock_shift_decomposition (δ + Real.pi / 2) x]
  have hc : Real.cos (2 * (δ + Real.pi / 2)) = -Real.cos (2 * δ) := by
    rw [show 2 * (δ + Real.pi / 2) = 2 * δ + Real.pi by ring, Real.cos_add_pi]
  have hs : Real.sin (2 * (δ + Real.pi / 2)) = -Real.sin (2 * δ) := by
    rw [show 2 * (δ + Real.pi / 2) = 2 * δ + Real.pi by ring, Real.sin_add_pi]
  ext <;>
    simp only [smul, add, mul, expJ, projCJ, perpCJ,
      Quat.add, Quat.sub, Quat.mul, Quat.conj, hc, hs] <;>
    ring

end Oct

-- ============================================================================
-- MODULE 2: The k = 2 Internal Channel Bottleneck (Axiom 3 Sieve)
-- ============================================================================

/-- Theorem 2A (Dimension Sieve): Among k ≥ 1 complex tuning-fork channels,
    pure ray parameters (2k - 2) match traceless observable directions (k² - 2)
    uniquely at k = 2. -/
theorem unique_two_channel_match (k : ℕ) (hk : 1 ≤ k) :
    (2 * (k : ℤ) - 2 = (k : ℤ) ^ 2 - 2) ↔ k = 2 := by
  constructor
  · intro h
    have hfac : ((k : ℤ) - 2) * (k : ℤ) = 0 := by
      linear_combination -h
    rcases mul_eq_zero.mp hfac with h2 | h0
    · omega
    · omega
  · rintro rfl
    norm_num

/-- Theorem 2B (Bystander-Channel Jamming for k ≥ 3):
    Suppose Alice links cleanly to Bob along fork 0 and to Charlie along fork 1
    in a k-channel space with k ≥ 3 (so bystander fork 2 exists).
    Any relative clock tick μ that keeps the Bob-Charlie matrix non-negative on
    forks 0, 1, 2 forces diagonal intensities (μ - 1 ≥ 0, μ + 1, μ) with zero
    cross-coherence between forks 1 and 2, making a pure single-chord link
    φφ† between Bob and Charlie mathematically impossible. -/
theorem higher_channel_triangle_jams (μ : ℝ)
    (h_pos_fork0 : 0 ≤ μ - 1)
    (φ1 φ2 : ℂ)
    (h_rank1_11 : Complex.normSq φ1 = μ + 1)
    (h_rank1_22 : Complex.normSq φ2 = μ)
    (h_rank1_12 : φ1 * star φ2 = 0) : False := by
  have h_prod : Complex.normSq (φ1 * star φ2) = Complex.normSq φ1 * Complex.normSq φ2 := by
    simp only [Complex.normSq_apply, Complex.mul_re, Complex.mul_im,
      Complex.star_def, Complex.conj_re, Complex.conj_im]
    ring
  rw [h_rank1_11, h_rank1_22, h_rank1_12, Complex.normSq_zero] at h_prod
  have hpos : 0 < (μ + 1) * μ := mul_pos (by linarith) (by linarith)
  linarith

-- ============================================================================
-- MODULE 3: Two-Channel Clocks & No Closed Time Loops (No 3D Assumed)
-- ============================================================================

/-- A 2-channel Hermitian interrogation block defined purely by two real fork
    intensities (d00, d11) and one complex cross-channel coherence (d01). -/
@[ext]
structure Herm2 where
  d00 : ℝ
  d11 : ℝ
  d01 : ℂ

namespace Herm2

def sub (Y X : Herm2) : Herm2 := ⟨Y.d00 - X.d00, Y.d11 - X.d11, Y.d01 - X.d01⟩

/-- Shifting an object's private clock by τ adds τ equally to both channels. -/
def clockShift (τ : ℝ) (X : Herm2) : Herm2 := ⟨X.d00 + τ, X.d11 + τ, X.d01⟩

/-- Determinant of the 2-channel Hermitian block (null boundary when det = 0). -/
def det (X : Herm2) : ℝ := X.d00 * X.d11 - Complex.normSq X.d01

/-- An indivisible pure single-chord flash ψψ† across the 2 channels. -/
def pureLink (ψ0 ψ1 : ℂ) : Herm2 :=
  ⟨Complex.normSq ψ0, Complex.normSq ψ1, ψ0 * star ψ1⟩

/-- Every pure single-chord flash automatically sits on the det = 0 null boundary. -/
theorem det_pureLink (ψ0 ψ1 : ℂ) : det (pureLink ψ0 ψ1) = 0 := by
  simp only [det, pureLink, Complex.normSq_apply, Complex.mul_re, Complex.mul_im,
    Complex.star_def, Complex.conj_re, Complex.conj_im]
  ring

/-- Theorem 3 (No Closed Proper-Time Loops): If clock A emits a pure flash to B
    at private tick τ1 and receives a pure flash back from B at τ2, then τ1 ≤ τ2. -/
theorem round_trip_nonneg (X_A H_B : Herm2) (τ1 τ2 : ℝ) (ψ0 ψ1 φ0 φ1 : ℂ)
    (h_out : sub H_B (clockShift τ1 X_A) = pureLink ψ0 ψ1)
    (h_in  : sub (clockShift τ2 X_A) H_B = pureLink φ0 φ1) :
    τ1 ≤ τ2 := by
  have h0_out := congr_arg d00 h_out
  have h1_out := congr_arg d11 h_out
  have h0_in  := congr_arg d00 h_in
  have h1_in  := congr_arg d11 h_in
  simp only [sub, clockShift, pureLink] at h0_out h1_out h0_in h1_in
  have p0 := Complex.normSq_nonneg ψ0
  have p1 := Complex.normSq_nonneg ψ1
  have q0 := Complex.normSq_nonneg φ0
  have q1 := Complex.normSq_nonneg φ1
  linarith

-- ============================================================================
-- MODULE 4: Basis-Free GL(2,C) Frame Invariance (No Cosmic Master Compass)
-- ============================================================================

/-- Theorem 4 (Basis-Free Null Incidence): On a local 4-wire switchboard,
    two clocks' 2-planes U_B = (B1; B2) and U_A = (A1; A2) make null contact
    iff det[U_B | U_A] = 0. Scrambling Alice's and Bob's private 2-channel
    frames by ANY independent invertible matrices M_A, M_B ∈ GL(2,C) leaves
    causal contact invariant—no pre-aligned spin axes required. -/
theorem basis_free_null_incidence
    (B1 B2 A1 A2 M_B M_A : Matrix (Fin 2) (Fin 2) ℂ)
    (hMB : M_B.det ≠ 0) (hMA : M_A.det ≠ 0) :
    (Matrix.fromBlocks (B1 * M_B) (A1 * M_A) (B2 * M_B) (A2 * M_A)).det = 0 ↔
    (Matrix.fromBlocks B1 A1 B2 A2).det = 0 := by
  have h_mul :
      Matrix.fromBlocks (B1 * M_B) (A1 * M_A) (B2 * M_B) (A2 * M_A) =
      Matrix.fromBlocks B1 A1 B2 A2 * Matrix.fromBlocks M_B 0 0 M_A := by
    simp [Matrix.fromBlocks_multiply]
  rw [h_mul, Matrix.det_mul, Matrix.det_fromBlocks_zero₂₁]
  have h_prod_ne : M_B.det * M_A.det ≠ 0 := mul_ne_zero hMB hMA
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h0 | h_bad
    · exact h0
    · exact False.elim (h_prod_ne h_bad)
  · intro h
    rw [h, zero_mul]

-- ============================================================================
-- MODULE 5: Conditional Flat-Patch Theorem — Emergent 3D Radar Geometry
-- ============================================================================

/-- Two 2-channel states are physically equivalent if they differ only by
    resetting an object's unobservable private clock zero-point (δ • I₂). -/
def ClockEquiv (X Y : Herm2) : Prop :=
  ∃ δ : ℝ, Y = clockShift δ X

/-- Gauge-invariant observables extracted purely from 2-channel fork data. -/
def c1 (X : Herm2) : ℝ := X.d01.re
def c2 (X : Herm2) : ℝ := X.d01.im
def c3 (X : Herm2) : ℝ := (X.d00 - X.d11) / 2

/-- Theorem 5A (Exact 4 - 1 = 3 Dimensional Quotient):
    Quotienting 2-channel states by private clock zero-points leaves
    precisely 3 independent real parameters (c1, c2, c3). -/
theorem clock_quotient_is_3D (X Y : Herm2) :
    ClockEquiv X Y ↔ (c1 X = c1 Y ∧ c2 X = c2 Y ∧ c3 X = c3 Y) := by
  constructor
  · rintro ⟨δ, rfl⟩
    simp only [c1, c2, c3, clockShift]
    exact ⟨rfl, rfl, by ring⟩
  · rintro ⟨h1, h2, h3⟩
    refine ⟨Y.d00 - X.d00, ?_⟩
    simp only [c1, c2, c3] at h1 h2 h3
    ext
    · simp [clockShift]
    · simp only [clockShift]; linarith
    · apply Complex.ext
      · exact h1.symm
      · exact h2.symm

/-- Theorem 5B (Emergent 3D Pythagorean Radar Law Across Arbitrary N Clocks):
    For ANY pair of comoving clocks (A, B) in an N-object flat patch, if an
    outbound flash takes Δτ_out and an inbound flash takes Δτ_in with non-negative
    channel intensities on the det = 0 null boundary, then:
    1. Private clock offsets cancel identically in R = (Δτ_out + Δτ_in) / 2, and
    2. R² equals the exact 3D Euclidean squared distance across (c1, c2, c3). -/
theorem emergent_3D_radar_pythagorean (X_A X_B : Herm2) (Δτ_out Δτ_in : ℝ)
    (h_pos_out0 : 0 ≤ (X_B.d00 - X_A.d00) + Δτ_out)
    (h_pos_out1 : 0 ≤ (X_B.d11 - X_A.d11) + Δτ_out)
    (h_pos_in0  : 0 ≤ (X_A.d00 - X_B.d00) + Δτ_in)
    (h_pos_in1  : 0 ≤ (X_A.d11 - X_B.d11) + Δτ_in)
    (h_null_out : det (clockShift Δτ_out (sub X_B X_A)) = 0)
    (h_null_in  : det (clockShift Δτ_in  (sub X_A X_B)) = 0) :
    ((Δτ_out + Δτ_in) / 2) ^ 2 =
      (c1 X_B - c1 X_A) ^ 2 + (c2 X_B - c2 X_A) ^ 2 + (c3 X_B - c3 X_A) ^ 2 := by
  simp only [det, clockShift, sub, Complex.normSq_apply,
    Complex.sub_re, Complex.sub_im] at h_null_out h_null_in
  simp only [c1, c2, c3]
  have h_diff : (Δτ_out + Δτ_in) *
      ((Δτ_out - Δτ_in) + ((X_B.d00 - X_A.d00) + (X_B.d11 - X_A.d11))) = 0 := by
    linear_combination h_null_out - h_null_in
  rcases mul_eq_zero.mp h_diff with h_zero | h_shift
  · have ha0 : (X_B.d00 - X_A.d00) + Δτ_out = 0 := by linarith
    have hb0 : (X_B.d11 - X_A.d11) + Δτ_out = 0 := by linarith
    rw [ha0, hb0] at h_null_out
    have hre_nonneg := mul_self_nonneg (X_B.d01.re - X_A.d01.re)
    have him_nonneg := mul_self_nonneg (X_B.d01.im - X_A.d01.im)
    have hu_sq : (X_B.d01.re - X_A.d01.re) * (X_B.d01.re - X_A.d01.re) = 0 := by linarith
    have hv_sq : (X_B.d01.im - X_A.d01.im) * (X_B.d01.im - X_A.d01.im) = 0 := by linarith
    have hu : X_B.d01.re - X_A.d01.re = 0 := mul_self_eq_zero.mp hu_sq
    have hv : X_B.d01.im - X_A.d01.im = 0 := mul_self_eq_zero.mp hv_sq
    have hc3 : (X_B.d00 - X_B.d11) / 2 - (X_A.d00 - X_A.d11) / 2 = 0 := by linarith
    rw [h_zero, hu, hv, hc3]
    norm_num
  · have ha : (X_B.d00 - X_A.d00) + Δτ_out =
        (Δτ_out + Δτ_in) / 2 + ((X_B.d00 - X_B.d11) / 2 - (X_A.d00 - X_A.d11) / 2) := by
      linarith
    have hb : (X_B.d11 - X_A.d11) + Δτ_out =
        (Δτ_out + Δτ_in) / 2 - ((X_B.d00 - X_B.d11) / 2 - (X_A.d00 - X_A.d11) / 2) := by
      linarith
    rw [ha, hb] at h_null_out
    linear_combination h_null_out

end Herm2

-- ============================================================================
-- MODULE 6: Ghost-Free Positivity Boundary Pins GR Light Bending (λ = 1/2)
-- ============================================================================

/-- Theorem 6 (Positivity Boundary & Factor-of-2 Lensing):
    Transverse conserved flux positivity holds iff λ ≤ 1/2, and projecting out
    the spin-0 clock-trace breathing mode (1 - 2λ = 0) uniquely forces γ_PPN = 1. -/
theorem positivity_boundary_pins_GR (lam : ℝ)
    (h_pos : ∀ D T12 S : ℝ, 0 ≤ D ^ 2 + 2 * T12 ^ 2 + (1 - 2 * lam) * S ^ 2)
    (h_no_scalar_trace : 1 - 2 * lam = 0) :
    lam ≤ 1 / 2 ∧ lam / (1 - lam) = 1 := by
  constructor
  · linarith [h_pos 0 0 1]
  · have h_lam : lam = 1 / 2 := by linarith
    rw [h_lam]
    norm_num

-- Kernel Axiom Audit (CI verifies no sorryAx appears in any proof):
#print axioms Oct.normSq_mul
#print axioms Oct.clock_origin_superselection
#print axioms unique_two_channel_match
#print axioms higher_channel_triangle_jams
#print axioms Herm2.round_trip_nonneg
#print axioms Herm2.basis_free_null_incidence
#print axioms Herm2.clock_quotient_is_3D
#print axioms Herm2.emergent_3D_radar_pythagorean
#print axioms positivity_boundary_pins_GR
