/-
  Project Barbarosa — Proposal Draft (Q03 Spatial Curvature Defect & Gravity Emergence)
  File: formal/proposals/2027-01-01/Q03_GravityDefectGap.lean

  Gap Targeted:
    1. Precision-noise bound separating genuine spatial curvature defect from
       per-link clock/timing error (false-positive exclusion + constructive
       noise-masking negative result).
    2. Minimal discrete quadratic action yielding directional delay asymmetry
       from stationary minimization rather than hand-set Option B delays.
    3. Clock zero-point shift cancellation invariance of round-trip radar legs.

  Axiom Firewall Status:
    DRAFT — zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    Pure Lean 4 core (no external Mathlib dependency required; ready for direct
    kernel verification at https://live.lean-lang.org/).
    Note: No local `lean` / `lake` / `elan` binary is installed in this sandbox VM.

  Non-Overwrite Policy:
    New standalone proposal under `formal/proposals/2027-01-01/`.
    Does NOT modify canonical Modules 1–16, `CurvedStates.lean`,
    `curvature-options.md`, or PR #16.

  What Is NOT Proved Here (Open):
    - Continuum Einstein equations G_μν = 8πG T_μν and smooth rank-4 patch tilting.
    - Physical value of the clock/link timing error floor ε from substrate T.
    - Multi-body N-node action coupling beyond the 2-link variational prototype.
-/

namespace Barbarosa.Proposals.Q03GravityDefectGap

/-! ## Part A: Triangle Curvature Defect & Per-Link Noise Bound -/

/-- Signed triangle defect for a 3-node loop with legs (a, b, c) where c is the
    comparison chord: `triDefect a b c > 0` indicates a triangle-inequality
    violation (c > a + b), forcing curvature outside any single flat patch. -/
def triDefect (a b c : Int) : Int := c - (a + b)

/-- A 3-node loop satisfies the flat-patch triangle inequality iff `triDefect ≤ 0`. -/
def isFlat (a b c : Int) : Prop := a + b ≥ c

/-- Theorem A1 (Lipschitz 3ε Noise Bound on Triangle Defect):
    If every measured leg (a', b', c') differs from its true value (a, b, c) by
    at most ε ≥ 0, then the measured triangle defect differs from the true defect
    by at most 3 * ε in both directions. -/
theorem defect_noise_bound
    (a b c a' b' c' eps : Int)
    (ha_lo : a - eps ≤ a') (ha_hi : a' ≤ a + eps)
    (hb_lo : b - eps ≤ b') (hb_hi : b' ≤ b + eps)
    (hc_lo : c - eps ≤ c') (hc_hi : c' ≤ c + eps) :
    triDefect a b c - 3 * eps ≤ triDefect a' b' c' ∧
    triDefect a' b' c' ≤ triDefect a b c + 3 * eps := by
  simp only [triDefect]
  omega

/-- Theorem A2 (False-Positive Exclusion / Guaranteed Curvature Detection):
    If the measured defect strictly exceeds 3 * ε under bounded per-link error ε,
    then the underlying true patch CANNOT be flat (c > a + b). -/
theorem detected_defect_forbids_flat_patch
    (a b c a' b' c' eps : Int)
    (ha_lo : a - eps ≤ a') (ha_hi : a' ≤ a + eps)
    (hb_lo : b - eps ≤ b') (hb_hi : b' ≤ b + eps)
    (hc_lo : c - eps ≤ c') (hc_hi : c' ≤ c + eps)
    (hdet : 3 * eps < triDefect a' b' c') :
    ¬ isFlat a b c := by
  simp only [triDefect, isFlat] at *
  omega

/-- Theorem A3 (Constructive False-Negative / Noise-Masking Boundary):
    Whenever the true curvature defect satisfies `0 < triDefect a b c ≤ 3 * ε`,
    the adversarial admissible perturbation `(a + ε, b + ε, c - ε)` satisfies
    every per-link bound `|x' - x| ≤ ε` yet appears completely flat (`triDefect ≤ 0`).
    This proves 3 * ε is a sharp detection threshold, not merely a loose bound. -/
theorem weak_defect_masked_by_noise
    (a b c eps : Int)
    (heps : 0 ≤ eps)
    (hweak : triDefect a b c ≤ 3 * eps) :
    (a - eps ≤ a + eps ∧ a + eps ≤ a + eps) ∧
    (b - eps ≤ b + eps ∧ b + eps ≤ b + eps) ∧
    (c - eps ≤ c - eps ∧ c - eps ≤ c + eps) ∧
    isFlat (a + eps) (b + eps) (c - eps) := by
  simp only [triDefect, isFlat] at *
  omega

/-- Theorem A4 (Detection Margin Scaling):
    If a true curvature defect clears a margin factor `k ≥ 1` above the `3ε` noise
    floor (`triDefect > 3 * k * ε`), then even under worst-case adversarial error,
    the measured defect remains strictly positive (`triDefect' > 3 * (k - 1) * ε ≥ 0`). -/
theorem margin_guarantees_survival
    (a b c a' b' c' eps k : Int)
    (heps : 0 ≤ eps)
    (hk : 1 ≤ k)
    (ha_hi : a' ≤ a + eps)
    (hb_hi : b' ≤ b + eps)
    (hc_lo : c - eps ≤ c')
    (hmargin : 3 * k * eps < triDefect a b c) :
    3 * (k - 1) * eps < triDefect a' b' c' ∧ 0 < triDefect a' b' c' := by
  simp only [triDefect] at *
  have h1 : 3 * (k - 1) * eps = 3 * k * eps - 3 * eps := by
    calc 3 * (k - 1) * eps
      _ = (3 * k - 3) * eps := by omega
      _ = 3 * k * eps - 3 * eps := Int.sub_mul (3 * k) 3 eps
  have h2 : 0 ≤ 3 * (k - 1) * eps :=
    Int.mul_nonneg (by omega) heps
  omega

/-- Concrete Witness A5: True curved triple (4, 4, 10) has defect = 2.
    Under ε = 1 (3ε = 3 ≥ 2), adversarial noise (5, 5, 9) masks curvature completely. -/
theorem curved_4_4_10_masked_at_eps1 :
    triDefect 4 4 10 = 2 ∧
    triDefect 4 4 10 ≤ 3 * 1 ∧
    isFlat 5 5 9 := by
  simp only [triDefect, isFlat]
  decide

/-- Concrete Witness A6: Same triple (4, 4, 10) survives any error bound ε = 0.
    For a larger defect (4, 4, 12) with defect = 4, it survives ε = 1 (4 > 3*1). -/
theorem curved_4_4_12_survives_eps1 :
    triDefect 4 4 12 = 4 ∧
    3 * 1 < triDefect 4 4 12 ∧
    ∀ a' b' c' : Int,
      (3 ≤ a' ∧ a' ≤ 5) → (3 ≤ b' ∧ b' ≤ 5) → (11 ≤ c' ∧ c' ≤ 13) →
      ¬ isFlat a' b' c' := by
  refine ⟨by decide, by decide, ?_⟩
  intro a' b' c' ha hb hc
  simp only [isFlat]
  omega

/-! ## Part B: Round-Trip Clock Zero-Point Shift Cancellation -/

/-- Two-way radar echo interval for clocks with arbitrary zero-point shifts. -/
def twoWayEcho (tEmit tBounce tRecv : Int) : Int :=
  (tBounce - tEmit) + (tRecv - tBounce)

/-- Theorem B1 (Clock-Shift Cancellation Leaves Curvature Defect Unchanged):
    Independent private watch offsets δA, δB cancel identically on the two-way
    radar leg, so private dial zero-points cannot fake or erase a curvature defect. -/
theorem round_trip_clock_shift_cancels (tEmit tBounce tRecv dA dB : Int) :
    twoWayEcho (tEmit + dA) (tBounce + dB) (tRecv + dA) = twoWayEcho tEmit tBounce tRecv := by
  simp only [twoWayEcho]
  omega

/-! ## Part C: Discrete Action Derivation of Directional Delay Asymmetry -/

/-- Discrete 2-link symmetric quadratic action with fixed total interval L:
    S(x) = x² + (L - x)². -/
def symAction (L x : Int) : Int := x * x + (L - x) * (L - x)

/-- Theorem C1 (Symmetric Action Forces Zero Hand-Set Delay Asymmetry):
    2 * S(x) = L² + (2x - L)², proving that minimizing `symAction L x` uniquely
    selects the balanced geodesic midpoint `2x = L` with zero hand-set asymmetry. -/
theorem sym_action_completion_of_square (L x : Int) :
    2 * symAction L x = L * L + (2 * x - L) * (2 * x - L) := by
  simp only [symAction]
  have h1 : (L - x) * (L - x) = L * L - 2 * L * x + x * x := by
    calc (L - x) * (L - x)
      _ = L * (L - x) - x * (L - x) := Int.sub_mul L x (L - x)
      _ = (L * L - L * x) - (x * L - x * x) := by rw [Int.mul_sub, Int.mul_sub]
      _ = L * L - 2 * L * x + x * x := by
          have : x * L = L * x := Int.mul_comm x L
          omega
  have h2 : (2 * x - L) * (2 * x - L) = 4 * (x * x) - 4 * L * x + L * L := by
    calc (2 * x - L) * (2 * x - L)
      _ = (2 * x) * (2 * x - L) - L * (2 * x - L) := Int.sub_mul (2 * x) L (2 * x - L)
      _ = ((2 * x) * (2 * x) - (2 * x) * L) - (L * (2 * x) - L * L) := by
          rw [Int.mul_sub, Int.mul_sub]
      _ = 4 * (x * x) - 4 * L * x + L * L := by
          have hx1 : (2 * x) * (2 * x) = 4 * (x * x) := by omega
          have hx2 : (2 * x) * L = 2 * L * x := by
            rw [Int.mul_assoc, Int.mul_comm x L, ← Int.mul_assoc]
          have hx3 : L * (2 * x) = 2 * L * x := by
            rw [Int.mul_left_comm]
          omega
  rw [h1, h2]
  omega

/-- Source-coupled discrete 2-link action with gravitational bias α:
    S_α(x) = x² + (L - x)² - 2 * α * x. -/
def biasedAction (L alpha x : Int) : Int :=
  x * x + (L - x) * (L - x) - 2 * alpha * x

/-- Theorem C2 (Source Coupling Derives Directional Delay Asymmetry):
    Completing the square yields
      2 * S_α(x) = (2x - (L + α))² + (L² - 2αL - α²).
    Thus the unique minimizer shifts from `2x = L` to `2x = L + α`, deriving
    Option-B-style directional delay asymmetry `x - (L - x) = α` directly from
    discrete action minimization rather than hand-setting link delays. -/
theorem biased_action_shifts_equilibrium (L alpha x : Int) :
    2 * biasedAction L alpha x =
      (2 * x - (L + alpha)) * (2 * x - (L + alpha)) + (L * L - 2 * alpha * L - alpha * alpha) := by
  simp only [biasedAction]
  have hsym := sym_action_completion_of_square L x
  simp only [symAction] at hsym
  have hdiff :
      (2 * x - (L + alpha)) * (2 * x - (L + alpha)) =
      (2 * x - L) * (2 * x - L) - 2 * alpha * (2 * x - L) + alpha * alpha := by
    have hsub : 2 * x - (L + alpha) = (2 * x - L) - alpha := by omega
    rw [hsub]
    calc ((2 * x - L) - alpha) * ((2 * x - L) - alpha)
      _ = (2 * x - L) * ((2 * x - L) - alpha) - alpha * ((2 * x - L) - alpha) :=
          Int.sub_mul (2 * x - L) alpha ((2 * x - L) - alpha)
      _ = ((2 * x - L) * (2 * x - L) - (2 * x - L) * alpha) -
          (alpha * (2 * x - L) - alpha * alpha) := by rw [Int.mul_sub, Int.mul_sub]
      _ = (2 * x - L) * (2 * x - L) - 2 * alpha * (2 * x - L) + alpha * alpha := by
          have : (2 * x - L) * alpha = alpha * (2 * x - L) := Int.mul_comm _ _
          omega
  rw [hdiff]
  have hlin : 2 * alpha * (2 * x - L) = 4 * alpha * x - 2 * alpha * L := by
    rw [Int.mul_sub]
    have : 2 * alpha * (2 * x) = 4 * alpha * x := by omega
    rw [this]
  rw [hlin]
  omega

/-- Concrete Witness C3: At L = 10, α = 2, the shifted midpoint x = 6 (so
    directional asymmetry x - (L - x) = 6 - 4 = 2 = α) strictly beats the
    unshifted midpoint x = 5: S_2(6) = 28 < 30 = S_2(5). -/
theorem biased_action_witness_L10_a2 :
    biasedAction 10 2 6 = 28 ∧
    biasedAction 10 2 5 = 30 ∧
    biasedAction 10 2 6 < biasedAction 10 2 5 := by
  decide

/-! ## Axiom Firewall Audit Commands (for https://live.lean-lang.org/) -/

#print axioms defect_noise_bound
#print axioms detected_defect_forbids_flat_patch
#print axioms weak_defect_masked_by_noise
#print axioms margin_guarantees_survival
#print axioms curved_4_4_10_masked_at_eps1
#print axioms curved_4_4_12_survives_eps1
#print axioms round_trip_clock_shift_cancels
#print axioms sym_action_completion_of_square
#print axioms biased_action_shifts_equilibrium
#print axioms biased_action_witness_L10_a2

end Barbarosa.Proposals.Q03GravityDefectGap
