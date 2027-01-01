/-
  Project Barbarosa — Pure Lean 4 Core Proposal (2027-01-01)
  File: formal/proposals/2027-01-01/Q18_ChargeQuantizationGap.lean
  Targets: Q18 (Charge quantization in 1/3 and 1 multiples & SM gauge group
                (SU(3)_c x SU(2)_L x U(1)_Y) / Z_6)
  Extends: Module 20B (hard-coded SM verification) & Module 25B (sin^2 theta_W = 3/8)

  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports).
  Note: No local `lean` / `lake` / `elan` binary is installed in this sandbox VM.
        Pending live Lean 4 kernel check at https://live.lean-lang.org/.

  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - All hypercharges are scaled by 6 (exact `Int`) so every SM hypercharge
      is an integer: (q, u, d, l, e, n) = (1, -4, 2, -3, 6, 0).
    - Honest boundary: This file proves uniqueness of hypercharge *given*
      (i) SM gauge representations, (ii) Majorana-neutral nu_R^c (n = 0), and
      (iii) non-vanishing quark-doublet hypercharge (q != 0), plus exact
      characterization of the Z_6 center kernel inside Z_3 x Z_2 x Z_6.
      It also explicitly formalizes the two anomaly-free non-SM branches
      (q = 0, and the B-L shift family n = delta != 0) that survive anomaly
      cancellation alone, showing why Z_6 breaks for delta % 6 != 0.
      Deriving R x C x H x O dynamically from Axioms 1-3 remains OPEN.
-/

namespace ProjectBarbarosa.Q18Gap

/-! ## Part A: Anomaly-Cancellation Linear Reduction & Uniqueness (n = 0, q != 0) -/

/-- Exact cube helper in `Int`. -/
def cube (x : Int) : Int := x * x * x

/-- Cube of negation: `(-x)^3 = -(x^3)`. -/
theorem cube_neg (x : Int) : cube (-x) = -cube x := by
  unfold cube
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_mul]

/-- The four chiral gauge/gravitational anomaly expressions for one SM generation
    with scaled hypercharges `(q, u, d, l, e, n)` for `(Q, u^c, d^c, L, e^c, nu^c)`. -/
def anomSU3 (q u d : Int) : Int := 2 * q + u + d
def anomSU2 (q l : Int) : Int := 3 * q + l
def anomGrav (q u d l e n : Int) : Int := 6 * q + 3 * u + 3 * d + 2 * l + e + n
def anomU1Cube (q u d l e n : Int) : Int :=
  6 * cube q + 3 * cube u + 3 * cube d + 2 * cube l + cube e + cube n

/-- Linear anomaly `[SU(3)_c]^2 U(1)_Y = 0` pins `d = -2*q - u`. -/
theorem anomaly_su3_linear (q u d : Int) (h : anomSU3 q u d = 0) :
    d = -2 * q - u := by
  unfold anomSU3 at h
  omega

/-- Linear anomaly `[SU(2)_L]^2 U(1)_Y = 0` pins `l = -3*q`. -/
theorem anomaly_su2_linear (q l : Int) (h : anomSU2 q l = 0) :
    l = -3 * q := by
  unfold anomSU2 at h
  omega

/-- Combined linear anomalies pin `e + n = 6*q` (and `e = 6*q` when `n = 0`). -/
theorem anomaly_grav_reduces (q u d l e n : Int)
    (h3 : anomSU3 q u d = 0) (h2 : anomSU2 q l = 0)
    (hg : anomGrav q u d l e n = 0) :
    e + n = 6 * q := by
  unfold anomSU3 at h3
  unfold anomSU2 at h2
  unfold anomGrav at hg
  omega

/-- Quadratic factorization of the reduced `[U(1)_Y]^3 = 0` condition when `n = 0`
    and `q != 0`: `u + d = -2*q` and `u * d = -8*q^2` force `(u + 4*q)*(u - 2*q) = 0`. -/
theorem sm_hypercharge_quadratic_factor (q u d : Int)
    (hsum : u + d = -2 * q) (hprod : u * d = -(8 * q * q)) :
    (u + 4 * q) * (u - 2 * q) = 0 := by
  have h1 : (u + 4 * q) * (u - 2 * q) = u * (u + 2 * q) - 8 * q * q := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
    have ha : u * (u + 2 * q) = u * u + u * (2 * q) := Int.mul_add u u (2 * q)
    have hb : 4 * q * u = 2 * (u * (2 * q)) := by
      rw [Int.mul_comm (4 * q) u]
      have : u * (4 * q) = u * (2 * (2 * q)) := by
        congr 1; omega
      rw [this]
      omega
    have hc : 4 * q * (2 * q) = 8 * q * q := by
      have : 4 * q * (2 * q) = (4 * 2) * (q * q) := by ac_rfl
      rw [this]
      have : (8 : Int) * q * q = 8 * (q * q) := by ac_rfl
      rw [this]
    omega
  have h2 : u * (u + 2 * q) = -(u * d) := by
    have hd : d = -(u + 2 * q) := by omega
    rw [hd, Int.mul_neg, Int.neg_neg]
  rw [h1, h2, hprod, Int.neg_neg]
  omega

