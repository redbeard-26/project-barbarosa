/-
  Project Barbarosa — Q09 Finite-Bandwidth Gap Proposal (DRAFT)
  File: formal/proposals/2027-01-01/Q09_FiniteBandwidthGap.lean
  Targets: Q09 (finite bandwidth, Lorentz-invariance-violation dispersion & UV cutoff),
           cross-linked to Module 16 (Barbarosa.Module16), Q03, Q04, and Q14.

  Single Highest-Leverage Open Gap Chosen:
    Tightening Module 16's finite-bandwidth precursor bounds by connecting them to
    a finite link-capacity channel bottleneck (ω_max * Δτ ≤ C) and proving the exact
    cleared-denominator Lorentz-invariance-violation (LIV) dispersion cross-constraint
    separating linear (p = 1, multi-hop) vs. quadratic (p = 2, C-parity-protected)
    grain-scale dispersion under astrophysical GRB timing bounds (Δc/c ≲ 10⁻¹⁹ at E_γ ~ 100 GeV).

  Axiom Firewall Status:
    DRAFT — zero `sorry`, zero `admit`, zero custom `axiom` declarations, zero Mathlib.
    Pure Lean 4 core (ready for direct kernel check at https://live.lean-lang.org/).
    Note: No local `lean`/`lake`/`elan` binary was available in the authoring sandbox;
    this file is statically audited and paired with `experiments/q09_lean_bridge_test.py`.

  What Remains OPEN:
    - Deriving the physical link capacity C and clock tick Δτ (hence Δω_max) directly
      from the primitive substrate operator F[T].
    - Proving whether the emergent photon channel propagates strictly via Tier 1's
      dispersionless 0D null-cone incidence (det Δ_BA = 0) or C-parity-protected p = 2
      multi-hop dispersion.
-/

namespace Barbarosa.Q09Gap

/-! ## Part A: Finite Link-Capacity UV Cutoff & Series Bottleneck -/

/-- Cleared-denominator finite link-capacity UV cutoff:
    angular frequency `ω` over clock tick `dt` cannot exceed link capacity `C`. -/
def capBound (C dt ω : Nat) : Prop := ω * dt ≤ C

/-- Theorem A.1: Increasing link capacity relaxes (monotonically widens) the UV cutoff. -/
theorem uv_cutoff_mono_capacity (C1 C2 dt ω : Nat)
    (hC : C1 ≤ C2) (h : capBound C1 dt ω) :
    capBound C2 dt ω :=
  Nat.le_trans h hC

/-- Theorem A.2: Coarsening the proper clock tick `dt` tightens the maximum allowed frequency. -/
theorem uv_cutoff_tightens_with_tick (C dt1 dt2 ω : Nat)
    (hdt : dt1 ≤ dt2) (h : capBound C dt2 ω) :
    capBound C dt1 ω :=
  Nat.le_trans (Nat.mul_le_mul_left ω hdt) h

/-- Theorem A.3 (Two-Hop Channel Bottleneck):
    Any frequency passing a two-hop link with capacities `C1, C2` bounded by
    `Nat.min C1 C2` satisfies both individual link-capacity constraints simultaneously. -/
theorem nyquist_bottleneck_two_hop (C1 C2 dt ω : Nat)
    (h : capBound (Nat.min C1 C2) dt ω) :
    capBound C1 dt ω ∧ capBound C2 dt ω :=
  ⟨Nat.le_trans h (Nat.min_le_left C1 C2),
   Nat.le_trans h (Nat.min_le_right C1 C2)⟩

/-- Theorem A.4 (Capacity Bounds Module 16 Precursor Envelope):
    If the effective bandwidth `d` is capped by link capacity (`d * dt ≤ C`) and the
    separation margin satisfies `k * C ≤ μ * dt` with `dt > 0`, then `k * d ≤ μ` and
    Module 16's cleared-denominator precursor bound `(k² + 1) * d² ≤ μ² + d²` holds. -/
theorem capacity_limits_precursor (k μ d C dt : Nat)
    (hdt : 0 < dt)
    (hcap : capBound C dt d)
    (hsep : k * C ≤ μ * dt) :
    (k * k + 1) * (d * d) ≤ μ * μ + d * d := by
  have hkd_dt : (k * d) * dt ≤ μ * dt := by
    calc (k * d) * dt
        = k * (d * dt) := Nat.mul_assoc k d dt
      _ ≤ k * C := Nat.mul_le_mul_left k hcap
      _ ≤ μ * dt := hsep
  have hkd : k * d ≤ μ := by
    by_cases h : k * d ≤ μ
    · exact h
    · have hh : μ < k * d := by omega
      have hh2 := Nat.mul_lt_mul_of_pos_right hh hdt
      omega
  have hsq : (k * d) * (k * d) ≤ μ * μ := Nat.mul_le_mul hkd hkd
  have hrew : (k * d) * (k * d) = (k * k) * (d * d) := by
    calc (k * d) * (k * d)
        = k * (d * (k * d)) := Nat.mul_assoc k d (k * d)
      _ = k * (k * (d * d)) := by rw [Nat.mul_left_comm d k d]
      _ = (k * k) * (d * d) := (Nat.mul_assoc k k (d * d)).symm
  rw [Nat.add_mul, Nat.one_mul, ← hrew]
  exact Nat.add_le_add_right hsq (d * d)

/-! ## Part B: Lorentz-Invariance-Violation (LIV) Dispersion Bounds (p = 1 vs. p = 2) -/

/-- Cleared-denominator GRB safety predicates for a bound `Δc/c ≤ 1 / B`:
    - Linear (p = 1):    `E / Eg ≤ 1 / B`    ↔ `B * E ≤ Eg`
    - Quadratic (p = 2): `(E / Eg)² ≤ 1 / B` ↔ `B * (E * E) ≤ Eg * Eg` -/
def livLinearSafe (B E Eg : Nat) : Prop := B * E ≤ Eg
def livQuadSafe (B E Eg : Nat) : Prop := B * (E * E) ≤ Eg * Eg

/-- Theorem B.1: For any sub-grain photon `0 < E < Eg`, the quadratic LIV shift
    is strictly smaller than the linear LIV shift (cleared denominators:
    `E² * Eg < E * Eg²`). -/
theorem quad_liv_strictly_smaller_than_linear (E Eg : Nat)
    (hE : 0 < E) (hsub : E < Eg) :
    E * E * Eg < E * Eg * Eg := by
  have hEEg : 0 < E * Eg := Nat.mul_pos hE (Nat.lt_trans hE hsub)
  have h1 : E * (E * Eg) < Eg * (E * Eg) := Nat.mul_lt_mul_of_pos_right hsub hEEg
  have hl : E * (E * Eg) = E * E * Eg := (Nat.mul_assoc E E Eg).symm
  have hr : Eg * (E * Eg) = E * Eg * Eg := by
    calc Eg * (E * Eg)
        = (Eg * E) * Eg := (Nat.mul_assoc Eg E Eg).symm
      _ = (E * Eg) * Eg := by rw [Nat.mul_comm Eg E]
  rw [← hl, ← hr]
  exact h1

/-- Theorem B.2: Any sub-grain photon satisfying the linear GRB bound automatically
    satisfies the quadratic GRB bound. -/
theorem linear_safe_implies_quad_safe (B E Eg : Nat)
    (hsub : E ≤ Eg) (hlin : livLinearSafe B E Eg) :
    livQuadSafe B E Eg := by
  calc B * (E * E)
      = (B * E) * E := (Nat.mul_assoc B E E).symm
    _ ≤ Eg * E := Nat.mul_le_mul_right E hlin
    _ ≤ Eg * Eg := Nat.mul_le_mul_left Eg hsub

/-- Theorem B.3 (Negative Result — Super-Grain Linear Dispersion Fails Any Bound):
    If `B ≥ 1` and photon energy exceeds the grain energy (`Eg < E`), then linear
    dispersion violates `livLinearSafe B E Eg`. -/
theorem linear_grb_violation_when_E_gt_Eg (B E Eg : Nat)
    (hB : 0 < B) (hgt : Eg < E) :
    ¬ livLinearSafe B E Eg := by
  intro hle
  have h1 : E ≤ B * E := Nat.le_mul_of_pos_left E hB
  exact Nat.not_lt_of_ge (Nat.le_trans h1 hle) hgt

/-! ## Part C: Concrete Astrophysical GRB Witnesses (GeV Units, B = 10¹⁹) -/

/-- Witness C.1 (Q09 Negative Result — p = 1 Proton Compton Grain Ruled Out):
    Using units of 10 MeV (`E_γ = 10000` for 100 GeV, `Eg = 94` for 0.94 GeV proton
    Compton scale) and `B = 10¹⁹`: linear dispersion fails immediately. -/
theorem q09_grb_p1_linear_ruled_out :
    ¬ livLinearSafe (10 ^ 19) 10000 94 := by
  unfold livLinearSafe
  have h1 : 94 < 10000 := by decide
  have h2 : 10000 ≤ (10 ^ 19) * 10000 := Nat.le_mul_of_pos_left 10000 (by decide)
  exact Nat.not_le_of_gt (Nat.lt_of_lt_of_le h1 h2)

/-- Witness C.2 (Q09 Negative Result — Linear Dispersion Needs Super-Planck Grain):
    At `E_γ = 100` GeV and `B = 10¹⁹`, any linear grain surviving the GRB bound must
    exceed the Planck energy `E_Planck ≈ 1.22 × 10¹⁹` GeV (`Eg > 1.22 × 10¹⁹`). -/
theorem q09_p1_linear_requires_super_planck :
    ∀ Eg : Nat, livLinearSafe (10 ^ 19) 100 Eg → 12200000000000000000 < Eg := by
  intro Eg hlin
  unfold livLinearSafe at hlin
  have h : 12200000000000000000 < (10 ^ 19) * 100 := by decide
  exact Nat.lt_of_lt_of_le h hlin

/-- Witness C.3 (Q09 Positive Witness — p = 2 Planck Grain Passes With > 10¹⁵ Margin):
    In GeV units (`E_γ = 100`, `Eg = 1.22 × 10¹⁹`, `B = 10¹⁹`), the quadratic LIV shift
    satisfies `10¹⁵ * (B * E²) ≤ Eg²`. -/
theorem q09_grb_p2_planck_safe_with_margin :
    (10 ^ 15) * ((10 ^ 19) * (100 * 100)) ≤
      12200000000000000000 * 12200000000000000000 := by
  decide

#print axioms uv_cutoff_mono_capacity
#print axioms uv_cutoff_tightens_with_tick
#print axioms nyquist_bottleneck_two_hop
#print axioms capacity_limits_precursor
#print axioms quad_liv_strictly_smaller_than_linear
#print axioms linear_safe_implies_quad_safe
#print axioms linear_grb_violation_when_E_gt_Eg
#print axioms q09_grb_p1_linear_ruled_out
#print axioms q09_p1_linear_requires_super_planck
#print axioms q09_grb_p2_planck_safe_with_margin

end Barbarosa.Q09Gap
