/-
  Project Barbarosa — Q19 Proposal (Pure Lean 4 Core, Zero Mathlib)
  File: formal/proposals/2027-01-01/Q19_ThreeGenerationsGap.lean
  Title: Exclusion of N_gen ≠ 3 from Transitive C3 Triality & Minimal CP Violation
         (with Explicit Axiom-Firewall Insufficiency Lemmas)
  Question: Q19 (Three Generations & C3 Family Symmetry)
  Cross-links: Module 22A (C3 shift S^3 = I), Module 23A (Color-Family commutation),
               Module 24A/24B (S3 trine transport & Jarlskog CP invariant),
               Q21 (Sakharov CP-violation requirement)

  Highest-Leverage Open Gap Addressed:
  Modules 22A/23A/24A formalize properties *given* N_gen = 3 (S^3 = I on triples,
  discrete [colorShift, familyShift] = 0, 3x3 trine matrix), but do NOT prove
  an exclusion lemma ruling out N_gen = 1, 2, 4, 5, ... under explicit axioms.
  This proposal proves:
    (1) Under a transitive C3 orbit (N | 3) AND non-vanishing Dirac-type CKM/PMNS
        CP violation (n_CP(N) >= 1), N_gen = 3 is uniquely forced and every
        N_gen ≠ 3 (including 2 and 4) is excluded.
    (2) Under minimal single-phase CP violation (n_CP(N) = 1), N_gen = 3 is
        uniquely forced even without C3.
    (3) On Fin 3, the C3 generator is fixed-point-free, 2-cycle-free, order-3,
        and transitive.
    (4) For Hermitian n x n octonionic matrices H_n(O), dim_R = 27 uniquely pins n = 3.
    (5) HONEST INSUFFICIENCY / NEGATIVE LEMMAS:
        - Free C3 action alone (3 | N) does NOT exclude N = 6 (or 9, 12, ...).
        - Non-zero CP violation alone (n_CP(N) >= 1) does NOT exclude N = 4.
        - Thus neither hypothesis alone suffices; their conjunction (or exact
          transitivity + CP phase existence) is required, and deriving the
          dynamical origin of C3 from private-clock Axioms 1–3 remains OPEN.

  Axiom Firewall Status:
  - DRAFT (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Repaired proofs; independent pinned Lean check recorded separately.
  - Verify via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Proposals.Q19

/-!
  Part 1 — CKM / Kobayashi–Maskawa CP-Violating Phase Count:
    n_CP(N) = (N - 1)(N - 2) / 2
-/

/-- Number of physical Dirac-type CP phase parameters for N generations after allowed rephasings; does not assert a nonzero phase or exclude additional Majorana phases. -/
def cpPhaseCount (n : Nat) : Nat :=
  ((n - 1) * (n - 2)) / 2

/-- Exact values of n_CP(N) for N = 0, 1, 2, 3, 4, 5. -/
theorem cp_phase_count_small :
    cpPhaseCount 0 = 0 ∧
    cpPhaseCount 1 = 0 ∧
    cpPhaseCount 2 = 0 ∧
    cpPhaseCount 3 = 1 ∧
    cpPhaseCount 4 = 3 ∧
    cpPhaseCount 5 = 6 := by
  decide

/-- Helper: (k + 2) * (k + 1) >= 2 for all Nat k. -/
private theorem mul_succ_ge_two (k : Nat) : (k + 2) * (k + 1) ≥ 2 := by
  have h1 : 2 ≤ k + 2 := by omega
  have h2 : 1 ≤ k + 1 := by omega
  exact Nat.mul_le_mul h1 h2

/-- Helper: (k + 3) * (k + 2) >= 6 for all Nat k. -/
private theorem mul_ge_six (k : Nat) : (k + 3) * (k + 2) ≥ 6 := by
  have h1 : 3 ≤ k + 3 := by omega
  have h2 : 2 ≤ k + 2 := by omega
  exact Nat.mul_le_mul h1 h2

/-- Non-vanishing CP violation (n_CP(N) >= 1) holds if and only if N >= 3. -/
theorem cp_phase_positive_iff_ge_three (n : Nat) :
    cpPhaseCount n ≥ 1 ↔ n ≥ 3 := by
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | k + 3 =>
    constructor
    · intro _; omega
    · intro _
      show ((k + 2) * (k + 1)) / 2 ≥ 1
      have hmul : (k + 2) * (k + 1) ≥ 2 := mul_succ_ge_two k
      omega

/-- A unique physical CP-violating phase (n_CP(N) = 1) holds if and only if N = 3. -/
theorem cp_phase_unique_iff_eq_three (n : Nat) :
    cpPhaseCount n = 1 ↔ n = 3 := by
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | k + 4 =>
    constructor
    · intro h
      have hmul : (k + 3) * (k + 2) ≥ 6 := mul_ge_six k
      have hge3 : ((k + 3) * (k + 2)) / 2 ≥ 3 := by omega
      have : cpPhaseCount (k + 4) = ((k + 3) * (k + 2)) / 2 := rfl
      omega
    · intro h; omega

/-!
  Part 2 — Exact Exclusion Lemma for N_gen ≠ 3
-/

/-- Main exclusion theorem: any generation count N dividing 3 (transitive
    C3 triality orbit) with at least one physical CP-violating phase must equal 3. -/
theorem nGen_eq_three_of_c3_and_cp (n : Nat) (hc3 : n ∣ 3) (hcp : cpPhaseCount n ≥ 1) :
    n = 3 := by
  have hge3 : n ≥ 3 := (cp_phase_positive_iff_ge_three n).mp hcp
  have hle3 : n ≤ 3 := Nat.le_of_dvd (by decide : 0 < 3) hc3
  omega

/-- Explicit contrapositive exclusion lemma for any N ≠ 3. -/
theorem nGen_ne_three_excluded (n : Nat) (hne : n ≠ 3) :
    ¬ (n ∣ 3 ∧ cpPhaseCount n ≥ 1) := by
  intro ⟨hc3, hcp⟩
  exact hne (nGen_eq_three_of_c3_and_cp n hc3 hcp)

/-- Explicit concrete exclusions of N = 0, 1, 2, 4, 5, 6 under the stated axioms. -/
theorem explicit_exclusions_0_1_2_4_5_6 :
    ¬ (0 ∣ 3 ∧ cpPhaseCount 0 ≥ 1) ∧
    ¬ (1 ∣ 3 ∧ cpPhaseCount 1 ≥ 1) ∧
    ¬ (2 ∣ 3 ∧ cpPhaseCount 2 ≥ 1) ∧
    ¬ (4 ∣ 3 ∧ cpPhaseCount 4 ≥ 1) ∧
    ¬ (5 ∣ 3 ∧ cpPhaseCount 5 ≥ 1) ∧
    ¬ (6 ∣ 3 ∧ cpPhaseCount 6 ≥ 1) := by
  decide

/-!
  Part 3 — Honest Firewall / Insufficiency (Negative) Lemmas
-/

/-- Negative result 1: a free C3 action alone (3 | N, without transitivity/minimality)
    does NOT exclude higher multiples of 3 such as N = 6. -/
theorem free_c3_alone_does_not_exclude_six :
    ∃ n : Nat, n ≠ 3 ∧ n ≥ 3 ∧ 3 ∣ n :=
  ⟨6, by decide⟩

/-- Negative result 2: requiring CP violation alone (n_CP(N) >= 1) does NOT exclude
    a fourth generation (N = 4 has 3 independent CP phases). -/
theorem cp_violation_alone_does_not_exclude_four :
    ∃ n : Nat, n ≠ 3 ∧ cpPhaseCount n ≥ 1 :=
  ⟨4, by decide⟩

/-- Negative result 3: a transitive C3 orbit alone (N | 3) without CP violation
    does NOT exclude the trivial single-generation case N = 1. -/
theorem transitive_c3_alone_does_not_exclude_one :
    ∃ n : Nat, n ≠ 3 ∧ n ≥ 1 ∧ n ∣ 3 :=
  ⟨1, by decide⟩

/-!
  Part 4 — Finite Triality / C3 Orbit Properties on Fin 3
-/

/-- Canonical C3 cyclic shift generator on three generations Fin 3. -/
def c3Next (i : Fin 3) : Fin 3 :=
  ⟨(i.val + 1) % 3, Nat.mod_lt _ (by decide)⟩

/-- Order-3, fixed-point-free, 2-cycle-free, and transitive orbit on Fin 3. -/
theorem c3_fin3_order_three (i : Fin 3) :
    c3Next (c3Next (c3Next i)) = i := by
  apply Fin.ext
  simp only [c3Next]
  omega

theorem c3_fin3_fixed_point_free (i : Fin 3) :
    c3Next i ≠ i := by
  intro h
  have hv := congrArg Fin.val h
  simp only [c3Next] at hv
  omega

theorem c3_fin3_no_two_cycle (i : Fin 3) :
    c3Next (c3Next i) ≠ i := by
  intro h
  have hv := congrArg Fin.val h
  simp only [c3Next] at hv
  omega

theorem c3_fin3_transitive (i j : Fin 3) :
    i = j ∨ c3Next i = j ∨ c3Next (c3Next i) = j := by
  simp only [Fin.ext_iff, c3Next]
  omega

/-!
  Part 5 — Hermitian Matrix Dimension Check for Albert Algebra J_3(O)
  dim_R H_n(A) = n + (n * (n - 1) / 2) * d
-/

/-- Real dimension of n x n Hermitian matrices over a real algebra of dimension d. -/
def hermitianDim (n d : Nat) : Nat :=
  n + (n * (n - 1) / 2) * d

/-- Exact octonionic (d = 8) Hermitian matrix dimensions for n = 1, 2, 3, 4. -/
theorem octonion_hermitian_dims :
    hermitianDim 1 8 = 1 ∧
    hermitianDim 2 8 = 10 ∧
    hermitianDim 3 8 = 27 ∧
    hermitianDim 4 8 = 52 := by
  decide

/-- Among all n x n octonionic Hermitian matrix spaces, dim_R = 27 uniquely pins n = 3. -/
theorem albert_dim_27_iff_n_eq_three (n : Nat) :
    hermitianDim n 8 = 27 ↔ n = 3 := by
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | k + 4 =>
    constructor
    · intro h
      have hmul : (k + 4) * (k + 3) ≥ 12 := by
        have h1 : 4 ≤ k + 4 := by omega
        have h2 : 3 ≤ k + 3 := by omega
        exact Nat.mul_le_mul h1 h2
      have hdiv : (k + 4) * (k + 3) / 2 ≥ 6 := by omega
      have hterm : ((k + 4) * (k + 3) / 2) * 8 ≥ 48 := by
        exact Nat.mul_le_mul hdiv (Nat.le_refl 8)
      have : hermitianDim (k + 4) 8 = (k + 4) + ((k + 4) * (k + 3) / 2) * 8 := rfl
      omega
    · intro h; omega

/-!
  Axiom Firewall Audit Commands (verify standard axioms only in Lean 4 kernel)
-/
#print axioms cp_phase_count_small
#print axioms cp_phase_positive_iff_ge_three
#print axioms cp_phase_unique_iff_eq_three
#print axioms nGen_eq_three_of_c3_and_cp
#print axioms nGen_ne_three_excluded
#print axioms explicit_exclusions_0_1_2_4_5_6
#print axioms free_c3_alone_does_not_exclude_six
#print axioms cp_violation_alone_does_not_exclude_four
#print axioms transitive_c3_alone_does_not_exclude_one
#print axioms c3_fin3_order_three
#print axioms c3_fin3_fixed_point_free
#print axioms c3_fin3_no_two_cycle
#print axioms c3_fin3_transitive
#print axioms octonion_hermitian_dims
#print axioms albert_dim_27_iff_n_eq_three

end ProjectBarbarosa.Proposals.Q19
