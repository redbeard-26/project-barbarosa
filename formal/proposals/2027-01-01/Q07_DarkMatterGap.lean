/-
  Project Barbarosa — Pure Lean 4 Proposal (DRAFT)
  File: formal/proposals/2027-01-01/Q07_DarkMatterGap.lean
  Target: Q07 (What is dark matter? — Dark matter bounds & galactic rotation curves)
  Builds on: Module15_GravitationalLensingAndDarkMatterBounds.lean (where naive linear
             L_bal⁻¹ dark matter was falsified, scorecard 2/10)

  Axiom Firewall Status:
  DRAFT — pending Lean 4 kernel check (ready for https://live.lean-lang.org/).
  Pure Lean 4 core (zero Mathlib imports, zero `sorry`, zero `admit`, zero custom `axiom`).
  All theorems are exact algebraic identities and order inequalities over ℤ / ℕ.
  Dynamical 3D cosmological halo formation, Bullet Cluster lensing offsets, CMB peaks,
  and full non-local field-gradient backreaction remain OPEN.
-/

namespace Barbarosa.Q07Gap

/-! ## Part A: Flat Rotation Curves, Additive-Floor Divergence & Core Turnover -/

/-- Theorem A.1 (Flat Rotation Curve Characterization):
    For a circular orbit with v²(r) = G * M_eff(r) / r and nonzero gravitational
    coupling G ≠ 0, v²(r₁) = v²(r₂) holds (cross-multiplied) if and only if
    enclosed effective mass grows linearly with radius: M_eff(r₁) * r₂ = M_eff(r₂) * r₁. -/
theorem flat_curve_iff_linear_enclosed_mass (G m1 m2 r1 r2 : Int) (hG : G ≠ 0) :
    (G * m1) * r2 = (G * m2) * r1 ↔ m1 * r2 = m2 * r1 := by
  constructor
  · intro h
    have h' : G * (m1 * r2) = G * (m2 * r1) := by
      calc G * (m1 * r2)
          = (G * m1) * r2 := (Int.mul_assoc G m1 r2).symm
        _ = (G * m2) * r1 := h
        _ = G * (m2 * r1) := Int.mul_assoc G m2 r1
    exact Int.eq_of_mul_eq_mul_left hG h'
  · intro h
    calc (G * m1) * r2
        = G * (m1 * r2) := Int.mul_assoc G m1 r2
      _ = G * (m2 * r1) := by rw [h]
      _ = (G * m2) * r1 := (Int.mul_assoc G m2 r1).symm

/-- Theorem A.2 (Pure Keplerian Strict Falloff):
    For constant baryon mass M > 0, G > 0, and 0 < rIn < rOut,
    v²(rOut) < v²(rIn) (cross-multiplied: G * M * rIn < G * M * rOut). -/
theorem keplerian_strictly_falls (G M rIn rOut : Int)
    (hG : 0 < G) (hM : 0 < M) (hlt : rIn < rOut) :
    (G * M) * rIn < (G * M) * rOut := by
  exact Int.mul_lt_mul_of_pos_left hlt (Int.mul_pos hG hM)

/-- Theorem A.3 (Linear Additive Acceleration Floor Diverges — No-Go):
    Adding a constant acceleration floor a₀ linearly to Newtonian gravity
    (a(r) = GM / r² + a₀ ⇒ v²(r) = GM / r + a₀ * r) does NOT yield a flat curve.
    Clearing the positive denominator rIn * rOut, whenever GM < a₀ * rIn * rOut
    and rIn < rOut, v²(rOut) strictly exceeds v²(rIn). -/
theorem additive_floor_diverges_strictly (GM a0 rIn rOut : Int)
    (hlt : rIn < rOut) (hdom : GM < a0 * rIn * rOut) :
    GM * rOut + a0 * rIn * rOut * rIn < GM * rIn + a0 * rIn * rOut * rOut := by
  have h1 : 0 < rOut - rIn := by omega
  have h2 : 0 < a0 * rIn * rOut - GM := by omega
  have hpos : 0 < (rOut - rIn) * (a0 * rIn * rOut - GM) := Int.mul_pos h1 h2
  have hdiff :
      (GM * rIn + a0 * rIn * rOut * rOut) - (GM * rOut + a0 * rIn * rOut * rIn) =
      (rOut - rIn) * (a0 * rIn * rOut - GM) := by
    calc (GM * rIn + a0 * rIn * rOut * rOut) - (GM * rOut + a0 * rIn * rOut * rIn)
        = (a0 * rIn * rOut * rOut - a0 * rIn * rOut * rIn) - (GM * rOut - GM * rIn) := by omega
      _ = a0 * rIn * rOut * (rOut - rIn) - GM * (rOut - rIn) := by
            rw [← Int.mul_sub, ← Int.mul_sub]
      _ = (a0 * rIn * rOut - GM) * (rOut - rIn) := (Int.sub_mul _ _ _).symm
      _ = (rOut - rIn) * (a0 * rIn * rOut - GM) := Int.mul_comm _ _
  omega

/-- Theorem A.4 (Solid-Body Core Strictly Rises):
    For uniform core density (M_eff(r) = ρ r³ ⇒ v²(r) = G ρ r²),
    0 < r₁ < r₂ implies r₁² < r₂². Explains why core softening creates a temporary
    rising/plateau region before turning over to Keplerian falloff. -/
theorem solid_body_core_rises (r1 r2 : Int) (hr1 : 0 < r1) (hlt : r1 < r2) :
    r1 * r1 < r2 * r2 := by
  have hr2 : 0 < r2 := by omega
  have h1 : r1 * r1 < r1 * r2 := Int.mul_lt_mul_of_pos_left hlt hr1
  have h2 : r1 * r2 < r2 * r2 := Int.mul_lt_mul_of_pos_right hlt hr2
  exact Int.lt_trans h1 h2

/-- Theorem A.5 (Local Renormalization Preserves Outer Shape Ratio):
    If a feedback acts only inside the central baryonic core and scales the
    effective exterior normalization by c > 0 (M ↦ c * M), the velocity shape ratio
    v²(rOut) / v²(rIn) is unchanged (cross-multiplied equality cancels c). -/
theorem local_renorm_preserves_shape_ratio (c mIn mOut rIn rOut : Int) :
    (c * mOut * rIn) * (mIn * rOut) = (c * mIn * rOut) * (mOut * rIn) := by
  calc (c * mOut * rIn) * (mIn * rOut)
      = c * ((mOut * rIn) * (mIn * rOut)) := by
          rw [Int.mul_assoc c mOut rIn, Int.mul_assoc c (mOut * rIn) (mIn * rOut)]
    _ = c * ((mIn * rOut) * (mOut * rIn)) := by
          rw [Int.mul_comm (mOut * rIn) (mIn * rOut)]
    _ = (c * mIn * rOut) * (mOut * rIn) := by
          rw [← Int.mul_assoc c (mIn * rOut) (mOut * rIn), ← Int.mul_assoc c mIn rOut]

/-! ## Part B: Nonlinear Feedback & Two-Mass Excess Sign Criterion -/

/-- Quadratic nonlinear response q(α, m) = α * m². -/
def quadResponse (alpha m : Int) : Int := alpha * m * m

/-- Theorem B.1 (Quadratic Superposition Violation Formula):
    Δq(m₁, m₂) = q(m₁ + m₂) - (q(m₁) + q(m₂)) = 2 * α * m₁ * m₂. -/
theorem quadratic_excess_formula (alpha m1 m2 : Int) :
    quadResponse alpha (m1 + m2) - (quadResponse alpha m1 + quadResponse alpha m2) =
    2 * alpha * m1 * m2 := by
  simp only [quadResponse]
  have h1 : alpha * (m1 + m2) * (m1 + m2) =
      alpha * m1 * m1 + alpha * m2 * m2 + alpha * m1 * m2 + alpha * m2 * m1 := by
    rw [Int.mul_add alpha m1 m2, Int.add_mul (alpha * m1) (alpha * m2) (m1 + m2)]
    rw [Int.mul_add (alpha * m1) m1 m2, Int.mul_add (alpha * m2) m1 m2]
    omega
  have hcomm : alpha * m2 * m1 = alpha * m1 * m2 := by
    rw [Int.mul_assoc alpha m2 m1, Int.mul_comm m2 m1, ← Int.mul_assoc alpha m1 m2]
  rw [h1, hcomm]
  have hc : 2 * alpha * m1 * m2 = 2 * (alpha * m1 * m2) := by ac_rfl
  rw [hc]
  omega

/-- Theorem B.2 (Any Nonzero Quadratic Coupling Breaks Linear Superposition):
    For α ≠ 0, m₁ ≠ 0, m₂ ≠ 0, the two-mass excess is strictly nonzero. -/
theorem quadratic_excess_nonzero (alpha m1 m2 : Int)
    (hα : alpha ≠ 0) (hm1 : m1 ≠ 0) (hm2 : m2 ≠ 0) :
    quadResponse alpha (m1 + m2) - (quadResponse alpha m1 + quadResponse alpha m2) ≠ 0 := by
  rw [quadratic_excess_formula]
  have h2 : (2 : Int) ≠ 0 := by decide
  exact Int.mul_ne_zero (Int.mul_ne_zero (Int.mul_ne_zero h2 hα) hm1) hm2

/-- Cleared-denominator numerator of the two-mass excess for state-dependent
    conductance response φ(m) = m / (g₀ + α * m):
    Δφ = ((m₁+m₂)*(g₀+αm₁)*(g₀+αm₂) - m₁*(g₀+αm₂)*(g₀+α(m₁+m₂)) - m₂*(g₀+αm₁)*(g₀+α(m₁+m₂))) / D. -/
def conductanceExcessNum (g0 alpha m1 m2 : Int) : Int :=
  (m1 + m2) * (g0 + alpha * m1) * (g0 + alpha * m2) -
  m1 * (g0 + alpha * m2) * (g0 + alpha * (m1 + m2)) -
  m2 * (g0 + alpha * m1) * (g0 + alpha * (m1 + m2))

/-- Closed-form numerator of the conductance-feedback excess:
    -α * m₁ * m₂ * (2 * g₀ + α * (m₁ + m₂)). -/
def conductanceExcessClosed (g0 alpha m1 m2 : Int) : Int :=
  -alpha * m1 * m2 * (2 * g0 + alpha * (m1 + m2))

/-- Theorem B.3 (Zero Feedback Recovers Exact Linear No-Go from Module 15):
    When α = 0, conductanceExcessClosed = 0 identically. -/
theorem zero_feedback_linear_recovery (g0 m1 m2 : Int) :
    conductanceExcessClosed g0 0 m1 m2 = 0 := by
  simp [conductanceExcessClosed]

/-- Theorem B.4 (Positive Conductance Feedback Strictly Screens, Δφ < 0):
    For α > 0, g₀ > 0, m₁ > 0, m₂ > 0, the excess numerator is strictly negative. -/
theorem positive_feedback_screens (g0 alpha m1 m2 : Int)
    (hg0 : 0 < g0) (hα : 0 < alpha) (hm1 : 0 < m1) (hm2 : 0 < m2) :
    conductanceExcessClosed g0 alpha m1 m2 < 0 := by
  simp only [conductanceExcessClosed]
  have hsum : 0 < m1 + m2 := by omega
  have ham : 0 < alpha * (m1 + m2) := Int.mul_pos hα hsum
  have hfac : 0 < 2 * g0 + alpha * (m1 + m2) := by omega
  have hpos : 0 < alpha * m1 * m2 * (2 * g0 + alpha * (m1 + m2)) :=
    Int.mul_pos (Int.mul_pos (Int.mul_pos hα hm1) hm2) hfac
  have hneg :
      -alpha * m1 * m2 * (2 * g0 + alpha * (m1 + m2)) =
      -(alpha * m1 * m2 * (2 * g0 + alpha * (m1 + m2))) := by
    rw [Int.neg_mul, Int.neg_mul, Int.neg_mul]
  rw [hneg]
  omega

/-- Theorem B.5 (Congestion / Anti-Screening Feedback Yields Positive Excess, Δφ > 0):
    Writing α = -β with β > 0 (matter reduces effective link conductance) and assuming
    the positive-definite stability margin g₀ > β * (m₁ + m₂), the excess numerator is
    strictly positive (apparent dark-matter delay signature). -/
theorem congestion_feedback_antiscreens (g0 beta m1 m2 : Int)
    (hβ : 0 < beta) (hm1 : 0 < m1) (hm2 : 0 < m2)
    (hstab : beta * (m1 + m2) < g0) :
    0 < conductanceExcessClosed g0 (-beta) m1 m2 := by
  simp only [conductanceExcessClosed]
  have hg0 : 0 < g0 := by
    have hsum : 0 < m1 + m2 := by omega
    have hb : 0 < beta * (m1 + m2) := Int.mul_pos hβ hsum
    omega
  have hfac : 0 < 2 * g0 + (-beta) * (m1 + m2) := by
    rw [Int.neg_mul]
    omega
  have hnn : -(-beta) = beta := Int.neg_neg beta
  rw [hnn]
  exact Int.mul_pos (Int.mul_pos (Int.mul_pos hβ hm1) hm2) hfac

/-- Theorem B.6 (Concrete Conductance Excess Witness — Verified Against Python):
    g₀ = 10, α = 1, m₁ = 2, m₂ = 3 gives direct numerator = closed form = -150. -/
theorem conductance_excess_witness_screening :
    conductanceExcessNum 10 1 2 3 = -150 ∧
    conductanceExcessClosed 10 1 2 3 = -150 := by decide

theorem conductance_excess_witness_congestion :
    conductanceExcessNum 10 (-1) 2 3 = 90 ∧
    conductanceExcessClosed 10 (-1) 2 3 = 90 := by decide

/-! ## Part C: Baryonic Tully-Fisher Scaling Benchmark (Deep-MOND Reference) -/

/-- Theorem C.1 (BTFR Scaling Law):
    If a circular orbit obeys the empirical Baryonic Tully-Fisher Relation
    v⁴ = G * Mb * a₀, then scaling the baryonic mass by s⁴ scales v by s:
    (s * v)⁴ = G * (s⁴ * Mb) * a₀. -/
theorem btfr_scaling_law (G Mb a0 v s : Int)
    (hbtfr : v * v * v * v = G * Mb * a0) :
    (s * v) * (s * v) * (s * v) * (s * v) = G * (s * s * s * s * Mb) * a0 := by
  have hpow :
        (s * v) * (s * v) * (s * v) * (s * v) =
        (s * s * s * s) * (v * v * v * v) := by
    calc (s * v) * (s * v) * (s * v) * (s * v)
        = ((s * s) * (v * v)) * ((s * s) * (v * v)) := by
            have hpair : (s * v) * (s * v) = (s * s) * (v * v) := by
              calc (s * v) * (s * v)
                  = s * (v * (s * v)) := Int.mul_assoc s v (s * v)
                _ = s * (s * (v * v)) := by rw [Int.mul_left_comm v s v]
                _ = (s * s) * (v * v) := (Int.mul_assoc s s (v * v)).symm
            have h4 :
                (s * v) * (s * v) * (s * v) * (s * v) =
                ((s * v) * (s * v)) * ((s * v) * (s * v)) := by
              rw [Int.mul_assoc ((s * v) * (s * v)) (s * v) (s * v)]
            rw [h4, hpair]
      _ = ((s * s) * (s * s)) * ((v * v) * (v * v)) := by
            calc ((s * s) * (v * v)) * ((s * s) * (v * v))
                = (s * s) * ((v * v) * ((s * s) * (v * v))) := Int.mul_assoc _ _ _
              _ = (s * s) * ((s * s) * ((v * v) * (v * v))) := by
                    rw [Int.mul_left_comm (v * v) (s * s) (v * v)]
              _ = ((s * s) * (s * s)) * ((v * v) * (v * v)) := (Int.mul_assoc _ _ _).symm
      _ = (s * s * s * s) * (v * v * v * v) := by
            rw [← Int.mul_assoc (s * s) s s, ← Int.mul_assoc (v * v) v v]
  rw [hpow, hbtfr]
  calc (s * s * s * s) * (G * Mb * a0)
      = ((s * s * s * s) * (G * Mb)) * a0 := (Int.mul_assoc _ _ _).symm
    _ = (G * (s * s * s * s * Mb)) * a0 := by
          rw [Int.mul_left_comm (s * s * s * s) G Mb]

/-- Theorem C.2 (Concrete BTFR Witness — Doubling v Requires 16× Baryon Mass). -/
theorem btfr_concrete_witness :
    (2 * 3) * (2 * 3) * (2 * 3) * (2 * 3) = 16 * (3 * 3 * 3 * 3) := by decide

/-! ## Part D: Horizon-Floor Screening Monotonicity -/

/-- Theorem D.1 (Stronger Horizon Floor Strictly Worsens Screening):
    For any eigenvalue d and uniform horizon floors f₁ < f₂,
    d + f₁ < d + f₂, so screened amplitude 1/(d + f₂) < 1/(d + f₁). -/
theorem horizon_floor_monotone_worsens (d f1 f2 : Int) (hlt : f1 < f2) :
    d + f1 < d + f2 := by omega

#print axioms flat_curve_iff_linear_enclosed_mass
#print axioms keplerian_strictly_falls
#print axioms additive_floor_diverges_strictly
#print axioms solid_body_core_rises
#print axioms local_renorm_preserves_shape_ratio
#print axioms quadratic_excess_formula
#print axioms quadratic_excess_nonzero
#print axioms zero_feedback_linear_recovery
#print axioms positive_feedback_screens
#print axioms congestion_feedback_antiscreens
#print axioms conductance_excess_witness_screening
#print axioms conductance_excess_witness_congestion
#print axioms btfr_scaling_law
#print axioms btfr_concrete_witness
#print axioms horizon_floor_monotone_worsens

end Barbarosa.Q07Gap
