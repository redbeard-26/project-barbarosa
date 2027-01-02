/-
  Project Barbarosa — Canonical Lean 4 Formalization (Proposal)
  Q05 Gap: Discrete Hubble Law (Growing Link Counts vs. Expanding Link Lengths),
           Etherington Luminosity-Distance Relation & Guarded FLRW Monotonicity

  Target: Q05 (Cosmological Redshift and Expansion, Scorecard 3/10)
  Follows: Module19_CosmologicalRedshiftAndVacuumCancellation.lean (NOT overwritten)
  Audit addressed: research/notes/2027-01-01-round12-round13-formalization.md

  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/.
  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - What IS proved here: exact integer/cross-multiplied kinematics distinguishing
      expanding link lengths from growing link counts, their Hubble-law duality,
      integer quantization obstruction at small link count, the Etherington
      luminosity-distance relation d_L = (1+z)^2 d_A, FLRW vs. tired-light
      separation, and the positive-denominator guard missing in Module 19.
    - What REMAINS OPEN (not claimed as derived): why u(T) or link count N(T)
      evolves dynamically, the Lorentzian conformal kinetic sign (-1/2 lam_min a^2),
      radiation era / CMB acoustic peaks, and Omega_m / Omega_Lambda.
-/

namespace ProjectBarbarosa.Q05Gap

/-! ## Part 1: Guarded FLRW Scale-Factor Monotonicity (Closes Module 19 Audit Gap) -/

/-- Numerator of emergent FLRW scale factor a(n/d) = (d + n) / (d - n). -/
def flrwNum (n d : Int) : Int := d + n

/-- Denominator of emergent FLRW scale factor a(n/d) = (d + n) / (d - n). -/
def flrwDen (n d : Int) : Int := d - n

/-- Guarded strict monotonicity of a(u) = (1 + u) / (1 - u).
    Explicitly requires positive denominators and sub-unity factors |n_i| < d_i,
    closing the missing hypothesis noted in the Round 12–13 audit of Module 19. -/
theorem flrw_scale_strictly_increasing_guarded (n1 d1 n2 d2 : Int)
    (h1lo : -d1 < n1) (h1hi : n1 < d1)
    (h2lo : -d2 < n2) (h2hi : n2 < d2)
    (hlt : n1 * d2 < n2 * d1) :
    0 < flrwDen n1 d1 ∧
    0 < flrwDen n2 d2 ∧
    flrwNum n1 d1 * flrwDen n2 d2 < flrwNum n2 d2 * flrwDen n1 d1 := by
  unfold flrwNum flrwDen
  have hd1 : 0 < d1 - n1 := by omega
  have hd2 : 0 < d2 - n2 := by omega
  have hdiff :
      (d2 + n2) * (d1 - n1) - (d1 + n1) * (d2 - n2) =
        2 * (n2 * d1 - n1 * d2) := by
    simp only [Int.mul_sub, Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_comm d2 d1, Int.mul_comm d2 n1, Int.mul_comm d1 n2, Int.mul_comm n1 n2]
    omega
  refine ⟨hd1, hd2, ?_⟩
  omega

/-- Concrete witness showing why positive denominators are required:
    with u1 = 1/(-2) = -1/2 < u2 = 1/2, the unguarded cross-product reverses
    (n2*d1 = -2 < 2 = n1*d2) and the unguarded scale cross-product also reverses
    (a(u2)*den1 = -9 < -1 = a(u1)*den2). -/
theorem unguarded_denom_sign_counterexample :
    (1 : Int) * (-2) < (1 : Int) * 2 ∧
    flrwNum 1 2 * flrwDen 1 (-2) < flrwNum 1 (-2) * flrwDen 1 2 := by
  unfold flrwNum flrwDen
  decide

/-! ## Part 2: Discrete Hubble Law — Expanding Link Lengths vs. Growing Link Counts -/

/-- Operational distance as link count N times link length ell. -/
def totalDist (N ell : Int) : Int := N * ell

/-- Expanding link lengths (fixed link count N, ell -> ell + dell):
    exact increment and cross-multiplied Hubble ratio v * ell = D * dell. -/
theorem discrete_hubble_expanding_lengths (N ell dell : Int) :
    totalDist N (ell + dell) - totalDist N ell = N * dell ∧
    (totalDist N (ell + dell) - totalDist N ell) * ell =
      totalDist N ell * dell := by
  have hinc : totalDist N (ell + dell) - totalDist N ell = N * dell := by
    unfold totalDist
    rw [Int.mul_add]
    omega
  refine ⟨hinc, ?_⟩
  rw [hinc]
  unfold totalDist
  simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]

/-- Growing link counts (fixed link length ell0, N -> N + dN):
    exact increment and cross-multiplied Hubble ratio v * N = D * dN. -/
