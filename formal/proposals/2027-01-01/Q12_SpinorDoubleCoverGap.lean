/-
  Project Barbarosa — Q12 Gap Proposal (Pure Lean 4 Core)
  File: formal/proposals/2027-01-01/Q12_SpinorDoubleCoverGap.lean

  Title: Integer Quaternion Q8 Adjoint Kernel {±1} (finite rotation subgroup),
         2π Link-Twist Sign Flip, 4π Identity & Spin-Statistics Parity Ledger

  Status: Proposal; independent pinned Lean 4.15.0 check, see repair receipt.

  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Builds strictly on pure `Int`, `Nat`, and `Bool` arithmetic.
    - Complements Module 11 (Mathlib) and Module 21B (pure-core SL(2,ℤ) double cover)
      with integer-quaternion identities for the finite subgroup Q8; the continuous SU(2) → SO(3) covering remains outside this model:
        1. Exact Euler four-square norm multiplicativity (`quat_normSq_mul`).
        2. Exact quaternion adjoint homomorphism (`ad_group_hom`), pure-vector
           preservation (`ad_preserves_pure`), and exact kernel invariance under `±1`
           (`ad_neg_eq_self`).
        3. Exact kernel classification: any unit quaternion acting trivially on the
           SO(3) frame `(i, j)` must equal `+1` or `-1` (`ad_kernel_pm_one`).
        4. Exact 2π link-twist sign flip (`rot_2pi_eq_neg_one`), 4π identity
           (`rot_4pi_eq_one`), and integer-spin / SO(3) vector 2π triviality
           (`rot_2pi_vector_eq_one`) without trigonometric Mathlib imports.
        5. Spin-twist parity ledger (`spinPhase (2s) = (-1)^{2s}`) and explicit
           composite-particle rule (`spinPhase (a + b) = spinPhase a * spinPhase b`).
        6. Explicit Axiom Firewall negative witness (`kinematic_4pi_does_not_force_dynamics`):
           a bare 2π sign flip does NOT by itself forbid assigning the wrong exchange
           sign in abstract algebra; the dynamical QFT Spin–Statistics Theorem from
           Axioms 1–3 remains OPEN.
-/

namespace ProjectBarbarosa.Q12Gap

/-! ## Part 1: Pure-Core Integer Quaternions & Euler Four-Square Identity -/

/-- Integer quaternion `q = w + x·i + y·j + z·k`. -/
structure QuatInt where
  w : Int
  x : Int
  y : Int
  z : Int
deriving Repr, DecidableEq

/-- Multiplicative identity `1`. -/
def oneQ : QuatInt := ⟨1, 0, 0, 0⟩

/-- Negative identity `-1` (the nontrivial element of ker(SU(2) → SO(3))). -/
def negOneQ : QuatInt := ⟨-1, 0, 0, 0⟩

/-- Pure imaginary basis units `i, j, k`. -/
def basisI : QuatInt := ⟨0, 1, 0, 0⟩
def basisJ : QuatInt := ⟨0, 0, 1, 0⟩
def basisK : QuatInt := ⟨0, 0, 0, 1⟩

/-- Negation `-q`. -/
def negQ (q : QuatInt) : QuatInt :=
  ⟨-q.w, -q.x, -q.y, -q.z⟩

/-- Quaternion conjugate `q* = w - x·i - y·j - z·k`. -/
def conj (q : QuatInt) : QuatInt :=
  ⟨q.w, -q.x, -q.y, -q.z⟩

/-- Hamilton quaternion product `p * q`. -/
def mul (p q : QuatInt) : QuatInt :=
  ⟨ p.w * q.w - p.x * q.x - p.y * q.y - p.z * q.z
  , p.w * q.x + p.x * q.w + p.y * q.z - p.z * q.y
  , p.w * q.y - p.x * q.z + p.y * q.w + p.z * q.x
  , p.w * q.z + p.x * q.y - p.y * q.x + p.z * q.w ⟩

/-- Squared Euclidean norm `|q|² = w² + x² + y² + z²`. -/
def normSq (q : QuatInt) : Int :=
  q.w * q.w + q.x * q.x + q.y * q.y + q.z * q.z

/-- Scalar embedding `s ↦ s + 0·i + 0·j + 0·k`. -/
def scalarQ (s : Int) : QuatInt := ⟨s, 0, 0, 0⟩

