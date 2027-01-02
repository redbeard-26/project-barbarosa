/-
  Project Barbarosa — Proposal Draft (Q10: Born Rule Uniqueness Gap)
  File: formal/proposals/2027-01-01/Q10_BornRuleGap.lean

  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/.
  Do NOT treat as canonical; canonical Modules 1–8 and Module 18 remain unchanged.

  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Extends Module 18 (`born_exponent_unique_nat`, which only checked `2^p = 4 → p = 2`)
      by formalizing the two highest-leverage algebraic gaps in Q10 Born-rule uniqueness:
        (1) Busch-style affine frame-function uniqueness on `Herm2` effects (dim = 2),
            contrasted honestly with Bell's (1966) projective-only dim-2 countermodel
            (`bellSign`), which passes every antipodal projector pair yet fails a valid
            3-outcome integer-scaled POVM (`trine0 + trine1 + trine2 = I`).
        (2) Full natural-exponent ruling out of `p ≠ 2` norm rules via exact 3-4-5
            rotational/compositional invariance: `3^p + 4^p = 5^p ↔ p = 2` for ALL `p : Nat`.
    - Open physical inputs (NOT derived here):
        * Why physical measurement probabilities are additive across unsharp POVMs
          (not just projective pairs).
        * Continuous real exponents `p ∈ ℝ` (checked numerically in the companion Python
          bridge test `experiments/q10_lean_bridge_test.py`).
        * Derivation of unique single-outcome selection from unitary branching.
-/

namespace ProjectBarbarosa.Q10BornRuleGap

private theorem sq_nonneg (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    simpa only [Int.neg_mul_neg] using Int.mul_nonneg hn hn


/-! ## Part A: Scaled-Integer `Herm2` Effect Algebra & Born Trace Form -/

/-- Scaled-integer representation of a 2×2 Hermitian operator `Herm2`:
    `E = (e0 · I + ex · σ_x + ey · σ_y + ez · σ_z) / (2 · scale)`. -/
structure Effect2 where
  e0 : Int
  ex : Int
  ey : Int
  ez : Int
deriving Repr, DecidableEq

/-- Zero operator on `Herm2`. -/
def zeroE : Effect2 := ⟨0, 0, 0, 0⟩

/-- Scaled identity operator `s · I` (since `e0 = 2 * s` represents `(2s/2) I`). -/
def idE (s : Int) : Effect2 := ⟨2 * s, 0, 0, 0⟩

/-- Pauli/identity integer basis elements spanning `Herm2`. -/
def basis0 : Effect2 := ⟨1, 0, 0, 0⟩
def basisX : Effect2 := ⟨0, 1, 0, 0⟩
def basisY : Effect2 := ⟨0, 0, 1, 0⟩
def basisZ : Effect2 := ⟨0, 0, 0, 1⟩

/-- Componentwise addition of `Herm2` operators. -/
def addE (a b : Effect2) : Effect2 :=
  ⟨a.e0 + b.e0, a.ex + b.ex, a.ey + b.ey, a.ez + b.ez⟩

/-- Componentwise integer scalar multiplication of `Herm2` operators. -/
def smulE (k : Int) (a : Effect2) : Effect2 :=
  ⟨k * a.e0, k * a.ex, k * a.ey, k * a.ez⟩

/-- Positive semidefiniteness condition on `Herm2`: `e0 ≥ 0` and `|e⃗|² ≤ e0²`. -/
def isPSD (e : Effect2) : Prop :=
  0 ≤ e.e0 ∧ e.ex * e.ex + e.ey * e.ey + e.ez * e.ez ≤ e.e0 * e.e0

/-- Rank-1 projector boundary (`det = 0`, `|e⃗|² = e0²`). -/
def isRank1 (e : Effect2) : Prop :=
  0 ≤ e.e0 ∧ e.ex * e.ex + e.ey * e.ey + e.ez * e.ez = e.e0 * e.e0

/-- Squared Bloch norm `ex² + ey² + ez²`. -/
def blochNormSq (e : Effect2) : Int :=
  e.ex * e.ex + e.ey * e.ey + e.ez * e.ez

/-- Numerator of the Born trace pairing `Tr(ρ E) = bornTraceNum rho e / (2 · scale_ρ · scale_E)`. -/
def bornTraceNum (rho e : Effect2) : Int :=
  rho.e0 * e.e0 + rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez

theorem bornTrace_zero (rho : Effect2) :
    bornTraceNum rho zeroE = 0 := by
  simp [bornTraceNum,zeroE]

theorem bornTrace_add (rho a b : Effect2) :
    bornTraceNum rho (addE a b) = bornTraceNum rho a + bornTraceNum rho b := by
  unfold bornTraceNum addE
  simp [Int.mul_add]
  omega

theorem bornTrace_id (rho : Effect2) (s : Int) :
    bornTraceNum rho (idE s) = 2 * s * rho.e0 := by
  unfold bornTraceNum idE
  simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]