theorem discrete_hubble_growing_counts (N dN ell0 : Int) :
    totalDist (N + dN) ell0 - totalDist N ell0 = dN * ell0 ∧
    (totalDist (N + dN) ell0 - totalDist N ell0) * N =
      totalDist N ell0 * dN := by
  have hinc : totalDist (N + dN) ell0 - totalDist N ell0 = dN * ell0 := by
    unfold totalDist
    rw [Int.add_mul]
    omega
  refine ⟨hinc, ?_⟩
  rw [hinc]
  unfold totalDist
  simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]

/-- Exact Hubble-law duality: when fractional length expansion equals fractional
    link-count growth (dell * N = dN * ell), both mechanisms produce identical
    recession velocity increments. -/
theorem discrete_hubble_duality (N dN ell dell : Int)
    (hfrac : dell * N = dN * ell) :
    (totalDist N (ell + dell) - totalDist N ell) =
    (totalDist (N + dN) ell - totalDist N ell) := by
  have hL := (discrete_hubble_expanding_lengths N ell dell).1
  have hR := (discrete_hubble_growing_counts N dN ell).1
  rw [hL, hR]
  calc
    N * dell = dell * N := Int.mul_comm N dell
    _ = dN * ell := hfrac

/-- Integer link-count quantization obstruction witness:
    starting from N0 = 3 with scale factor 3/2, exact target 9/2 lies strictly
    between integers 4 and 5, forcing non-zero rounding error for discrete steps. -/
theorem discrete_count_quantization_obstruction_witness :
    (4 : Int) * 2 < 3 * 3 ∧ 3 * 3 < (5 : Int) * 2 := by
  decide

/-! ## Part 3: Etherington Luminosity-Distance Relation & FLRW vs. Tired-Light -/

/-- Exact cross-multiplied Etherington distance-duality / luminosity-distance law:
    if 1 + z = zNum / zDen, d_L = (1 + z) * d_M (energy + arrival-rate dimming),
    and d_M = (1 + z) * d_A (angular-diameter relation), then
    d_L = (1 + z)^2 * d_A identically. -/
theorem etherington_luminosity_distance_cross (dL dM dA zNum zDen : Int)
    (hLM : dL * zDen = zNum * dM)
    (hMA : dM * zDen = zNum * dA) :
    dL * (zDen * zDen) = dA * (zNum * zNum) := by
  calc
    dL * (zDen * zDen)
        = (dL * zDen) * zDen := by
            simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    _ = (zNum * dM) * zDen := by rw [hLM]
    _ = zNum * (dM * zDen) := by
            simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    _ = zNum * (zNum * dA) := by rw [hMA]
    _ = dA * (zNum * zNum) := by
            simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]

/-- Cross-multiplied separation between FLRW and tired-light squared luminosity distance:
    FLRW has d_L^2 * zDen^2 = zNum^2 * d_M^2 (two factors of 1+z in flux dimming),
    whereas tired-light has d_L_tl^2 * zDen = zNum * d_M^2 (one factor of 1+z).
    For any expanding epoch zNum > zDen > 0 and d_M > 0, FLRW is strictly dimmer. -/
theorem flrw_vs_tired_light_separation (zNum zDen dM : Int)
    (hden : 0 < zDen) (hexp : zDen < zNum) (hdM : 0 < dM) :
    (zNum * zDen) * (dM * dM) < (zNum * zNum) * (dM * dM) := by
  have hzNum : 0 < zNum := Int.lt_trans hden hexp
  have hdM2 : 0 < dM * dM := Int.mul_pos hdM hdM
  have h1 : zNum * zDen < zNum * zNum :=
    Int.mul_lt_mul_of_pos_left hexp hzNum
  exact Int.mul_lt_mul_of_pos_right h1 hdM2

/-- Concrete z = 1 witness (zNum = 2, zDen = 1):
    FLRW squared dimming factor (1+z)^2 = 4 vs. tired-light factor (1+z) = 2. -/
theorem flrw_vs_tired_light_z1_witness :
    (2 : Int) * 1 < 2 * 2 := by
  decide

/-! ## Axiom Firewall Audit Commands -/

#print axioms flrw_scale_strictly_increasing_guarded
#print axioms unguarded_denom_sign_counterexample
#print axioms discrete_hubble_expanding_lengths
#print axioms discrete_hubble_growing_counts
#print axioms discrete_hubble_duality
#print axioms discrete_count_quantization_obstruction_witness
#print axioms etherington_luminosity_distance_cross
#print axioms flrw_vs_tired_light_separation
#print axioms flrw_vs_tired_light_z1_witness

end ProjectBarbarosa.Q05Gap