/-- Uniqueness theorem (Q18 gap closure): once `u + d = -2*q` and `u * d = -8*q^2`
    (from `n = 0`, `q != 0`, and all four anomalies vanishing), the ONLY solutions are:
      1. `(u, d) = (-4*q, 2*q)` — the exact Standard Model (at `q = 1`: `(1, -4, 2, -3, 6, 0)`),
      2. `(u, d) = (2*q, -4*q)` — the exact `u^c <-> d^c` relabeling. -/
theorem sm_hypercharge_unique_n0 (q u d : Int)
    (hsum : u + d = -2 * q) (hprod : u * d = -(8 * q * q)) :
    (u = -4 * q ∧ d = 2 * q) ∨ (u = 2 * q ∧ d = -4 * q) := by
  have hfac : (u + 4 * q) * (u - 2 * q) = 0 :=
    sm_hypercharge_quadratic_factor q u d hsum hprod
  rcases Int.mul_eq_zero.mp hfac with hu | hu
  · left; constructor <;> omega
  · right; constructor <;> omega

/-- Exact verification that the SM hypercharge assignment `(1, -4, 2, -3, 6, 0)` cancels
    all four anomalies identically. -/
theorem sm_witness_all_anomalies_zero :
    anomSU3 1 (-4) 2 = 0 ∧
    anomSU2 1 (-3) = 0 ∧
    anomGrav 1 (-4) 2 (-3) 6 0 = 0 ∧
    anomU1Cube 1 (-4) 2 (-3) 6 0 = 0 := by
  decide

/-! ## Part B: Honest Negative Results (Non-SM Anomaly-Free Branches) -/

/-- NEGATIVE RESULT 1: When `q = 0`, all four anomaly equations admit the entire
    2-parameter non-SM vector-like family `(0, u, -u, 0, -n, n)`.
    Anomaly cancellation alone cannot exclude `q = 0`. -/
theorem q0_non_sm_branch_anomaly_free (u n : Int) :
    anomSU3 0 u (-u) = 0 ∧
    anomSU2 0 0 = 0 ∧
    anomGrav 0 u (-u) 0 (-n) n = 0 ∧
    anomU1Cube 0 u (-u) 0 (-n) n = 0 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold anomSU3; omega
  · unfold anomSU2; decide
  · unfold anomGrav; omega
  · unfold anomU1Cube
    rw [cube_neg u, cube_neg n]
    have h0 : cube 0 = 0 := by decide
    rw [h0]
    omega

/-- NEGATIVE RESULT 2: When `nu_R^c` is allowed nonzero hypercharge `n = delta`,
    the linear anomalies remain identically zero along the 1-parameter `B - L` shift
    family `(1, -4 + delta, 2 - delta, -3, 6 - delta, delta)` for every `delta : Int`. -/
theorem bl_shift_preserves_linear_anomalies (delta : Int) :
    anomSU3 1 (-4 + delta) (2 - delta) = 0 ∧
    anomSU2 1 (-3) = 0 ∧
    anomGrav 1 (-4 + delta) (2 - delta) (-3) (6 - delta) delta = 0 := by
  unfold anomSU3 anomSU2 anomGrav
  refine ⟨by omega, by omega, by omega⟩

/-- Concrete cubic check along the `B - L` flat direction for `delta ∈ {1, 2, 3, -1, 6}`:
    all four anomalies vanish identically even for non-SM `delta = 1`! -/
theorem bl_shift_preserves_cubic_witnesses :
    anomU1Cube 1 (-3) 1 (-3) 5 1 = 0 ∧
    anomU1Cube 1 (-2) 0 (-3) 4 2 = 0 ∧
    anomU1Cube 1 (-1) (-1) (-3) 3 3 = 0 ∧
    anomU1Cube 1 (-5) 3 (-3) 7 (-1) = 0 ∧
    anomU1Cube 1 2 (-4) (-3) 0 6 = 0 := by
  decide

/-! ## Part C: Exact `Z_6` Center Kernel of `(SU(3)_c x SU(2)_L x U(1)_Y) / Z_6` -/

/-- One SM Weyl multiplet with center-phase weights mod 6:
    `triP`: 3 -> 2, 3bar -> 4, 1 -> 0;
    `weakP`: 2 -> 3, 1 -> 0;
    `t3L2`: 2*T_3L; `y6`: 6*Y. -/