/-- Exact 3D Lagrange identity proving Cauchy–Schwarz on Bloch vectors in pure `Int`. -/
theorem lagrange_bloch_identity (rx ry rz ex ey ez : Int) :
    (rx * rx + ry * ry + rz * rz) * (ex * ex + ey * ey + ez * ez) -
      (rx * ex + ry * ey + rz * ez) * (rx * ex + ry * ey + rz * ez) =
    (rx * ey - ry * ex) * (rx * ey - ry * ex) +
      (ry * ez - rz * ey) * (ry * ez - rz * ey) +
      (rz * ex - rx * ez) * (rz * ex - rx * ez) := by
  simp [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
        Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

/-- Born trace positivity: for any two PSD `Herm2` operators `ρ, E`, `Tr(ρ E) ≥ 0`. -/
theorem bornTrace_nonneg_of_psd (rho e : Effect2)
    (hr : isPSD rho) (he : isPSD e) :
    0 ≤ bornTraceNum rho e := by
  have hlag := lagrange_bloch_identity rho.ex rho.ey rho.ez e.ex e.ey e.ez
  have hsq1 : 0 ≤ (rho.ex * e.ey - rho.ey * e.ex) * (rho.ex * e.ey - rho.ey * e.ex) :=
    sq_nonneg _
  have hsq2 : 0 ≤ (rho.ey * e.ez - rho.ez * e.ey) * (rho.ey * e.ez - rho.ez * e.ey) :=
    sq_nonneg _
  have hsq3 : 0 ≤ (rho.ez * e.ex - rho.ex * e.ez) * (rho.ez * e.ex - rho.ex * e.ez) :=
    sq_nonneg _
  have hcs :
      (rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez) *
        (rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez) ≤
      blochNormSq rho * blochNormSq e := by
    unfold blochNormSq
    omega
  have hnorm_prod :
      blochNormSq rho * blochNormSq e ≤ (rho.e0 * e.e0) * (rho.e0 * e.e0) := by
    have h1 : blochNormSq rho * blochNormSq e ≤ (rho.e0 * rho.e0) * blochNormSq e :=
      Int.mul_le_mul_of_nonneg_right hr.2 (by
        unfold blochNormSq
        have := sq_nonneg e.ex
        have := sq_nonneg e.ey
        have := sq_nonneg e.ez
        omega)
    have h2 : (rho.e0 * rho.e0) * blochNormSq e ≤ (rho.e0 * rho.e0) * (e.e0 * e.e0) :=
      Int.mul_le_mul_of_nonneg_left he.2 (sq_nonneg rho.e0)
    have hrearr : (rho.e0 * rho.e0) * (e.e0 * e.e0) = (rho.e0 * e.e0) * (rho.e0 * e.e0) := by
      simp [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    exact hrearr ▸ Int.le_trans h1 h2
  have hsq_le :
      (rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez) *
        (rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez) ≤
      (rho.e0 * e.e0) * (rho.e0 * e.e0) :=
    Int.le_trans hcs hnorm_prod
  have hprod_nonneg : 0 ≤ rho.e0 * e.e0 := Int.mul_nonneg hr.1 he.1
  unfold bornTraceNum
  -- Show -(rho.e0 * e.e0) ≤ dot by contradiction if dot < -(rho.e0 * e.e0)
  by_cases hneg : 0 ≤ rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez
  · omega
  · have hlt : rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez < 0 := by omega
    let d := rho.ex * e.ex + rho.ey * e.ey + rho.ez * e.ez
    let m := rho.e0 * e.e0
    have hd : d < 0 := hlt
    have hm : 0 ≤ m := hprod_nonneg
    have hsq : d * d ≤ m * m := hsq_le
    by_cases hbad : m + d < 0
    · have hnd : m < -d := by omega
      have h1 : m * m ≤ m * (-d) := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hnd) hm
      have h2 : m * (-d) < (-d) * (-d) := Int.mul_lt_mul_of_pos_right hnd (by omega)
      have h3 : (-d) * (-d) = d * d := Int.neg_mul_neg d d
      omega
    · omega

/-! ## Part B: Busch-Style Affine Frame-Function Uniqueness on `Herm2` -/

/-- Exact decomposition of any `Effect2` into the 4 Pauli/identity basis elements. -/
theorem effect2_basis_decomp (e : Effect2) :
    e = addE (addE (smulE e.e0 basis0) (smulE e.ex basisX))
             (addE (smulE e.ey basisY) (smulE e.ez basisZ)) := by
  cases e
  unfold addE smulE basis0 basisX basisY basisZ
  simp

/-- A Z-linear effect functional on `Herm2` (the finite-arithmetic core of Busch's 2003
    additivity + homogeneity hypothesis on POVM effects). -/
structure LinearEffectFn where
  val : Effect2 → Int
  map_add : ∀ a b : Effect2, val (addE a b) = val a + val b
  map_smul : ∀ (k : Int) (a : Effect2), val (smulE k a) = k * val a

/-- Every `LinearEffectFn` on `Herm2` is uniquely represented as a Born trace pairing
    `bornTraceNum rho e` where `rho` is determined by the 4 basis values. -/
theorem busch_trace_representation (f : LinearEffectFn) (e : Effect2) :
    f.val e = bornTraceNum ⟨f.val basis0, f.val basisX, f.val basisY, f.val basisZ⟩ e := by
  have hdec := effect2_basis_decomp e
  calc
    f.val e = f.val (addE (addE (smulE e.e0 basis0) (smulE e.ex basisX))
                           (addE (smulE e.ey basisY) (smulE e.ez basisZ))) := congrArg f.val hdec
    _ = _ := by
      rw [f.map_add, f.map_add, f.map_add, f.map_smul, f.map_smul, f.map_smul, f.map_smul]
      unfold bornTraceNum
      simp [Int.mul_comm]
      omega

/-- Uniqueness corollary: any two `LinearEffectFn`s agreeing on the 4 Pauli/identity
    basis elements agree identically on every `Herm2` operator. -/
theorem busch_unique_from_basis (f g : LinearEffectFn)
    (h0 : f.val basis0 = g.val basis0)
    (hx : f.val basisX = g.val basisX)
    (hy : f.val basisY = g.val basisY)
    (hz : f.val basisZ = g.val basisZ)
    (e : Effect2) :
    f.val e = g.val e := by
  rw [busch_trace_representation f e, busch_trace_representation g e, h0, hx, hy, hz]

/-! ## Part C: Honest Negative Result — Dim-2 Projective-Only Gleason Countermodel (Bell 1966) -/

/-- Bell's (1966) non-contextual step function on the Bloch sphere:
    returns 1 on the open northern hemisphere (`ez > 0`), 0 on the southern (`ez < 0`),
    and breaks ties antipodally on the equator (`ez = 0`). -/
def bellSign (e : Effect2) : Int :=
  if e.ez > 0 then 1
  else if e.ez < 0 then 0
  else if e.ex > 0 then 1
  else if e.ex < 0 then 0
  else if e.ey > 0 then 1
  else 0

/-- Antipodal partner of a rank-1 projector `P(n)` is `P(-n)`. -/
def antipodal (e : Effect2) : Effect2 :=
  ⟨e.e0, -e.ex, -e.ey, -e.ez⟩

/-- `bellSign` is strictly additive and normalized (`= 1`) on every non-zero antipodal
    rank-1 projector pair `{P(n), P(-n)}` in dimension 2. -/
theorem bellSign_antipodal_additive (e : Effect2)
    (hnz : e.ex ≠ 0 ∨ e.ey ≠ 0 ∨ e.ez ≠ 0) :
    bellSign e + bellSign (antipodal e) = 1 := by
  unfold bellSign antipodal
  by_cases hzpos : e.ez > 0
  · have hnzneg : -e.ez < 0 := by omega
    simp [hzpos, hnzneg, show ¬ 0 < -e.ez by omega]
  · by_cases hzneg : e.ez < 0
    · have hnzpos : -e.ez > 0 := by omega
      simp [hzpos, hzneg, hnzpos]
    · have hz0 : e.ez = 0 := by omega
      simp [hz0]
      by_cases hxpos : e.ex > 0
      · have hnxneg : -e.ex < 0 := by omega
        simp [hxpos, hnxneg, show ¬ 0 < -e.ex by omega]
      · by_cases hxneg : e.ex < 0
        · have hnxpos : -e.ex > 0 := by omega
          simp [hxpos, hxneg, hnxpos]
        · have hx0 : e.ex = 0 := by omega
          simp [hx0]
          have hy_ne : e.ey ≠ 0 := by
            cases hnz with
            | inl h => exact absurd hx0 h
            | inr h =>
              cases h with
              | inl h' => exact h'
              | inr h' => exact absurd hz0 h'
          by_cases hypos : e.ey > 0
          · have hnyneg : -e.ey < 0 := by omega
            simp [hypos, hnyneg, show ¬ 0 < -e.ey by omega]
          · have hyneg : e.ey < 0 := by omega
            have hnypos : -e.ey > 0 := by omega
            simp [hypos, hyneg, hnypos]

/-- Exact integer-scaled 3-outcome trine-like POVM in the x-z plane:
    each operator satisfies `isPSD` and their sum equals `idE 3 = ⟨6, 0, 0, 0⟩`. -/
def trine0 : Effect2 := ⟨2, 0, 0, -2⟩
def trine1 : Effect2 := ⟨2, 1, 0, 1⟩
def trine2 : Effect2 := ⟨2, -1, 0, 1⟩

theorem trine_povm_valid :
    isPSD trine0 ∧ isPSD trine1 ∧ isPSD trine2 ∧
    addE (addE trine0 trine1) trine2 = idE 3 := by
  unfold isPSD trine0 trine1 trine2 addE idE
  decide

/-- Countermodel refutation: `bellSign` sums to `2 ≠ 1` on the valid 3-outcome POVM,
    proving that projective-pair additivity alone fails to enforce Born's trace rule in dim = 2. -/
theorem bellSign_fails_trine_povm :
    bellSign trine0 + bellSign trine1 + bellSign trine2 = 2 ∧
    bellSign trine0 + bellSign trine1 + bellSign trine2 ≠ 1 := by
  unfold bellSign trine0 trine1 trine2
  decide

/-! ## Part D: Ruling Out ALL `p ≠ 2` Natural-Exponent Norm Rules via 3-4-5 Compositionality -/

/-- For all `p ≥ 3`, `3^p + 4^p < 5^p` (exact inductive proof in pure `Nat`). -/
theorem pyth_345_strict_lt_of_ge_three (p : Nat) (hp : 3 ≤ p) :
    3 ^ p + 4 ^ p < 5 ^ p := by
  have hk : ∃ k, p = k + 3 := ⟨p - 3, by omega⟩
  rcases hk with ⟨k, rfl⟩
  clear hp
  induction k with
  | zero => decide
  | succ m ih =>
    change 3 ^ ((m+3)+1) + 4 ^ ((m+3)+1) < 5 ^ ((m+3)+1)
    rw [Nat.pow_succ 3 (m+3), Nat.pow_succ 4 (m+3), Nat.pow_succ 5 (m+3)]
    have hpos : 0 < 5 ^ (m+3) := Nat.pos_pow_of_pos _ (by decide)
    omega

/-- Full natural-exponent uniqueness: among ALL `p : Nat`, the additive `p`-norm rule
    preserves the exact 3-4-5 rotational/compositional state `(3, 4) ↔ (5, 0)` iff `p = 2`. -/
theorem born_exponent_unique_all_nat (p : Nat) :
    3 ^ p + 4 ^ p = 5 ^ p ↔ p = 2 := by
  constructor
  · intro h
    cases p with
    | zero => simp at h
    | succ p1 =>
      cases p1 with
      | zero => simp at h
      | succ p2 =>
        cases p2 with
        | zero => rfl
        | succ k =>
          have hlt := pyth_345_strict_lt_of_ge_three (k + 3) (by omega)
          change 3 ^ (k + 3) + 4 ^ (k + 3) = 5 ^ (k + 3) at h
          omega
  · intro h
    rw [h]

/-! ## Axiom Firewall Audit Commands -/

#print axioms bornTrace_zero
#print axioms bornTrace_add
#print axioms bornTrace_id
#print axioms lagrange_bloch_identity
#print axioms bornTrace_nonneg_of_psd
#print axioms effect2_basis_decomp
#print axioms busch_trace_representation
#print axioms busch_unique_from_basis
#print axioms bellSign_antipodal_additive
#print axioms trine_povm_valid
#print axioms bellSign_fails_trine_povm
#print axioms pyth_345_strict_lt_of_ge_three
#print axioms born_exponent_unique_all_nat

end ProjectBarbarosa.Q10BornRuleGap
