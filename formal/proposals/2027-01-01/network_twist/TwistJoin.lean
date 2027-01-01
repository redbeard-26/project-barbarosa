import NetworkTwist
import LinkObject
import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Matrix.Notation

/-! Proposal, 2026-12-31. Outside the canonical model.
Joins the two definitions of twist: what is left after a loop of links (`LinkObject`) and the
difference between two orders of internal dimensions (`NetworkTwist`). -/

noncomputable section

open Matrix

namespace TwistJoin

/-- Order twist in any ring. -/
def tw {R : Type*} [Ring R] (X Y : R) : R := X * Y - Y * X

theorem tw_eq_twist {n : Type*} [Fintype n] [DecidableEq n] (X Y : Matrix n n ℂ) :
    tw X Y = NetworkTwist.twist X Y := rfl

/-- What is left after the loop V⁻¹, U⁻¹, V, U differs from "nothing" by exactly the order twist,
carried back to the start. -/
theorem loop_sub_one {R : Type*} [Ring R] (U V U' V' : R) (hU : U * U' = 1) (hV : V * V' = 1) :
    U * V * U' * V' - 1 = tw U V * (U' * V') := by
  have h : V * U * (U' * V') = 1 := by
    rw [mul_assoc, ← mul_assoc U, hU, one_mul, hV]
  rw [tw, sub_mul, h, mul_assoc (U * V)]

