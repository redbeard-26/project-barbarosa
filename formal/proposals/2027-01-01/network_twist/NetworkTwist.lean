import EmergentSpacetime
import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Matrix.Notation

/-! Proposed extension, 2026-12-31. Outside the canonical model until reviewed.
`Herm2`, `Quat`, `Oct` are the declarations of `EmergentSpacetime.lean` (repaired revision). -/

noncomputable section

namespace Herm2

/-- Combining two blocks into one group. -/
def add (X Y : Herm2) : Herm2 := ⟨X.d00 + Y.d00, X.d11 + Y.d11, X.d01 + Y.d01⟩

/-- Half the trace: the rate at which the block advances on the shared clock. -/
def halfTrace (X : Herm2) : ℝ := (X.d00 + X.d11) / 2

/-- Grouping does not matter: parts may be combined in any order. -/
theorem add_assoc' (X Y Z : Herm2) : add (add X Y) Z = add X (add Y Z) := by
  simp only [add, _root_.add_assoc]

/-- Two pure links make a block whose determinant is the squared mismatch of their halves. -/
theorem det_add_pureLink (ψ0 ψ1 φ0 φ1 : ℂ) :
    det (add (pureLink ψ0 ψ1) (pureLink φ0 φ1)) = Complex.normSq (ψ0 * φ1 - ψ1 * φ0) := by
  simp [det, add, pureLink, Complex.normSq_apply]
  ring

/-- The pair is null exactly when the two halves are proportional. -/
theorem pair_null_iff (ψ0 ψ1 φ0 φ1 : ℂ) :
    det (add (pureLink ψ0 ψ1) (pureLink φ0 φ1)) = 0 ↔ ψ0 * φ1 = ψ1 * φ0 := by
  rw [det_add_pureLink, Complex.normSq_eq_zero, sub_eq_zero]

/-- Clock part squared plus the three clock-free parts squared equals the half trace squared. -/
theorem clock_budget (X : Herm2) :
    det X + (c1 X ^ 2 + c2 X ^ 2 + c3 X ^ 2) = halfTrace X ^ 2 := by
  simp only [det, c1, c2, c3, halfTrace, Complex.normSq_apply]
  ring

/-- When links are differences of node states, every triangle of links closes.
The canonical kinematics therefore has no leftover twist around a loop. -/
theorem sub_loop_closes (X Y Z : Herm2) :
    add (add (sub Y X) (sub Z Y)) (sub X Z) = ⟨0, 0, 0⟩ := by
  ext <;> simp [add, sub]

end Herm2

/-- A two-channel block whose coherence is a full octonion. -/
structure OctHerm2 where
  d00 : ℝ
  d11 : ℝ
  d01 : Oct

namespace OctHerm2

def det (X : OctHerm2) : ℝ := X.d00 * X.d11 - X.d01.normSq

/-- The block that survives clock-origin averaging (`Oct.projCJ`). -/
def visible (X : OctHerm2) : OctHerm2 := ⟨X.d00, X.d11, X.d01.projCJ⟩

/-- Averaging raises the determinant by the squared length of the part it removes. -/
theorem det_visible (X : OctHerm2) :
    det (visible X) = det X + X.d01.perpCJ.normSq := by
  simp only [det, visible, Oct.projCJ, Oct.perpCJ, Oct.normSq, Quat.normSq]
  ring

/-- A null octonionic block looks non-null after averaging unless it has no removed part. -/
theorem null_visible_eq_perp (X : OctHerm2) (h : det X = 0) :
    det (visible X) = X.d01.perpCJ.normSq := by
  rw [det_visible, h, zero_add]

end OctHerm2

namespace NetworkTwist

open Matrix

variable {n ι : Type*} [Fintype n] [DecidableEq n] [Fintype ι]

/-- Twist between two internal dimensions of the network arrays. -/
def twist (X Y : Matrix n n ℂ) : Matrix n n ℂ := X * Y - Y * X

/-- The pull of the least-squared-twist rule on array `a` (up to sign and scale). -/
def pull (A : ι → Matrix n n ℂ) (a : ι) : Matrix n n ℂ :=
  ∑ b, twist (A b) (twist (A b) (A a))

omit [DecidableEq n] in
theorem trace_mul_double_twist (X Y : Matrix n n ℂ) (hX : Xᴴ = X) (hY : Yᴴ = Y) :
    trace (Y * twist X (twist X Y)) = trace ((twist X Y)ᴴ * twist X Y) := by
  have h : (twist X Y)ᴴ = Y * X - X * Y := by
    simp [twist, conjTranspose_sub, conjTranspose_mul, hX, hY]
  rw [h]
  simp only [twist, mul_sub, sub_mul, trace_sub]
  have e1 : trace (Y * (X * Y * X)) = trace (Y * X * (Y * X)) := by simp only [Matrix.mul_assoc]
  have e2 : trace (Y * (Y * X * X)) = trace (X * Y * (Y * X)) := by
    rw [show Y * (Y * X * X) = (Y * (Y * X)) * X by simp only [Matrix.mul_assoc],
      trace_mul_comm]
    simp only [Matrix.mul_assoc]
  have e3 : trace (Y * (X * (X * Y))) = trace (Y * X * (X * Y)) := by simp only [Matrix.mul_assoc]
  have e4 : trace (Y * (X * (Y * X))) = trace (X * Y * (X * Y)) := by
    rw [show Y * (X * (Y * X)) = Y * (X * Y * X) by simp only [Matrix.mul_assoc], trace_mul_comm]
    simp only [Matrix.mul_assoc]
  rw [e1, e2, e3, e4]

