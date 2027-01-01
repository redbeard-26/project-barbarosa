/-
  Project Barbarosa — Canonical Lean 4 Model
  Module 16: Finite-Bandwidth Precursor Suppression & Rayleigh Grain-Scale Fork (p=1 vs p=2)
  Targets: Q03/Q09 (finite-bandwidth clock precursor bounds),
           Q04 (Round 1 Shapiro Δbw << μ_AB requirement),
           Q14 (Round 6 p=1 proton-Compton vs p=2 Planck-grain fork)

  Axiom Firewall Status:
    DRAFT — zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    Pure Lean 4 core (no external Mathlib dependency required; ready for direct kernel check
    at https://live.lean-lang.org/).
    All theorems are exact algebraic / inequality identities over ℤ / ℕ.
    Deriving the emergent clock bandwidth Δω_max from primitive substrate T, deriving whether
    network vertex exchange selects p = 1 vs p = 2, and deriving bare α ≈ 1/137 remain OPEN.
-/

namespace Barbarosa.Module16

/-! ## Part 16A: Finite-Bandwidth Precursor Suppression (Q03, Q04, Q09) -/

/-- Cleared-denominator Lorentzian finite-bandwidth precursor envelope:
    K(μ, Δbw) = Δbw² / (μ² + Δbw²).
    Here `precursorNum d = d²` and `precursorDen μ d = μ² + d²`. -/
def precursorNum (d : Nat) : Nat := d * d
def precursorDen (μ d : Nat) : Nat := μ * μ + d * d

/-- Theorem 16A.1 (Q09 & Q03 — Narrow Bandwidth Suppresses Off-Cone Precursor Below 1/2):
    If Δbw < μ, then 2 * Δbw² < μ² + Δbw² (i.e. K(μ, Δbw) < 1/2). -/
theorem precursor_strictly_below_half (μ d : Nat) (h : d < μ) :
    2 * precursorNum d < precursorDen μ d := by
  simp only [precursorNum, precursorDen]
  have hsq : d * d < μ * μ := Nat.mul_lt_mul_of_lt_of_lt h h
  omega

/-- Theorem 16A.2 (Q09 — Exact O(1/k²) Precursor Suppression Bound):
    If k * Δbw ≤ μ, then (k² + 1) * Δbw² ≤ μ² + Δbw² (so K(μ, Δbw) ≤ 1 / (k² + 1)). -/
theorem precursor_suppressed_by_ratio (k μ d : Nat) (h : k * d ≤ μ) :
    (k * k + 1) * precursorNum d ≤ precursorDen μ d := by
  simp only [precursorNum, precursorDen]
  have hsq : (k * d) * (k * d) ≤ μ * μ := Nat.mul_le_mul h h
  have hrew : (k * d) * (k * d) = (k * k) * (d * d) := by
    calc (k * d) * (k * d)
        = k * (d * (k * d)) := Nat.mul_assoc k d (k * d)
      _ = k * (k * (d * d)) := by rw [Nat.mul_left_comm d k d]
      _ = (k * k) * (d * d) := (Nat.mul_assoc k k (d * d)).symm
  rw [Nat.add_mul, Nat.one_mul]
  rw [← hrew]
  exact Nat.add_le_add_right hsq (d * d)

/-- Concrete Q09 witness: at μ = 15, Δbw = 1 (ratio 1/15 ≈ 0.067),
    denominator/numerator = 226 ≥ 225 (> 220x suppression). -/
theorem q09_bandwidth_factor_226 :
    precursorDen 15 1 = 226 ∧ 220 < precursorDen 15 1 := by decide

/-- Theorem 16A.3 (Q04 Round 1 — Widening Bandwidth Strictly Worsens Precursor Leakage):
    For any positive separation μ > 0 and 0 < d₁ < d₂,
    d₁² * (μ² + d₂²) < d₂² * (μ² + d₁²), i.e., K(μ, d₁) < K(μ, d₂). -/
theorem wider_bandwidth_worsens_precursor (μ d1 d2 : Nat)
    (hμ : 0 < μ) (hd : d1 < d2) :
    precursorNum d1 * precursorDen μ d2 < precursorNum d2 * precursorDen μ d1 := by
  simp only [precursorNum, precursorDen]
  rw [Nat.mul_add, Nat.mul_add]
  have hcomm : d1 * d1 * (d2 * d2) = d2 * d2 * (d1 * d1) := Nat.mul_comm _ _
  have hsq_d : d1 * d1 < d2 * d2 := Nat.mul_lt_mul_of_lt_of_lt hd hd
  have hsq_μ : 0 < μ * μ := Nat.mul_pos hμ hμ
  have hlt : d1 * d1 * (μ * μ) < d2 * d2 * (μ * μ) :=
    Nat.mul_lt_mul_of_pos_right hsq_d hsq_μ
  rw [hcomm]
  exact Nat.add_lt_add_right hlt _

/-- Concrete Q04 Round 1 witness: comparing Δbw = 0.10 vs 2.50 (scaled ×10: d₁ = 1, d₂ = 25)
    at μ = 10 shows cross-multiplied leakage jumps by 63125 / 725 > 87x. -/
theorem q04_bandwidth_widening_87x :
    precursorNum 1 * precursorDen 10 25 = 725 ∧
    precursorNum 25 * precursorDen 10 1 = 63125 ∧
    87 * (precursorNum 1 * precursorDen 10 25) < precursorNum 25 * precursorDen 10 1 := by
  decide

/-! ## Part 16B: Rayleigh Grain-Scale Selection Fork p = 1 vs. p = 2 (Q14, Q06) -/

/-- Exact cleared-denominator separation between p = 1 and p = 2 Rayleigh dilution terms.
    For grain size l0, horizon radius R_H, and particle count N (all positive):
      p = 1 term (scaled by R_H²): N * l0 * R_H
      p = 2 term (scaled by R_H²): N * l0 * l0 -/
def rayleighTermP1 (N l0 RH : Nat) : Nat := N * l0 * RH
def rayleighTermP2 (N l0 : Nat) : Nat := N * l0 * l0

/-- Theorem 16B.1 (Q14 — Sub-Horizon Grain Forces p = 2 << p = 1):
    Whenever 0 < l0 < R_H and N > 0, the quadratic p = 2 term is strictly smaller than
    the linear p = 1 term at the same grain size l0. Thus reaching the same gravitational
    dilution factor requires a strictly smaller grain l0 for p = 2 (Planck scale) than
    for p = 1 (proton Compton scale). -/
theorem p2_strictly_smaller_than_p1 (N l0 RH : Nat)
    (hN : 0 < N) (hl0 : 0 < l0) (hsub : l0 < RH) :
    rayleighTermP2 N l0 < rayleighTermP1 N l0 RH := by
  simp only [rayleighTermP2, rayleighTermP1]
  have hNl0 : 0 < N * l0 := Nat.mul_pos hN hl0
  exact Nat.mul_lt_mul_of_pos_left hsub hNl0

/-- Theorem 16B.2 (Q14 — Exact Geometric-Mean Scaling Law for p = 2):
    If the p = 2 grain satisfies N * l0² = λ_p * R_H, then scaling the horizon radius R_H
    by s scales N * l0² by s; equivalently, doubling the grain l0 multiplies N * l0² by 4. -/
theorem p2_horizon_scaling_law (N l0 lamP RH s : Nat)
    (h : N * l0 * l0 = lamP * RH) :
    s * (N * l0 * l0) = lamP * (s * RH) := by
  rw [h, Nat.mul_left_comm s lamP RH]

theorem p2_doubling_grain_quadruples_load (N l0 : Nat) :
    rayleighTermP2 N (2 * l0) = 4 * rayleighTermP2 N l0 := by
  simp only [rayleighTermP2]
  calc N * (2 * l0) * (2 * l0)
      = 4 * (N * l0 * l0) := by omega
    _ = 4 * (N * l0 * l0) := rfl

#print axioms precursor_strictly_below_half
#print axioms precursor_suppressed_by_ratio
#print axioms q09_bandwidth_factor_226
#print axioms wider_bandwidth_worsens_precursor
#print axioms q04_bandwidth_widening_87x
#print axioms p2_strictly_smaller_than_p1
#print axioms p2_horizon_scaling_law
#print axioms p2_doubling_grain_quadruples_load

end Barbarosa.Module16