/-- Right identity `q * 1 = q`. -/
theorem mul_oneQ (q : QuatInt) : mul q oneQ = q := by
  cases q
  simp [mul, oneQ]

/-- Left identity `1 * q = q`. -/
theorem oneQ_mul (q : QuatInt) : mul oneQ q = q := by
  cases q
  simp [mul, oneQ]

/-- Conjugation is an anti-involution: `(p * q)* = q* * p*`. -/
theorem conj_mul (p q : QuatInt) :
    conj (mul p q) = mul (conj q) (conj p) := by
  cases p; cases q
  simp only [conj, mul, QuatInt.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    simp [Int.mul_comm, Int.neg_mul, Int.mul_neg, Int.neg_neg] <;> omega

/-- Quaternion multiplication is associative. -/
theorem mul_assoc (a b c : QuatInt) :
    mul (mul a b) c = mul a (mul b c) := by
  cases a; cases b; cases c
  simp only [mul, QuatInt.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    simp [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
          Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] <;> omega

/-- `q * q* = |q|² · 1`. -/
theorem mul_conj_eq_normSq (q : QuatInt) :
    mul q (conj q) = scalarQ (normSq q) := by
  cases q
  simp only [mul, conj, scalarQ, normSq, QuatInt.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    simp [Int.mul_neg, Int.neg_mul, Int.mul_comm] <;> omega

/-- `q* * q = |q|² · 1`. -/
theorem conj_mul_eq_normSq (q : QuatInt) :
    mul (conj q) q = scalarQ (normSq q) := by
  cases q
  simp only [mul, conj, scalarQ, normSq, QuatInt.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    simp [Int.mul_neg, Int.neg_mul, Int.mul_comm] <;> omega

/-- Euler four-square identity: `|p * q|² = |p|² · |q|²`. -/
theorem quat_normSq_mul (p q : QuatInt) :
    normSq (mul p q) = normSq p * normSq q := by
  cases p; cases q
  simp only [normSq, mul,
             Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-! ## Part 2: Adjoint Action SU(2) → SO(3) & Exact Kernel {±1} -/

/-- Adjoint rotation action `Ad(q)(v) = q * v * q*`. -/
def ad (q v : QuatInt) : QuatInt :=
  mul (mul q v) (conj q)

/-- Exact negation invariance: `Ad(-q)(v) = Ad(q)(v)` for all `q, v`. -/
theorem ad_neg_eq_self (q v : QuatInt) :
    ad (negQ q) v = ad q v := by
  cases q; cases v
  simp only [ad, negQ, conj, mul, QuatInt.mk.injEq]
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    simp [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] <;> omega

/-- Group homomorphism: `Ad(p * q)(v) = Ad(p)(Ad(q)(v))`. -/
theorem ad_group_hom (p q v : QuatInt) :
    ad (mul p q) v = ad p (ad q v) := by
  unfold ad
  rw [conj_mul]
  rw [mul_assoc p q v]
  rw [mul_assoc p (mul q v) (mul (conj q) (conj p))]
  rw [← mul_assoc (mul q v) (conj q) (conj p)]
  rw [← mul_assoc p (mul (mul q v) (conj q)) (conj p)]

/-- `Ad(q)` preserves the scalar part of any pure-imaginary vector (`v.w = 0`). -/
theorem ad_preserves_pure (q v : QuatInt) (hv : v.w = 0) :
    (ad q v).w = 0 := by
  cases q; cases v
  simp only at hv
  subst hv
  simp only [ad, conj, mul]
  simp [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
        Int.neg_mul, Int.mul_neg, Int.neg_neg,
        Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- For any unit quaternion (`|q|² = 1`), `Ad(q)` preserves squared length `|v|²`. -/
theorem ad_preserves_normSq (q v : QuatInt) (hq : normSq q = 1) :
    normSq (ad q v) = normSq v := by
  unfold ad
  rw [quat_normSq_mul, quat_normSq_mul]
  have hconj : normSq (conj q) = normSq q := by
    cases q
    simp [normSq, conj, Int.neg_mul_neg]
  rw [hconj, hq]
  omega

/-- Helper: integer square equals 1 iff the integer is `+1` or `-1`. -/
theorem int_sq_eq_one_iff (w : Int) (h : w * w = 1) :
    w = 1 ∨ w = -1 := by
  have hzero : (w - 1) * (w + 1) = 0 := by
    rw [Int.sub_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    omega
  rcases Int.mul_eq_zero.mp hzero with hz | hz <;> omega

/-- Exact kernel classification for integer unit quaternions:
    If a unit quaternion `q` fixes the orthogonal basis vectors `i` and `j`
    under the adjoint action `Ad(q)(v) = q v q*`, then `q = +1` or `q = -1`. -/
theorem ad_kernel_pm_one (q : QuatInt)
    (hunit : normSq q = 1)
    (hi : ad q basisI = basisI)
    (hj : ad q basisJ = basisJ) :
    q = oneQ ∨ q = negOneQ := by
  have hcomm_i : mul q basisI = mul basisI q := by
    have h1 := congrArg (fun t => mul t q) hi
    simp only [ad] at h1
    rw [mul_assoc (mul q basisI) (conj q) q] at h1
    rw [conj_mul_eq_normSq q, hunit] at h1
    change mul (mul q _ ) oneQ = _ at h1
    simpa only [mul_oneQ] using h1
  have hcomm_j : mul q basisJ = mul basisJ q := by
    have h1 := congrArg (fun t => mul t q) hj
    simp only [ad] at h1
    rw [mul_assoc (mul q basisJ) (conj q) q] at h1
    rw [conj_mul_eq_normSq q, hunit] at h1
    change mul (mul q _ ) oneQ = _ at h1
    simpa only [mul_oneQ] using h1
  cases q with
  | mk w x y z =>
    simp [mul, basisI, QuatInt.mk.injEq] at hcomm_i
    simp [mul, basisJ, QuatInt.mk.injEq] at hcomm_j
    have hy : y = 0 := by omega
    have hz : z = 0 := by omega
    have hx : x = 0 := by omega
    subst hx; subst hy; subst hz
    simp only [normSq] at hunit
    have hw_sq : w * w = 1 := by omega
    rcases int_sq_eq_one_iff w hw_sq with hw | hw
    · left; subst hw; rfl
    · right; subst hw; rfl

/-! ## Part 3: 2π Link-Twist Sign Flip & 4π Identity (Zero Mathlib Trig) -/

/-- Exact unit quaternion for a `π` spatial rotation about the z-axis:
    `q(π) = cos(π/2) + k·sin(π/2) = k`. -/
def rotPi : QuatInt := basisK

/-- `rotPi` is a unit quaternion (`|q(π)|² = 1`). -/
theorem rot_pi_is_unit : normSq rotPi = 1 := by
  decide

/-- Exact `2π` spinor sign flip: `q(2π) = q(π)² = -1`. -/
theorem rot_2pi_eq_neg_one : mul rotPi rotPi = negOneQ := by
  decide

/-- Exact `3π` spinor element: `q(3π) = -k`. -/
theorem rot_3pi_eq_neg_rotPi : mul (mul rotPi rotPi) rotPi = negQ rotPi := by
  decide

/-- Exact `4π` spinor identity: `q(4π) = q(π)⁴ = +1`. -/
theorem rot_4pi_eq_one :
    mul (mul (mul rotPi rotPi) rotPi) rotPi = oneQ := by
  decide

/-- Contrast with integer spin (SO(3) vector): a `2π` rotation acts trivially
    on every pure-imaginary 3-vector `v`: `Ad(q(2π))(v) = v`. -/
theorem rot_2pi_vector_eq_one (v : QuatInt) :
    ad (mul rotPi rotPi) v = v := by
  rw [rot_2pi_eq_neg_one]
  cases v
  simp [ad, negOneQ, conj, mul]

/-- A `2π` spinor twist strictly flips every nonzero spinor `q ≠ 0` while leaving
    every SO(3) observable vector `v` invariant. -/
theorem spinor_2pi_flip_vs_vector_trivial (q v : QuatInt)
    (hne : q.w ≠ 0 ∨ q.x ≠ 0 ∨ q.y ≠ 0 ∨ q.z ≠ 0) :
    mul negOneQ q = negQ q ∧ negQ q ≠ q ∧ ad negOneQ v = v := by
  refine ⟨?_, ?_, ?_⟩
  · cases q; simp [mul, negOneQ, negQ]
  · intro heq
    cases q
    simp only at hne
    simp [negQ, QuatInt.mk.injEq] at heq
    rcases hne with hw | hx | hy | hz <;> omega
  · cases v; simp [ad, negOneQ, conj, mul]

/-! ## Part 4: Algebraic 2s Spin-Twist Parity & Explicit Firewall Boundary -/

/-- Kinematic `2π` twist phase `(-1)^{2s}` indexed by `twoS = 2s : Nat`. -/
def spinPhase (twoS : Nat) : Int :=
  if twoS % 2 == 0 then 1 else -1

/-- Integer spins (`2s = 2n`) pick up `+1` under a `2π` twist. -/
theorem boson_even_2s_plus_one (n : Nat) : spinPhase (2 * n) = 1 := by
  unfold spinPhase
  have h : (2 * n) % 2 = 0 := by omega
  simp [h]

/-- Half-integer spins (`2s = 2n + 1`) pick up `-1` under a `2π` twist. -/
theorem fermion_odd_2s_minus_one (n : Nat) : spinPhase (2 * n + 1) = -1 := by
  unfold spinPhase
  have h : (2 * n + 1) % 2 = 1 := by omega
  simp [h]

/-- Every spin (integer or half-integer) returns to `+1` after a `4π` double twist. -/
theorem double_twist_always_plus_one (twoS : Nat) :
    spinPhase twoS * spinPhase twoS = 1 := by
  unfold spinPhase
  split <;> decide

/-- Composite-particle twist parity multiplies:
    two fermions compose to a boson (`(-1)*(-1) = +1`). -/
theorem two_spin_composite_phase (a b : Nat) :
    spinPhase (a + b) = spinPhase a * spinPhase b := by
  unfold spinPhase
  by_cases ha : a % 2 = 0 <;> by_cases hb : b % 2 = 0
  · have hab : (a + b) % 2 = 0 := by omega
    simp [ha, hb, hab]
  · have hab : (a + b) % 2 = 1 := by omega
    simp [ha, hb, hab]
  · have hab : (a + b) % 2 = 1 := by omega
    simp [ha, hb, hab]
  · have hab : (a + b) % 2 = 0 := by omega
    simp [ha, hb, hab]

/-- Explicit Axiom Firewall negative witness:
    A "wrong-statistics" assignment mapping half-integer spin (`twoS = 1`) to `+1`
    and integer spin (`twoS = 2`) also to `+1` still satisfies the bare `4π` involution
    `p² = 1` and multiplicativity (the constant +1 map).
    Therefore, bare kinematic double-cover algebra alone does NOT derive the
    dynamical QFT Spin–Statistics Theorem without microcausality/positivity. -/
def wrongStatsPhase (twoS : Nat) : Int :=
  if twoS % 2 == 0 then 1 else 1

theorem kinematic_4pi_does_not_force_dynamics :
    wrongStatsPhase 1 = 1 ∧
    wrongStatsPhase 1 * wrongStatsPhase 1 = 1 ∧
    wrongStatsPhase 1 ≠ spinPhase 1 := by
  decide

/-! ## Axiom Firewall Audit Commands -/

#print axioms quat_normSq_mul
#print axioms conj_mul
#print axioms mul_assoc
#print axioms ad_neg_eq_self
#print axioms ad_group_hom
#print axioms ad_preserves_pure
#print axioms ad_preserves_normSq
#print axioms ad_kernel_pm_one
#print axioms rot_2pi_eq_neg_one
#print axioms rot_4pi_eq_one
#print axioms rot_2pi_vector_eq_one
#print axioms spinor_2pi_flip_vs_vector_trivial
#print axioms boson_even_2s_plus_one
#print axioms fermion_odd_2s_minus_one
#print axioms double_twist_always_plus_one
#print axioms two_spin_composite_phase
#print axioms kinematic_4pi_does_not_force_dynamics

#print axioms mul_oneQ
#print axioms oneQ_mul
#print axioms mul_conj_eq_normSq
#print axioms conj_mul_eq_normSq
#print axioms int_sq_eq_one_iff
#print axioms rot_pi_is_unit
#print axioms rot_3pi_eq_neg_rotPi

end ProjectBarbarosa.Q12Gap
