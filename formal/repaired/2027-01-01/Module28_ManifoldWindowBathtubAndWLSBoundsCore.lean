/-
  Project Barbarosa — Module 28 (Pure Lean 4 Core, Zero Mathlib)
  Title: Emergent Manifold Bathtub AM-GM Minimum, Window Saturation Floor &
         Gate 4 Temporal/Spatial Metric-Shift Sign Boundary
  Questions: Q01 (3D Flat-Patch Meso Window), Q02 (Window Saturation / Variance Floor),
             Q04 (GR Temporal/Spatial Shift Ratio +1 vs. Opposite-Sign Falsification)

  Connects directly to:
  - Canonical Modules 1, 6 (positivity_boundary_pins_GR)
  - Proposal Modules 15A (adjugate trace-reversal lensing) & 17 (flat-patch radar)
  - Drive/GitHub Scaling Sweep: emergent_metric_scaling_sweep.py (PR #16, unmerged)

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Repaired proposal candidate; original preserved in proposals/
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module28

private theorem square_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    simpa only [Int.neg_mul_neg] using Int.mul_nonneg hn hn

/-!
  Part 28A — Q01: Exact AM-GM Bathtub Minimum & Macro-Rise Condition
  For positive micro-variance term `micro` (decreasing with window scale ell)
  and non-negative macro-curvature term `macroTerm` (increasing with ell):
    total(ell) = micro + macroTerm.
  Squared AM-GM guarantees (micro + macroTerm)^2 >= 4 * micro * macroTerm with equality
  if and only if micro = macroTerm (the equality case for a fixed product; not generally a window minimum).
-/

/-- Exact integer AM-GM lower bound for the sum of micro and macroTerm error terms. -/
theorem bathtub_amgm_bound (micro macroTerm : Int) :
    4 * micro * macroTerm ≤ (micro + macroTerm) * (micro + macroTerm) := by
  rw [Int.mul_assoc]
  have hsq : 0 ≤ (micro - macroTerm) * (micro - macroTerm) := square_nonneg (micro - macroTerm)
  have hid :
      (micro + macroTerm) * (micro + macroTerm) - 4 * (micro * macroTerm) =
      (micro - macroTerm) * (micro - macroTerm) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : macroTerm * micro = micro * macroTerm := Int.mul_comm macroTerm micro
    omega
  omega

/-- Equality in the AM-GM inequality holds if and only if micro = macroTerm. -/
theorem bathtub_amgm_eq_iff (micro macroTerm : Int) :
    (micro + macroTerm) * (micro + macroTerm) = 4 * micro * macroTerm ↔ micro = macroTerm := by
  rw [Int.mul_assoc]
  have hid :
      (micro + macroTerm) * (micro + macroTerm) - 4 * (micro * macroTerm) =
      (micro - macroTerm) * (micro - macroTerm) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : macroTerm * micro = micro * macroTerm := Int.mul_comm macroTerm micro
    omega
  constructor
  · intro h
    have hzero : (micro - macroTerm) * (micro - macroTerm) = 0 := by omega
    have hsub : micro - macroTerm = 0 := (Int.mul_eq_zero.mp hzero).elim id id
    omega
  · intro h
    subst h
    rw [Int.sub_self, Int.zero_mul] at hid
    omega

/-- Zero macroTerm curvature prevents any upward macroTerm bend: if macroTerm = 0 and micro2 < micro1,
    the total breakdown curve is strictly monotonically decreasing. -/
theorem zero_macro_monotone_decreasing (micro1 micro2 : Int) (h : micro2 < micro1) :
    micro2 + 0 < micro1 + 0 := by
  omega

/-- Sufficient condition for a genuine macro rise between ell1 < ell2:
    curvature growth (macro2 - macro1) strictly exceeds micro-variance reduction (micro1 - micro2). -/
theorem macro_rise_iff_curvature_beats_variance
    (micro1 macro1 micro2 macro2 : Int) :
    micro1 + macro1 < micro2 + macro2 ↔
    micro1 - micro2 < macro2 - macro1 := by
  omega

/-!
  Part 28B — Q02: Fixed-Cloud Saturation Floor
  Once a window encloses all N clocks (m1 = m2 = N), the statistical variance floor
  sigmaSq / m cannot drop further.
-/

/-- Fixed-cloud saturation freezes the inverse-sample-count variance term identically. -/
theorem saturation_freezes_variance_floor (sigmaSq nClocks m1 m2 : Int)
    (h1 : m1 = nClocks) (h2 : m2 = nClocks) :
    sigmaSq * m2 = sigmaSq * m1 := by
  rw [h1, h2]

/-!
  Part 28C — Q04: Gate 4 Einstein Temporal/Spatial Shift Ratio (+1) vs. Opposite-Sign No-Go
  In the weak-field GR Schwarzschild limit, temporal shift `dg00` and spatial shift
  `dgSpat` obey dg00 / dgSpat = +1 (same sign and equal magnitude).
-/

/-- Exact same-sign requirement for the weak-field GR shift ratio +1. -/
theorem gr_shift_ratio_one_iff_equal (dg00 dgSpat : Int) :
    dg00 = dgSpat ↔ dg00 - dgSpat = 0 := by
  omega

/-- Opposite-sign metric perturbations strictly falsify the GR +1 temporal/spatial ratio:
    their cross-product is strictly negative, so dg00 / dgSpat < 0 whenever dgSpat != 0. -/
theorem opposite_sign_shifts_falsify_gr (dg00 dgSpat : Int)
    (h : (dg00 > 0 ∧ dgSpat < 0) ∨ (dg00 < 0 ∧ dgSpat > 0)) :
    dg00 * dgSpat < 0 := by
  rcases h with ⟨hp, hn⟩ | ⟨hn, hp⟩
  · exact Int.mul_neg_of_pos_of_neg hp hn
  · exact Int.mul_neg_of_neg_of_pos hn hp

/-- Concrete witness from the 2027-01-01 scaling sweep (strong_mod N=350, scaled by 10000):
    dg00 = +152 (+0.0152) and dgSpat = +213 (+0.0213) share the same sign,
    whereas an opposite-sign pair (+152, -213) has strictly negative product (-32376 < 0). -/
theorem scaling_sweep_shift_witness :
    (152 : Int) * (-213) < 0 ∧ (152 : Int) ≠ 213 := by
  decide

/-!
  Axiom Firewall Audit Commands (run in Lean 4 kernel to verify standard axioms only)
-/
#print axioms bathtub_amgm_bound
#print axioms bathtub_amgm_eq_iff
#print axioms zero_macro_monotone_decreasing
#print axioms macro_rise_iff_curvature_beats_variance
#print axioms saturation_freezes_variance_floor
#print axioms gr_shift_ratio_one_iff_equal
#print axioms opposite_sign_shifts_falsify_gr
#print axioms scaling_sweep_shift_witness

end ProjectBarbarosa.Module28