omit [DecidableEq n] in
/-- No resting twist: in a finite network, if the rule pulls on nothing, every twist is zero. -/
theorem no_resting_twist (A : ι → Matrix n n ℂ) (hA : ∀ a, (A a)ᴴ = A a)
    (h : ∀ a, pull A a = 0) (a b : ι) : A a * A b = A b * A a := by
  have hs : ∑ a, ∑ b, (trace ((twist (A b) (A a))ᴴ * twist (A b) (A a))).re = 0 := by
    have : ∀ a, ∑ b, trace ((twist (A b) (A a))ᴴ * twist (A b) (A a)) = 0 := by
      intro a
      have := congrArg (fun M => trace (A a * M)) (h a)
      simp only [pull, Finset.mul_sum, trace_sum, Matrix.mul_zero, trace_zero] at this
      rw [← this]
      exact Finset.sum_congr rfl fun b _ => (trace_mul_double_twist _ _ (hA b) (hA a)).symm
    refine Finset.sum_eq_zero fun a _ => ?_
    rw [← Complex.re_sum, this a, Complex.zero_re]
  have hn : ∀ M : Matrix n n ℂ, 0 ≤ (trace (Mᴴ * M)).re := by
    intro M
    simp only [trace, diag, mul_apply, conjTranspose_apply, Complex.re_sum]
    refine Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_
    simp [Complex.mul_re]
    nlinarith [mul_self_nonneg (M j i).re, mul_self_nonneg (M j i).im]
  have h1 := (Finset.sum_eq_zero_iff_of_nonneg
    (fun a _ => Finset.sum_nonneg fun b _ => hn _)).1 hs b (Finset.mem_univ _)
  have h2 := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => hn _)).1 h1 a (Finset.mem_univ _)
  have h3 : twist (A a) (A b) = 0 := by
    ext i j
    simp only [trace, diag, mul_apply, conjTranspose_apply, Complex.re_sum] at h2
    have hp : ∀ i j, 0 ≤ (star (twist (A a) (A b) j i) * twist (A a) (A b) j i).re := by
      intro i j
      simp [Complex.mul_re]
      nlinarith [mul_self_nonneg (twist (A a) (A b) j i).re,
        mul_self_nonneg (twist (A a) (A b) j i).im]
    have k1 := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => Finset.sum_nonneg fun j _ => hp i j)).1 h2 j (Finset.mem_univ _)
    have k2 := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ => hp j k)).1 k1 i (Finset.mem_univ _)
    simp [Complex.mul_re] at k2
    have r : (twist (A a) (A b) i j).re = 0 := by nlinarith [mul_self_nonneg (twist (A a) (A b) i j).re, mul_self_nonneg (twist (A a) (A b) i j).im]
    have m : (twist (A a) (A b) i j).im = 0 := by nlinarith [mul_self_nonneg (twist (A a) (A b) i j).re, mul_self_nonneg (twist (A a) (A b) i j).im]
    exact Complex.ext r m
  exact sub_eq_zero.1 h3

/-- A twisted two-node pair for which the pull is a positive multiple of the arrays themselves.
Such a pair can be held by steady circulation at squared rate 4. -/
theorem circulating_pair_balance :
    let X : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 1, 0]
    let Z : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, -1]
    twist X Z ≠ 0 ∧ twist Z (twist Z X) = (4 : ℂ) • X ∧ twist X (twist X Z) = (4 : ℂ) • Z := by
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have := congrFun (congrFun h 0) 1
    simp [twist, Matrix.mul_apply, Fin.sum_univ_two] at this
    norm_num at this
  · ext i j; fin_cases i <;> fin_cases j <;> simp [twist, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num
  · ext i j; fin_cases i <;> fin_cases j <;> simp [twist, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

end NetworkTwist

#print axioms Herm2.add_assoc'
#print axioms Herm2.det_add_pureLink
#print axioms Herm2.pair_null_iff
#print axioms Herm2.clock_budget
#print axioms Herm2.sub_loop_closes
#print axioms OctHerm2.det_visible
#print axioms OctHerm2.null_visible_eq_perp
#print axioms NetworkTwist.no_resting_twist
#print axioms NetworkTwist.circulating_pair_balance