/-- A loop leaves nothing over exactly when the order twist is zero. -/
theorem loop_trivial_iff {R : Type*} [Ring R] (U V U' V' : R) (hU : U * U' = 1) (hV : V * V' = 1)
    (hU' : U' * U = 1) (hV' : V' * V = 1) :
    U * V * U' * V' = 1 ↔ tw U V = 0 := by
  rw [← sub_eq_zero, loop_sub_one U V U' V' hU hV]
  constructor
  · intro h
    have : tw U V * (U' * V') * (V * U) = 0 := by rw [h, zero_mul]
    rwa [mul_assoc, show U' * V' * (V * U) = 1 by
      rw [mul_assoc, ← mul_assoc V', hV', one_mul, hU'], mul_one] at this
  · intro h; rw [h, zero_mul]

/-- For links that preserve length, both definitions have the same squared size. -/
theorem same_squared_size {n : Type*} [Fintype n] [DecidableEq n] (U V : Matrix n n ℂ)
    (hU : U * Uᴴ = 1) (hV : V * Vᴴ = 1) :
    trace ((U * V * Uᴴ * Vᴴ - 1)ᴴ * (U * V * Uᴴ * Vᴴ - 1)) = trace ((tw U V)ᴴ * tw U V) := by
  rw [loop_sub_one U V Uᴴ Vᴴ hU hV]
  have h : (Uᴴ * Vᴴ) * (Uᴴ * Vᴴ)ᴴ = 1 := by
    have hU2 : Uᴴ * U = 1 := mul_eq_one_comm.1 hU
    have hV2 : Vᴴ * V = 1 := mul_eq_one_comm.1 hV
    simp only [conjTranspose_mul, conjTranspose_conjTranspose]
    rw [Matrix.mul_assoc, ← Matrix.mul_assoc Vᴴ, hV2, Matrix.one_mul, hU2]
  rw [conjTranspose_mul (tw U V), Matrix.mul_assoc, trace_mul_comm, Matrix.mul_assoc,
    Matrix.mul_assoc, h, Matrix.mul_one]

/-- Links close to trivial, `1 + ε A` and `1 + ε B`: their order twist is exactly `ε²` times the
order twist of the arrays `A` and `B`. -/
theorem small_link_twist {R : Type*} [Ring R] [Algebra ℂ R] (ε : ℂ) (A B : R) :
    tw (1 + ε • A) (1 + ε • B) = ε ^ 2 • tw A B := by
  simp only [tw, mul_add, add_mul, one_mul, mul_one, smul_mul_assoc, mul_smul_comm, smul_sub, smul_add,
    smul_smul, pow_two]
  abel

section Network

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The array of one internal dimension: from each node `i`, a step to `s i` along a link with
frame change `u i`. -/
def array (s : V → V) (u : V → M2) : Matrix V V M2 := fun j i => if j = s i then u i else 0

theorem array_mul (s t : V → V) (u v : V → M2) :
    array t v * array s u = array (t ∘ s) (fun i => v (s i) * u i) := by
  refine Matrix.ext fun j i => ?_
  simp only [mul_apply, array, Function.comp]
  rw [Finset.sum_eq_single (s i)]
  · by_cases h : j = t (s i) <;> simp [h]
  · intro k _ hk; simp [hk]
  · simp

/-- If the two steps lead to the same node in either order, the arrays' order twist at that node is
the difference between the two routes around the square. -/
theorem array_twist (s t : V → V) (hst : ∀ i, s (t i) = t (s i)) (u v : V → M2) (i : V) :
    tw (array t v) (array s u) (t (s i)) i = v (s i) * u i - u (t i) * v i := by
  rw [tw, array_mul, array_mul, sub_apply]
  simp [array, Function.comp, hst]

/-- The network has no order twist exactly when both routes around every square agree. -/
theorem array_twist_zero_iff (s t : V → V) (hst : ∀ i, s (t i) = t (s i)) (u v : V → M2) :
    tw (array t v) (array s u) = 0 ↔ ∀ i, v (s i) * u i = u (t i) * v i := by
  constructor
  · intro h i
    have := congrFun (congrFun h (t (s i))) i
    rw [array_twist s t hst] at this
    exact sub_eq_zero.1 this
  · intro h
    refine Matrix.ext fun j i => ?_
    rw [tw, array_mul, array_mul, sub_apply]
    simp [array, Function.comp, hst, h i]

/-- The same statement for link objects: no order twist exactly when the two composed links around
every square have the same frame. -/
theorem array_twist_zero_iff_links (s t : V → V) (hst : ∀ i, s (t i) = t (s i)) (K L : V → Link) :
    tw (array t fun i => (L i).frame) (array s fun i => (K i).frame) = 0 ↔
      ∀ i, (Link.comp (L (s i)) (K i)).frame = (Link.comp (K (t i)) (L i)).frame :=
  array_twist_zero_iff s t hst _ _

/-- Canonical links (differences of node states) give a network with no order twist. -/
theorem canonical_no_twist (s t : V → V) (hst : ∀ i, s (t i) = t (s i)) (X : V → Herm2) :
    tw (array t fun i => (Link.ofStates (X i) (X (t i))).frame)
       (array s fun i => (Link.ofStates (X i) (X (s i))).frame) = 0 := by
  rw [array_twist_zero_iff s t hst]; intro i; rfl

end Network

/-! ### Resting twist -/

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- The pull on `U` of the least-squared-twist rule when links are length-preserving. -/
def loopPull (U V : Matrix n n ℂ) : Matrix n n ℂ :=
  let D := U * V * Uᴴ * Vᴴ - Vᴴ * U * V * Uᴴ
  D - Dᴴ

/-- A uniform twist (`U V = ω V U`) feels no pull. -/
theorem uniform_twist_rests (U V : Matrix n n ℂ) (ω : ℂ) (hU : U * Uᴴ = 1) (hV : V * Vᴴ = 1)
    (h : U * V = ω • (V * U)) : loopPull U V = 0 := by
  have hV2 : Vᴴ * V = 1 := mul_eq_one_comm.1 hV
  have a : U * V * Uᴴ * Vᴴ = ω • (1 : Matrix n n ℂ) := by
    rw [h, smul_mul_assoc, smul_mul_assoc, Matrix.mul_assoc V, hU, Matrix.mul_one, hV]
  have b : Vᴴ * U * V * Uᴴ = ω • (1 : Matrix n n ℂ) := by
    rw [Matrix.mul_assoc Vᴴ, h, mul_smul_comm, smul_mul_assoc, ← Matrix.mul_assoc Vᴴ, hV2,
      Matrix.one_mul, hU]
  simp [loopPull, a, b]

/-- In a finite network only certain uniform twists are possible: `ω` to the power of the network's
size must be one. -/
theorem uniform_twist_quantized (U V U' V' : Matrix n n ℂ) (ω : ℂ) (hU : U * U' = 1)
    (hV : V * V' = 1) (h : U * V = ω • (V * U)) : ω ^ Fintype.card n = 1 := by
  have d := congrArg det h
  rw [det_smul, det_mul, det_mul, mul_comm V.det] at d
  have u : U.det ≠ 0 := fun z => by simpa [z] using congrArg det hU
  have v : V.det ≠ 0 := fun z => by simpa [z] using congrArg det hV
  exact mul_right_cancel₀ (mul_ne_zero u v) (by rw [one_mul]; exact d.symm)

/-- `no_resting_twist` does not carry over to length-preserving links: here is a twisted pair with no
pull on either member. -/
theorem resting_twist_exists : ∃ U V : Matrix (Fin 2) (Fin 2) ℂ,
    U * Uᴴ = 1 ∧ V * Vᴴ = 1 ∧ tw U V ≠ 0 ∧ loopPull U V = 0 ∧ loopPull V U = 0 := by
  have a : (!![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℂ) * (!![0, 1; 1, 0])ᴴ = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [mul_apply, Fin.sum_univ_two]
  have b : (!![1, 0; 0, -1] : Matrix (Fin 2) (Fin 2) ℂ) * (!![1, 0; 0, -1])ᴴ = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [mul_apply, Fin.sum_univ_two]
  refine ⟨_, _, a, b, ?_, uniform_twist_rests _ _ (-1) a b ?_, uniform_twist_rests _ _ (-1) b a ?_⟩
  · intro h
    have := congrFun (congrFun h 0) 1
    simp [tw, mul_apply, Fin.sum_univ_two] at this
    norm_num at this
  · ext i j; fin_cases i <;> fin_cases j <;> simp [mul_apply, Fin.sum_univ_two]
  · ext i j; fin_cases i <;> fin_cases j <;> simp [mul_apply, Fin.sum_univ_two]

end TwistJoin

#print axioms TwistJoin.loop_sub_one
#print axioms TwistJoin.loop_trivial_iff
#print axioms TwistJoin.same_squared_size
#print axioms TwistJoin.small_link_twist
#print axioms TwistJoin.array_mul
#print axioms TwistJoin.array_twist
#print axioms TwistJoin.array_twist_zero_iff
#print axioms TwistJoin.array_twist_zero_iff_links
#print axioms TwistJoin.canonical_no_twist
#print axioms TwistJoin.uniform_twist_rests
#print axioms TwistJoin.uniform_twist_quantized
#print axioms TwistJoin.resting_twist_exists
