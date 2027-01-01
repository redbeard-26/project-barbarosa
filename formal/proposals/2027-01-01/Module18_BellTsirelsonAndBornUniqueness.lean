/-
  Project Barbarosa — Canonical Lean 4 Formalization
  Module 18: Bell–CHSH Bounds, Exact No-Signaling, Born Exponent p=2 Uniqueness
             & Single-Quantum Anti-Bunching (Pure Lean 4 Core Mirror of Modules 7–8)
  Targets: Q08 (Bell/EPR/Tsirelson/No-Signaling), Q11 (Born Rule |ψ|²),
           and cross-link Q10 (Single-Quantum Anti-Bunching & Chebyshev Ceiling)


  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/.
  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Multi-mode Gram positivity (Q ≥ 0, Axiom 3) and additive orthogonal channel
      budget remain explicit Axiom 3 / operational inputs, NOT derived from pure logic.
-/


namespace ProjectBarbarosa.Module18


/-! ## Part 18A (Q08): Bell–CHSH Classical Bound, Tsirelson Square & No-Signaling -/


/-- CHSH polynomial S(a0, a1, b0, b1) = a0*(b0 + b1) + a1*(b0 - b1). -/
def chsh (a0 a1 b0 b1 : Int) : Int :=
  a0 * (b0 + b1) + a1 * (b0 - b1)


/-- Classical local hidden-variable bound: |S| ≤ 2 for every deterministic assignment in {-1, +1}⁴. -/
theorem chsh_classical_bound_exhaustive :
    ∀ a0 a1 b0 b1 : Bool,
      let v : Bool → Int := fun b => if b then 1 else -1
      let s := chsh (v a0) (v a1) (v b0) (v b1)
      -2 ≤ s ∧ s ≤ 2 := by
  decide


/-- Squared hierarchy separating classical (2²=4), quantum Tsirelson ((2√2)²=8), and PR-box (4²=16). -/
theorem tsirelson_regime_hierarchy :
    (2 : Nat) ^ 2 < 8 ∧ 8 < (4 : Nat) ^ 2 := by
  decide


/-- Exact integer test for the squared Tsirelson bound S² ≤ 8 (i.e. |S| ≤ 2√2). -/
def satisfiesTsirelsonSq (sNum sDen : Int) : Prop :=
  sNum * sNum ≤ 8 * sDen * sDen


/-- Popescu–Rohrlich (PR) square-bit box (S = 4) strictly violates the squared Tsirelson bound. -/
theorem pr_box_violates_tsirelson_sq : ¬ satisfiesTsirelsonSq 4 1 := by
  unfold satisfiesTsirelsonSq
  omega


/-- Bipartite joint probability table (numerators over a shared positive denominator). -/
structure JointTable where
  p00 : Int
  p01 : Int
  p10 : Int
  p11 : Int
deriving Repr, DecidableEq


/-- Bob's marginal for outcome 0 (sum over Alice's outcomes 0 and 1). -/
def bobMarg0 (t : JointTable) : Int := t.p00 + t.p10


/-- Bob's marginal for outcome 1 (sum over Alice's outcomes 0 and 1). -/
def bobMarg1 (t : JointTable) : Int := t.p01 + t.p11


/-- Marginal no-signaling: Bob's marginals match across Alice's settings a0 and a1. -/
def bobNoSignaling (t_a0 t_a1 : JointTable) : Prop :=
  bobMarg0 t_a0 = bobMarg0 t_a1 ∧ bobMarg1 t_a0 = bobMarg1 t_a1


/-- PR box table for correlated branch (x·y = 0): P(00) = P(11) = 1/2 (scaled by 2). -/
def prCorr : JointTable := ⟨1, 0, 0, 1⟩


/-- PR box table for anti-correlated branch (x·y = 1): P(01) = P(10) = 1/2 (scaled by 2). -/
def prAnti : JointTable := ⟨0, 1, 1, 0⟩


/-- PR box obeys exact marginal no-signaling despite violating Tsirelson's bound (S = 4). -/
theorem pr_box_obeys_no_signaling : bobNoSignaling prCorr prAnti := by
  unfold bobNoSignaling bobMarg0 bobMarg1 prCorr prAnti
  decide


/-! ## Part 18B (Q11 & Q10): Born Exponent p = 2 Uniqueness, Anti-Bunching & Chebyshev Ceiling -/


/-- For the equal superposition state (1/√2, 1/√2), unit additive budget 2*(1/√2)^p = 1
    squared yields 2^p = 4, which uniquely forces p = 2 among all natural exponents. -/
theorem born_exponent_unique_nat (p : Nat) (h : (2 : Nat) ^ p = 4) : p = 2 := by
  cases p with
  | zero => simp at h
  | succ p1 =>
    cases p1 with
    | zero => simp at h
    | succ p2 =>
      cases p2 with
      | zero => rfl
      | succ k =>
        have hge : 8 ≤ (2 : Nat) ^ (k + 3) := by
          calc
            8 = 2 ^ 3 := by decide
            _ ≤ 2 ^ (k + 3) := Nat.pow_le_pow_right (by decide) (by omega)
        omega


/-- Explicit falsification witnesses for non-Born natural exponents p = 1, 3, 4. -/
theorem non_born_exponents_falsified :
    (2 : Nat) ^ 1 ≠ 4 ∧ (2 : Nat) ^ 3 ≠ 4 ∧ (2 : Nat) ^ 4 ≠ 4 := by
  decide


/-- Conserved single-quantum 2-detector amplitude vector (a00, a01, a10, a11). -/
structure TwoDetState where
  a00 : Int
  a01 : Int
  a10 : Int
  a11 : Int
deriving Repr, DecidableEq


/-- A conserved single-quantum excitation has zero amplitude on |00⟩ and |11⟩. -/
def singleQuantumState (cA cB : Int) : TwoDetState :=
  ⟨0, cA, cB, 0⟩


/-- Exact coincidence anti-bunching: P(1_A, 1_B) = 0 and single-click sum preserves total norm. -/
theorem conserved_single_quantum_antibunching (cA cB : Int) :
    let s := singleQuantumState cA cB
    s.a11 * s.a11 = 0 ∧
    s.a00 * s.a00 = 0 ∧
    s.a01 * s.a01 + s.a10 * s.a10 = cA * cA + cB * cB := by
  refine ⟨?_, ?_, ?_⟩ <;> simp [singleQuantumState]


/-- Exact integer AM-GM proof of the Chebyshev variance ceiling:
    4 * k * (N - k) ≤ N²  (equivalent to p*(1 - p) ≤ 1/4 for p = k / N). -/
theorem born_maverick_variance_ceiling (k N : Int) :
    4 * k * (N - k) ≤ N * N := by
  have hsq : 0 ≤ (N - 2 * k) * (N - 2 * k) := Int.mul_self_nonneg (N - 2 * k)
  have hid : N * N - 4 * k * (N - k) = (N - 2 * k) * (N - 2 * k) := by
    simp [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul]
    omega
  omega


/-! ## Axiom Firewall Audit Commands -/


#print axioms chsh_classical_bound_exhaustive
#print axioms tsirelson_regime_hierarchy
#print axioms pr_box_violates_tsirelson_sq
#print axioms pr_box_obeys_no_signaling
#print axioms born_exponent_unique_nat
#print axioms non_born_exponents_falsified
#print axioms conserved_single_quantum_antibunching
#print axioms born_maverick_variance_ceiling


end ProjectBarbarosa.Module18
