/-
  Project Barbarosa — Module 31 (Pure Lean 4 Core, Zero Mathlib)
  Title: Qubit Purity / Bloch-Ball Boundary, Wootters–Zurek No-Cloning Equation &
         Discrete Microstate Multiplicity Equilibrium Peak
  Questions: Q11 (Information Conservation, Unitarity & No-Cloning) &
             Q10 (Thermodynamic Arrow of Time / Second Law)

  Zero overlap with canonical Lean definitions, upstream repairs/counterexamples
  (commit e07e9167), Modules 1–30, or open PRs #26, #28, #29, #31–#37, #41.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Independent repair: replace unavailable Int.mul_self_nonneg with a proved lemma; Lean 4.15.0 check recorded separately.
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module31

private theorem square_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    simpa only [Int.neg_mul_neg] using Int.mul_nonneg hn hn

/-!
  Part 31A — Q11: Qubit Purity Tr(rho^2) in the Bloch Ball & No-Cloning Obstruction
  With Bloch vector (x, y, z) scaled by radius r > 0:
    Tr(rho^2) = (r^2 + x^2 + y^2 + z^2) / (2 * r^2).
-/

/-- Numerator of 2-level purity Tr(rho^2) = (r^2 + x^2 + y^2 + z^2) / (2 * r^2). -/
def purityNum (x y z r : Int) : Int :=
  r * r + x * x + y * y + z * z

/-- Denominator of 2-level purity Tr(rho^2). -/
def purityDen (r : Int) : Int :=
  2 * (r * r)

/-- Any state inside or on the Bloch ball obeys Tr(rho^2) <= 1 (cross-multiplied). -/
theorem purity_le_one_of_bloch_ball (x y z r : Int)
    (hball : x * x + y * y + z * z ≤ r * r) :
    purityNum x y z r ≤ purityDen r := by
  simp only [purityNum, purityDen]
  omega

/-- Exact purity boundary: Tr(rho^2) = 1 iff the Bloch vector lies on the sphere. -/
theorem purity_eq_one_iff_pure_state (x y z r : Int) :
    purityNum x y z r = purityDen r ↔ x * x + y * y + z * z = r * r := by
  simp only [purityNum, purityDen]
  omega

/-- Universal mixed-state floor: Tr(rho^2) >= 1/2 for every real Bloch vector. -/
theorem purity_ge_half (x y z r : Int) :
    r * r ≤ purityNum x y z r := by
  have hx : 0 ≤ x * x := square_nonneg x
  have hy : 0 ≤ y * y := square_nonneg y
  have hz : 0 ≤ z * z := square_nonneg z
  simp only [purityNum]
  omega

/-- Maximally mixed floor: Tr(rho^2) = 1/2 holds iff x = 0, y = 0, and z = 0. -/
theorem purity_eq_half_iff_maximally_mixed (x y z r : Int) :
    purityNum x y z r = r * r ↔ x = 0 ∧ y = 0 ∧ z = 0 := by
  have hx : 0 ≤ x * x := square_nonneg x
  have hy : 0 ≤ y * y := square_nonneg y
  have hz : 0 ≤ z * z := square_nonneg z
  simp only [purityNum]
  constructor
  · intro h
    have hx0 : x * x = 0 := by omega
    have hy0 : y * y = 0 := by omega
    have hz0 : z * z = 0 := by omega
    exact ⟨(Int.mul_eq_zero.mp hx0).elim id id,
           (Int.mul_eq_zero.mp hy0).elim id id,
           (Int.mul_eq_zero.mp hz0).elim id id⟩
  · rintro ⟨rfl, rfl, rfl⟩
    omega

/-- Wootters–Zurek–Dieks No-Cloning Equation (exact integer form):
    If a unitary cloner preserves inner product s = p/q (so p/q = (p/q)^2,
    cross-multiplied as p * q = p * p), then either p = 0 (orthogonal) or p = q (identical). -/
theorem no_cloning_inner_product_obstruction (p q : Int)
    (h : p * q = p * p) :
    p = 0 ∨ p = q := by
  have hfac : p * (q - p) = 0 := by
    rw [Int.mul_sub]
    omega
  rcases Int.mul_eq_zero.mp hfac with hp | hqp
  · exact Or.inl hp
  · exact Or.inr (by omega)

/-!
  Part 31B — Q10: Discrete Microstate Multiplicity & Equilibrium Peak
  Exact binomial coefficient witnesses for N = 2, 4, 6 binary degrees of freedom.
-/

/-- Recursive binomial coefficient C(n, k) on Nat. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Exact equilibrium dominance witnesses for N = 2, 4, and 6 bits. -/
theorem microstate_equilibrium_peaks :
    binom 2 1 = 2 ∧ binom 2 0 < binom 2 1 ∧
    binom 4 2 = 6 ∧ binom 4 1 = 4 ∧ binom 4 0 = 1 ∧
    binom 4 0 < binom 4 1 ∧ binom 4 1 < binom 4 2 ∧
    binom 6 3 = 20 ∧ binom 6 2 = 15 ∧ binom 6 1 = 6 ∧ binom 6 0 = 1 ∧
    binom 6 0 < binom 6 1 ∧ binom 6 1 < binom 6 2 ∧ binom 6 2 < binom 6 3 := by
  decide

/-- Exact Pascal symmetry for even-N macrostates: C(4, k) = C(4, 4 - k) and C(6, k) = C(6, 6 - k). -/
theorem microstate_symmetry_witnesses :
    binom 4 0 = binom 4 4 ∧ binom 4 1 = binom 4 3 ∧
    binom 6 0 = binom 6 6 ∧ binom 6 1 = binom 6 5 ∧ binom 6 2 = binom 6 4 := by
  decide

/-- Total microstate count conservation: sum_{k=0}^{N} C(N, k) = 2^N for N = 2, 4, 6. -/
theorem total_microstates_conserved_witness :
    binom 2 0 + binom 2 1 + binom 2 2 = 4 ∧
    binom 4 0 + binom 4 1 + binom 4 2 + binom 4 3 + binom 4 4 = 16 ∧
    binom 6 0 + binom 6 1 + binom 6 2 + binom 6 3 + binom 6 4 + binom 6 5 + binom 6 6 = 64 := by
  decide

/-!
  Axiom Firewall Audit Commands (run in Lean 4 kernel to verify standard axioms only)
-/
#print axioms purity_le_one_of_bloch_ball
#print axioms purity_eq_one_iff_pure_state
#print axioms purity_ge_half
#print axioms purity_eq_half_iff_maximally_mixed
#print axioms no_cloning_inner_product_obstruction
#print axioms microstate_equilibrium_peaks
#print axioms microstate_symmetry_witnesses
#print axioms total_microstates_conserved_witness

end ProjectBarbarosa.Module31
