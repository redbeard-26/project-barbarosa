import EmergentSpacetime
import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Matrix.Notation

/-! Proposal, 2026-12-31. Outside the canonical model. A link is its own object:
a frame change plus a shift. The canonical link (a difference of node states) is the case
with trivial frame change. -/

noncomputable section

open Matrix

abbrev M2 := Matrix (Fin 2) (Fin 2) ℂ

namespace Herm2

/-- The canonical block written as a matrix. -/
def toMat (X : Herm2) : M2 := !![(X.d00 : ℂ), X.d01; star X.d01, (X.d11 : ℂ)]

theorem toMat_sub (Y X : Herm2) : toMat (sub Y X) = toMat Y - toMat X := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [toMat, sub]

theorem det_toMat (X : Herm2) : (toMat X).det = (det X : ℂ) := by
  simp [toMat, Matrix.det_fin_two, det, Complex.mul_conj]

end Herm2

/-- A link carries a frame change and a shift between two nodes. -/
@[ext]
structure Link where
  frame : M2
  shift : M2

namespace Link

/-- What a link does to a block carried along it. -/
def carry (L : Link) (X : M2) : M2 := L.frame * X * L.frameᴴ + L.shift

/-- Follow `L`, then `K`. -/
def comp (K L : Link) : Link := ⟨K.frame * L.frame, K.frame * L.shift * K.frameᴴ + K.shift⟩

/-- The trivial link. -/
def triv : Link := ⟨1, 0⟩

theorem carry_comp (K L : Link) (X : M2) : carry (comp K L) X = carry K (carry L X) := by
  simp only [carry, comp, conjTranspose_mul, Matrix.mul_add, Matrix.add_mul, Matrix.mul_assoc,
    add_assoc]

theorem comp_assoc (J K L : Link) : comp (comp J K) L = comp J (comp K L) := by
  ext1
  · simp only [comp, Matrix.mul_assoc]
  · simp only [comp, conjTranspose_mul, Matrix.mul_add, Matrix.add_mul, Matrix.mul_assoc, add_assoc]

/-- The canonical link from state `X` to state `Y`. -/
def ofStates (X Y : Herm2) : Link := ⟨1, (Herm2.sub Y X).toMat⟩

theorem ofStates_carry (X Y : Herm2) : carry (ofStates X Y) X.toMat = Y.toMat := by
  simp [carry, ofStates, Herm2.toMat_sub]

/-- Canonical links leave nothing over around a triangle. -/
theorem canonical_loop_closes (X Y Z : Herm2) :
    comp (ofStates Z X) (comp (ofStates Y Z) (ofStates X Y)) = triv := by
  ext1
  · simp [comp, ofStates, triv]
  · simp [comp, ofStates, triv, Herm2.toMat_sub]

/-- A frame change of determinant one keeps the determinant of any carried block:
mass is unchanged and light stays light. -/
theorem frame_keeps_det (U X : M2) (hU : U.det = 1) : (U * X * Uᴴ).det = X.det := by
  rw [det_mul, det_mul, det_conjTranspose, hU]; simp

/-- Changing the private frame at each node (`g`, with inverse `g'`) only conjugates the leftover
frame of a triangle, so its trace does not depend on private frames. -/
theorem loop_trace_frame_free (U V W g0 g1 g2 h0 h1 h2 : M2)
    (e0 : h0 * g0 = 1) (e1 : h1 * g1 = 1) (e2 : h2 * g2 = 1) :
    trace ((g0 * W * h2) * (g2 * V * h1) * (g1 * U * h0)) = trace (W * V * U) := by
  have : (g0 * W * h2) * (g2 * V * h1) * (g1 * U * h0) = g0 * (W * V * U) * h0 := by
    calc _ = g0 * W * (h2 * g2) * V * (h1 * g1) * U * h0 := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [e1, e2]; simp only [Matrix.mul_one, Matrix.mul_assoc]
  rw [this, trace_mul_comm, ← Matrix.mul_assoc, e0, Matrix.one_mul]

/-- Leftover twist is possible once links are objects: a triangle of determinant-one links
whose leftover frame is not trivial. -/
theorem twisted_triangle_exists :
    ∃ A B C : Link, A.frame.det = 1 ∧ B.frame.det = 1 ∧ C.frame.det = 1 ∧
      (comp C (comp B A)).frame ≠ 1 := by
  refine ⟨⟨!![Complex.I, 0; 0, -Complex.I], 0⟩, triv, triv, ?_, ?_, ?_, ?_⟩
  · simp [Matrix.det_fin_two]
  · simp [triv]
  · simp [triv]
  · intro h
    have := congrFun (congrFun h 0) 0
    simp [comp, triv] at this
    have := congrArg Complex.re this
    simp at this

/-- No assignment of node states reproduces a triangle with leftover frame. -/
theorem twisted_not_canonical (A B C : Link) (h : (comp C (comp B A)).frame ≠ 1) :
    ¬ ∃ X Y Z : Herm2, A = ofStates X Y ∧ B = ofStates Y Z ∧ C = ofStates Z X := by
  rintro ⟨X, Y, Z, rfl, rfl, rfl⟩
  exact h (by rw [canonical_loop_closes]; rfl)

end Link

#print axioms Herm2.toMat_sub
#print axioms Herm2.det_toMat
#print axioms Link.carry_comp
#print axioms Link.comp_assoc
#print axioms Link.ofStates_carry
#print axioms Link.canonical_loop_closes
#print axioms Link.frame_keeps_det
#print axioms Link.loop_trace_frame_free
#print axioms Link.twisted_triangle_exists
#print axioms Link.twisted_not_canonical