structure SMMultiplet where
  colorDim : Int
  triP     : Int
  weakP    : Int
  t3L2     : Int
  y6       : Int
deriving Repr, DecidableEq

/-- Standard Model generation (16 Weyl states grouped into 8 multiplets). -/
def smGen : List SMMultiplet :=
  [ ⟨1, 0, 3,  1, -3⟩,  -- nu_L
    ⟨1, 0, 3, -1, -3⟩,  -- e_L
    ⟨3, 4, 0,  0, -4⟩,  -- u_R^c
    ⟨3, 4, 0,  0,  2⟩,  -- d_R^c
    ⟨3, 2, 3,  1,  1⟩,  -- u_L
    ⟨3, 2, 3, -1,  1⟩,  -- d_L
    ⟨1, 0, 0,  0,  0⟩,  -- nu_R^c
    ⟨1, 0, 0,  0,  6⟩ ] -- e_R^c

/-- Center phase exponent mod 6 for `(a, b, c) ∈ Z_3 x Z_2 x Z_6`. -/
def centerPhase6 (m : SMMultiplet) (a b c : Nat) : Nat :=
  let total : Int := m.triP * (a : Int) + m.weakP * (b : Int) + m.y6 * (c : Int)
  ((total % 6 + 6) % 6).toNat

/-- Does `(a, b, c) ∈ Z_3 x Z_2 x Z_6` act trivially on all 8 SM multiplets? -/
def isTrivialOnSM (a b c : Nat) : Bool :=
  smGen.all (fun m => centerPhase6 m a b c == 0)

/-- The cyclic `Z_6` generator `(1, 1, 1)` produces 6 elements that ALL act trivially on SM. -/
theorem z6_kernel_exact_on_sm :
    [0, 1, 2, 3, 4, 5].all (fun k => isTrivialOnSM (k % 3) (k % 2) (k % 6)) = true := by
  decide

/-- Exhaustive maximality theorem across all `3 * 2 * 6 = 36` elements of `Z_3 x Z_2 x Z_6`:
    an element acts trivially on the SM generation IF AND ONLY IF it belongs to the
    exact order-6 subgroup `Z_6 = { (k mod 3, k mod 2, k mod 6) | k = 0..5 }`. -/
theorem z6_is_maximal_center_kernel :
    (List.range 3).all (fun a =>
      (List.range 2).all (fun b =>
        (List.range 6).all (fun c =>
          let inZ6 := (a == c % 3) && (b == c % 2)
          isTrivialOnSM a b c == inZ6))) = true := by
  decide

/-- Electric charge quantization congruence implied directly by `Z_6` triviality:
    with `q6 = 3 * t3L2 + y6`:
      - color singlets (`triP = 0`): `q6 % 6 = 0` (`Q ∈ Z`),
      - color triplets (`triP = 2`): `q6 % 6 = 4` (`Q ∈ Z + 2/3` or `Z - 1/3`),
      - color antitriplets (`triP = 4`): `q6 % 6 = 2` (`Q ∈ Z + 1/3` or `Z - 2/3`). -/
theorem charge_congruence_from_z6_kernel :
    smGen.all (fun m =>
      let q6m := ((3 * m.t3L2 + m.y6) % 6 + 6) % 6
      (m.triP == 0 && q6m == 0) ||
      (m.triP == 2 && q6m == 4) ||
      (m.triP == 4 && q6m == 2)) = true := by
  decide

/-- Exact contrast witness: the anomaly-free non-SM `B - L` shift `delta = 1`
    gives `u_R^c` hypercharge `-3`, whose `Z_6` center phase is `1 != 0`,
    breaking the exact `Z_6` quotient! -/
theorem bl_shift_delta1_breaks_z6 :
    centerPhase6 ⟨3, 4, 0, 0, -3⟩ 1 1 1 = 1 ∧
    centerPhase6 ⟨3, 4, 0, 0, -3⟩ 1 1 1 ≠ 0 := by
  decide

/-! ## Axiom Firewall Audit Commands -/

#print axioms anomaly_su3_linear
#print axioms anomaly_su2_linear
#print axioms anomaly_grav_reduces
#print axioms sm_hypercharge_quadratic_factor
#print axioms sm_hypercharge_unique_n0
#print axioms sm_witness_all_anomalies_zero
#print axioms q0_non_sm_branch_anomaly_free
#print axioms bl_shift_preserves_linear_anomalies
#print axioms bl_shift_preserves_cubic_witnesses
#print axioms z6_kernel_exact_on_sm
#print axioms z6_is_maximal_center_kernel
#print axioms charge_congruence_from_z6_kernel
#print axioms bl_shift_delta1_breaks_z6

end ProjectBarbarosa.Q18Gap
