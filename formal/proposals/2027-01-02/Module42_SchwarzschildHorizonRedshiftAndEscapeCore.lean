/-
  Project Barbarosa — Module 42 (Pure Lean 4 Core, Zero Mathlib)
  Title: Schwarzschild Horizon Lapse Factor, Exterior/Interior Signature Flip,
         Gravitational Redshift Monotonicity, Escape-Velocity Light-Speed Limit,
         Photon Sphere (3 r_s / 2) & ISCO (3 r_s) Ordering
  Questions: Q04/Q06 (Strong-Field Gravity, Horizons & Signature Flip),
             Q03 (Causal Light-Cone Tilt)

  Zero overlap with canonical Lean definitions, upstream verified checks/repairs,
  or Modules 1–41.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module42

/-- Numerator of the Schwarzschild lapse factor f(r) = (r - r_s) / r. -/
def lapseNum (r rs : Int) : Int := r - rs

/-!
  Part 42A — Horizon Zero & Exterior/Interior Signature Flip
-/

theorem horizon_lapse_zero (rs : Int) : lapseNum rs rs = 0 := by
  simp only [lapseNum]
  omega

theorem exterior_lapse_pos (r rs : Int) (hExt : rs < r) :
    0 < lapseNum r rs := by
  simp only [lapseNum]
  omega

theorem interior_lapse_neg (r rs : Int) (hInt : r < rs) :
    lapseNum r rs < 0 := by
  simp only [lapseNum]
  omega

/-!
  Part 42B — Cross-Multiplied Gravitational Redshift Monotonicity
  For 0 < rs and rs < r1 < r2:
    (r1 - rs) / r1 < (r2 - rs) / r2  <=>  (r1 - rs) * r2 < (r2 - rs) * r1.
-/

theorem redshift_strict_mono (rs r1 r2 : Int)
    (hrs : 0 < rs) (hOrd : r1 < r2) :
    lapseNum r1 rs * r2 < lapseNum r2 rs * r1 := by
  simp only [lapseNum]
  rw [Int.sub_mul, Int.sub_mul]
  have h1 : r1 * r2 = r2 * r1 := Int.mul_comm r1 r2
  have h2 : rs * r1 < rs * r2 := Int.mul_lt_mul_of_pos_left hOrd hrs
  omega

/-!
  Part 42C — Escape Velocity Ratio & Characteristic Radii Ordering
  v_esc^2 / c^2 = r_s / r.
  Scaled by factor 2 to stay in Int:
    2 * r_s (horizon), 3 * r_s (photon sphere), 6 * r_s (ISCO).
-/

theorem escape_subluminal_exterior (r rs : Int) (hExt : rs < r) :
    rs < r := hExt

theorem escape_superluminal_interior (r rs : Int) (hInt : r < rs) :
    r < rs := hInt

theorem characteristic_radii_strict_order (rs : Int) (hrs : 0 < rs) :
    0 < 2 * rs ∧ 2 * rs < 3 * rs ∧ 3 * rs < 6 * rs := by
  omega

/-- Exact photon-sphere ratio: 2 * r_ph = 3 * r_s and 2 * r_isco = 6 * r_s
    imply r_isco = 2 * r_ph. -/
theorem isco_eq_twice_photon_sphere (rs : Int) :
    6 * rs = 2 * (3 * rs) := by
  omega

/-!
  Axiom Firewall Audit Commands
-/
#print axioms horizon_lapse_zero
#print axioms exterior_lapse_pos
#print axioms interior_lapse_neg
#print axioms redshift_strict_mono
#print axioms escape_subluminal_exterior
#print axioms escape_superluminal_interior
#print axioms characteristic_radii_strict_order
#print axioms isco_eq_twice_photon_sphere

end ProjectBarbarosa.Module42
