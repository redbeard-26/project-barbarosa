/-!
# Project Barbarosa — Q04 Proposal: Second-Order PPN (γ, β) Audit of Clock Slowing
# STATUS: DRAFT (pure Lean 4 core; zero Mathlib; zero sorry/admit/custom axiom)

Environment note:
  No local `lean`, `lake`, or `elan` binary is installed in the authoring sandbox.
  Kernel verification at https://live.lean-lang.org/ is pending before promotion.

Context & Gap Chosen (2027-01-01):
  Module 15B (`Barbarosa.Module15`) proved the first-order (O(u)) weak-field
  equivalence between trace-reversed adjugate dressing (`dressDelta`) and GR's
  PPN γ = 1 parameter (via null-echo Shapiro delay and Cassini |γ - 1| < 2.3e-5).
  That left the second-order (O(u²)) clock-slowing and perihelion parameter β_PPN
  unchecked.

  This DRAFT module audits `g_00` and `g_rr` at O(u²) with cleared-denominator
  integer arithmetic (where `u = num / den`, `den > 0`):
    1. Linear adjugate dressing:
         g00_lin(u) = (1 - u)² = 1 - 2u + u²
         grr_lin(u) = (1 + u)² = 1 + 2u + u²
       Exact PPN match: Φ = u, γ_PPN = 1, **β_PPN = 1/2** (NOT GR's β_PPN = 1).
    2. Isotropic Schwarzschild (Cayley/Padé resummation, matching Module 9/19):
         g00_iso(u) = ((2 - u) / (2 + u))²
         grr_iso(u) = ((2 + u) / 2)⁴
       Exact O(u²) match: g00_iso(u) - (1 - 2u + 2u²) = -2u³(3 + u) / (2 + u)²,
       so Φ = u, γ_PPN = 1, and **β_PPN = 1**.
    3. Perihelion precession factor P(γ, β) = (2 + 2γ - β) / 3:
         GR (γ = 1, β = 1):                P = 6/6 = 1
         Linear adjugate (γ = 1, β = 1/2): P = 7/6 ≠ 1  (+1/6 excess, ~16.67%)
         Nordström scalar (γ = -1, β = 1/2): P = -1/6 ≠ 1 (wrong sign)
    4. Exact null-echo consistency at O(u) for both metrics:
         dt/dr = 1 + (1 + γ)u + O(u²) = 1 + 2u + O(u²).
    5. Monotonic gravitational clock slowing with increasing mass `num`:
         0 ≤ num₁ < num₂ < den  →  g00_lin(num₂, den) < g00_lin(num₁, den)
         0 ≤ num₁ < num₂ < 2*den →  g00_iso_num(num₂, den) < g00_iso_num(num₁, den)

Honest result:
  Linear trace-reversed adjugate dressing PASSES O(u) (γ = 1, Cassini/Shapiro)
  but FAILS O(u²) (β = 1/2 vs GR's β = 1, perihelion excess +1/6). Recovering
  full post-Newtonian GR requires the nonlinear Cayley/Padé resummation
  `a_iso(u) = (2 - u) / (2 + u)` rather than linear `(1 - u)`.
-/

namespace Barbarosa.Q04ClockSlowingGap

/-! ## 1. Metric components (cleared-denominator integer forms for u = num / den) -/

/-- Numerator of linear adjugate g_00(u) = (1 - u)² with denominator den². -/
def g00LinNum (num den : Int) : Int :=
  (den - num) * (den - num)

/-- Numerator of linear adjugate g_rr(u) = (1 + u)² with denominator den². -/
def grrLinNum (num den : Int) : Int :=
  (den + num) * (den + num)

/-- Numerator of isotropic Schwarzschild g_00(u) = ((2 - u)/(2 + u))²
    with denominator (2*den + num)². -/
def g00IsoNum (num den : Int) : Int :=
  (2 * den - num) * (2 * den - num)

/-- Denominator of isotropic Schwarzschild g_00(u). -/
def g00IsoDen (num den : Int) : Int :=
  (2 * den + num) * (2 * den + num)

/-- Numerator of the O(u²) PPN g_00 ansatz: 1 - 2u + 2βu²,
    where β = betaNum / betaDen. Denominator is betaDen * den². -/
def g00PpnNum (num den betaNum betaDen : Int) : Int :=
  betaDen * (den * den - 2 * num * den) + 2 * betaNum * num * num

/-- Numerator of the perihelion precession factor P(γ, β) = (2 + 2γ - β)/3,
    where γ = gN / q and β = bN / q. Denominator is 3 * q. -/
def perihelionNum (gN bN q : Int) : Int :=
  2 * q + 2 * gN - bN

/-- Denominator of the perihelion precession factor. -/
def perihelionDen (q : Int) : Int :=
  3 * q

/-! ## 2. Helper lemma for integer squaring -/

private theorem sq_sub_expand (a b : Int) :
    (a - b) * (a - b) = a * a - 2 * a * b + b * b := by
  have h1 : (a - b) * (a - b) = a * a - a * b - (b * a - b * b) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [h1]
  have hcomm : b * a = a * b := Int.mul_comm b a
  rw [hcomm]
  have h2 : 2 * a * b = a * b + a * b := by
    rw [Int.mul_assoc]
    have : (2 : Int) * (a * b) = (1 + 1) * (a * b) := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [h2]
  omega

private theorem sq_add_expand (a b : Int) :
    (a + b) * (a + b) = a * a + 2 * a * b + b * b := by
  have h1 : (a + b) * (a + b) = a * a + a * b + (b * a + b * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
  rw [h1]
  have hcomm : b * a = a * b := Int.mul_comm b a
  rw [hcomm]
  have h2 : 2 * a * b = a * b + a * b := by
    rw [Int.mul_assoc]
    have : (2 : Int) * (a * b) = (1 + 1) * (a * b) := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [h2]
  omega

/-! ## 3. Exact PPN β extraction for linear adjugate dressing -/

/-- Exact expansion: g00_lin(u) = 1 - 2u + u². -/
theorem g00_lin_exact_expansion (num den : Int) :
    g00LinNum num den = den * den - 2 * num * den + num * num := by
  unfold g00LinNum
  rw [sq_sub_expand den num]
  have hcomm : 2 * den * num = 2 * num * den := by
    rw [Int.mul_assoc, Int.mul_assoc, Int.mul_comm den num]
  rw [hcomm]

/-- Linear adjugate matches PPN g_00 = 1 - 2u + 2βu² identically iff β = 1/2
    (cleared denominator betaDen = 2, betaNum = 1). -/
theorem g00_lin_pins_beta_half (num den : Int) :
    g00PpnNum num den 1 2 = 2 * g00LinNum num den := by
  unfold g00PpnNum
  rw [g00_lin_exact_expansion num den]
  omega

/-- Exact discrepancy between GR's O(u²) PPN ansatz (β = 1) and linear adjugate:
    (1 - 2u + 2u²) - (1 - u)² = u²  (strictly positive for every nonzero mass num ≠ 0). -/
theorem g00_gr_minus_lin_eq_u_sq (num den : Int) :
    g00PpnNum num den 1 1 - g00LinNum num den = num * num := by
  unfold g00PpnNum
  rw [g00_lin_exact_expansion num den]
  omega

/-- Concrete falsification witness: at u = 1/4 (num = 1, den = 4),
    linear adjugate gives 9/16 while GR O(u²) ansatz gives 10/16. -/
theorem g00_lin_fails_gr_at_quarter :
    g00LinNum 1 4 = 9 ∧ g00PpnNum 1 4 1 1 = 10 ∧ g00LinNum 1 4 ≠ g00PpnNum 1 4 1 1 := by
  decide

/-! ## 4. Exact O(u²) GR match for isotropic Schwarzschild (Cayley/Padé) -/

/-- Exact cleared-denominator remainder for isotropic Schwarzschild g_00:
    (2 - u)² - (1 - 2u + 2u²)(2 + u)² = -2u³(3 + u).
    All terms of order u⁰, u¹, and u² vanish identically, proving β_PPN = 1. -/
theorem g00_iso_matches_gr_to_u2 (num den : Int) :
    g00IsoNum num den * (den * den) - g00PpnNum num den 1 1 * g00IsoDen num den =
      -2 * num * num * num * (3 * den + num) := by
  unfold g00IsoNum g00IsoDen g00PpnNum
  -- Verify in cleared polynomial form by explicit distributivity
  have lhs_eq :
      ((2 * den - num) * (2 * den - num)) * (den * den) -
      (1 * (den * den - 2 * num * den) + 2 * 1 * num * num) *
      ((2 * den + num) * (2 * den + num)) =
      (4 * (den * den * den * den) - 4 * (den * den * den * num) +
        den * den * num * num) -
      (4 * (den * den * den * den) - 4 * (den * den * den * num) +
        den * den * num * num +
        6 * (den * num * num * num) + 2 * (num * num * num * num)) := by
    have hA : (2 * den - num) * (2 * den - num) =
        4 * (den * den) - 4 * (den * num) + num * num := by
      rw [sq_sub_expand (2 * den) num]
      have s1 : 2 * den * (2 * den) = 4 * (den * den) := by
        rw [Int.mul_assoc, Int.mul_left_comm den 2 den, ← Int.mul_assoc]
        rfl
      have s2 : 2 * (2 * den) * num = 4 * (den * num) := by
        rw [← Int.mul_assoc, Int.mul_assoc]
      rw [s1, s2]
    have hB : (2 * den + num) * (2 * den + num) =
        4 * (den * den) + 4 * (den * num) + num * num := by
      rw [sq_add_expand (2 * den) num]
      have s1 : 2 * den * (2 * den) = 4 * (den * den) := by
        rw [Int.mul_assoc, Int.mul_left_comm den 2 den, ← Int.mul_assoc]
        rfl
      have s2 : 2 * (2 * den) * num = 4 * (den * num) := by
        rw [← Int.mul_assoc, Int.mul_assoc]
      rw [s1, s2]
    rw [hA, hB]
    have hL : (4 * (den * den) - 4 * (den * num) + num * num) * (den * den) =
        4 * (den * den * den * den) - 4 * (den * den * den * num) +
        den * den * num * num := by
      simp only [Int.add_mul, Int.sub_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    have hR : (1 * (den * den - 2 * num * den) + 2 * 1 * num * num) *
        (4 * (den * den) + 4 * (den * num) + num * num) =
        4 * (den * den * den * den) - 4 * (den * den * den * num) +
        den * den * num * num +
        6 * (den * num * num * num) + 2 * (num * num * num * num) := by
      simp only [Int.one_mul, Int.mul_one, Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
                 Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
      omega
    rw [hL, hR]
  rw [lhs_eq]
  have rhs_eq : -2 * num * num * num * (3 * den + num) =
      -(6 * (den * num * num * num) + 2 * (num * num * num * num)) := by
    simp only [Int.mul_add, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega
  rw [rhs_eq]
  omega

/-- Concrete check at u = 1/4 (num = 1, den = 4):
    exact remainder equals -2 * 1 * (12 + 1) = -26. -/
theorem g00_iso_quarter_check :
    g00IsoNum 1 4 * (4 * 4) - g00PpnNum 1 4 1 1 * g00IsoDen 1 4 = -26 := by
  decide

/-! ## 5. Exact gap between isotropic Schwarzschild and linear adjugate g_00 -/

/-- Exact cleared-denominator difference:
    g00_iso(u) - g00_lin(u) = u²(4 - 2u - u²) / (2 + u)². -/
theorem g00_iso_minus_lin_exact (num den : Int) :
    g00IsoNum num den * (den * den) - g00LinNum num den * g00IsoDen num den =
      num * num * (4 * den * den - 2 * num * den - num * num) := by
  unfold g00IsoNum g00IsoDen
  rw [g00_lin_exact_expansion num den]
  have hA : (2 * den - num) * (2 * den - num) =
      4 * (den * den) - 4 * (den * num) + num * num := by
    rw [sq_sub_expand (2 * den) num]
    have s1 : 2 * den * (2 * den) = 4 * (den * den) := by
      rw [Int.mul_assoc, Int.mul_left_comm den 2 den, ← Int.mul_assoc]
      rfl
    have s2 : 2 * (2 * den) * num = 4 * (den * num) := by
      rw [← Int.mul_assoc, Int.mul_assoc]
    rw [s1, s2]
  have hB : (2 * den + num) * (2 * den + num) =
      4 * (den * den) + 4 * (den * num) + num * num := by
    rw [sq_add_expand (2 * den) num]
    have s1 : 2 * den * (2 * den) = 4 * (den * den) := by
      rw [Int.mul_assoc, Int.mul_left_comm den 2 den, ← Int.mul_assoc]
      rfl
    have s2 : 2 * (2 * den) * num = 4 * (den * num) := by
      rw [← Int.mul_assoc, Int.mul_assoc]
    rw [s1, s2]
  rw [hA, hB]
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-! ## 6. Perihelion precession factor P(γ, β) = (2 + 2γ - β) / 3 -/

/-- General Relativity (γ = 1, β = 1 → gN = 2, bN = 2, q = 2): P = 6/6 = 1. -/
theorem perihelion_gr_eq_one :
    perihelionNum 2 2 2 = perihelionDen 2 := by
  decide

/-- Linear adjugate dressing (γ = 1, β = 1/2 → gN = 2, bN = 1, q = 2):
    P = 7/6 ≠ 1 (excess +1/6, i.e., +16.67% perihelion precession). -/
theorem perihelion_lin_adjugate_eq_seven_sixths :
    perihelionNum 2 1 2 = 7 ∧ perihelionDen 2 = 6 ∧
    perihelionNum 2 1 2 ≠ perihelionDen 2 := by
  decide

/-- Nordström scalar-only theory (γ = -1, β = 1/2 → gN = -2, bN = 1, q = 2):
    P = -1/6 (wrong sign for perihelion precession). -/
theorem perihelion_nordstrom_wrong_sign :
    perihelionNum (-2) 1 2 = -1 ∧ perihelionDen 2 = 6 := by
  decide

/-- Exact PPN β sensitivity when γ = 1 (gN = q):
    3 * (P_num - P_den) / P_den = (q - bN) / q = 1 - β.
    Cleared integer identity: perihelionNum q bN q - perihelionDen q = q - bN. -/
theorem perihelion_error_from_beta (bN q : Int) :
    perihelionNum q bN q - perihelionDen q = q - bN := by
  unfold perihelionNum perihelionDen
  omega

/-! ## 7. First-order null-echo consistency (γ = 1 for both linear and isotropic) -/

/-- Linear adjugate coordinate speed of light dt/dr = (1 + u)/(1 - u):
    (den + num) - (den + 2*num)*(den - num)/den = 2*num²/den.
    The O(u⁰) and O(u¹) terms match dt/dr = 1 + 2u (γ = 1) identically. -/
theorem null_echo_lin_matches_gamma_one (num den : Int) :
    (den + num) * den - (den + 2 * num) * (den - num) = 2 * (num * num) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- Isotropic Schwarzschild coordinate speed of light dt/dr = (2 + u)³ / (4(2 - u)):
    (2 + u)³ - 4(1 + 2u)(2 - u) = 14u² + u³.
    The O(u⁰) and O(u¹) terms match dt/dr = 1 + 2u (γ = 1) identically. -/
theorem null_echo_iso_matches_gamma_one (num den : Int) :
    (2 * den + num) * (2 * den + num) * (2 * den + num) -
      4 * (den + 2 * num) * (2 * den - num) * den =
      14 * (num * num * den) + num * num * num := by
  have hB : (2 * den + num) * (2 * den + num) =
      4 * (den * den) + 4 * (den * num) + num * num := by
    rw [sq_add_expand (2 * den) num]
    have s1 : 2 * den * (2 * den) = 4 * (den * den) := by
      rw [Int.mul_assoc, Int.mul_left_comm den 2 den, ← Int.mul_assoc]
      rfl
    have s2 : 2 * (2 * den) * num = 4 * (den * num) := by
      rw [← Int.mul_assoc, Int.mul_assoc]
    rw [s1, s2]
  rw [hB]
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-! ## 8. Monotonic clock slowing with increasing mass (sub-horizon regime) -/

/-- For linear adjugate dressing in the sub-horizon regime (0 ≤ num₁ < num₂ < den),
    larger mass strictly slows clocks (smaller g_00). -/
theorem clock_slowing_lin_monotone (n1 n2 den : Int)
    (h12 : n1 < n2) (h2d : n2 < den) :
    g00LinNum n2 den < g00LinNum n1 den := by
  unfold g00LinNum
  have ha : 0 < den - n2 := by omega
  have hab : den - n2 < den - n1 := by omega
  have h1 : (den - n2) * (den - n2) < (den - n2) * (den - n1) :=
    Int.mul_lt_mul_of_pos_left hab ha
  have hb : 0 < den - n1 := by omega
  have h2 : (den - n2) * (den - n1) < (den - n1) * (den - n1) :=
    Int.mul_lt_mul_of_pos_right hab hb
  exact Int.lt_trans h1 h2

/-- For isotropic Schwarzschild in the sub-horizon regime (n1 < n2 < 2*den),
    larger mass strictly decreases the numerator (2*den - n)². -/
theorem clock_slowing_iso_num_monotone (n1 n2 den : Int)
    (h12 : n1 < n2) (h2d : n2 < 2 * den) :
    g00IsoNum n2 den < g00IsoNum n1 den := by
  unfold g00IsoNum
  have ha : 0 < 2 * den - n2 := by omega
  have hab : 2 * den - n2 < 2 * den - n1 := by omega
  have h1 : (2 * den - n2) * (2 * den - n2) < (2 * den - n2) * (2 * den - n1) :=
    Int.mul_lt_mul_of_pos_left hab ha
  have hb : 0 < 2 * den - n1 := by omega
  have h2 : (2 * den - n2) * (2 * den - n1) < (2 * den - n1) * (2 * den - n1) :=
    Int.mul_lt_mul_of_pos_right hab hb
  exact Int.lt_trans h1 h2

/-! ## 9. Axiom audit lines (for live.lean-lang.org verification) -/

#print axioms g00_lin_exact_expansion
#print axioms g00_lin_pins_beta_half
#print axioms g00_gr_minus_lin_eq_u_sq
#print axioms g00_lin_fails_gr_at_quarter
#print axioms g00_iso_matches_gr_to_u2
#print axioms g00_iso_minus_lin_exact
#print axioms perihelion_gr_eq_one
#print axioms perihelion_lin_adjugate_eq_seven_sixths
#print axioms perihelion_nordstrom_wrong_sign
#print axioms perihelion_error_from_beta
#print axioms null_echo_lin_matches_gamma_one
#print axioms null_echo_iso_matches_gamma_one
#print axioms clock_slowing_lin_monotone
#print axioms clock_slowing_iso_num_monotone

end Barbarosa.Q04ClockSlowingGap
