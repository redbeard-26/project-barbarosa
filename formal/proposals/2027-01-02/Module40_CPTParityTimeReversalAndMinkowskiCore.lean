/-
  Project Barbarosa — Module 40 (Pure Lean 4 Core, Zero Mathlib)
  Title: Discrete Spacetime Symmetries (P, T, PT, C, CPT),
         Klein Four-Group Structure, 4D Minkowski Interval Invariance &
         O(1,3) Four-Component Orientation Classification
  Questions: Q03 (Minkowski Signature & Lorentz Group Components),
             Q12/Q18 (Discrete Orientation & Symmetry),
             Q21 (Discrete CPT Structure)

  Zero overlap with canonical Lean definitions, upstream verified checks/repairs,
  or Modules 1–39. Draft PR #58 (Drive emergent_metric_bathtub_v2.py) remains
  separately held unmerged for user review.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module40

/-- Charged spacetime event (t, x, y, z, q). -/
structure EventQ where
  t : Int
  x : Int
  y : Int
  z : Int
  q : Int
  deriving DecidableEq, Repr

/-- 1+3D Minkowski quadratic interval s^2 = t^2 - x^2 - y^2 - z^2. -/
def minkowskiSq (e : EventQ) : Int :=
  e.t * e.t - e.x * e.x - e.y * e.y - e.z * e.z

/-- Discrete symmetries acting on EventQ. -/
def opId (e : EventQ) : EventQ := e
def opP  (e : EventQ) : EventQ := ⟨e.t, -e.x, -e.y, -e.z, e.q⟩
def opT  (e : EventQ) : EventQ := ⟨-e.t, e.x, e.y, e.z, e.q⟩
def opPT (e : EventQ) : EventQ := ⟨-e.t, -e.x, -e.y, -e.z, e.q⟩
def opC  (e : EventQ) : EventQ := ⟨e.t, e.x, e.y, e.z, -e.q⟩
def opCPT (e : EventQ) : EventQ := opC (opP (opT e))

/-!
  Part 40A — Klein Four-Group Z_2 x Z_2 & CPT Involution
-/

theorem parity_invol (e : EventQ) : opP (opP e) = e := by
  cases e; simp [opP]

theorem timeRev_invol (e : EventQ) : opT (opT e) = e := by
  cases e; simp [opT]

theorem pt_invol (e : EventQ) : opPT (opPT e) = e := by
  cases e; simp [opPT]

theorem charge_conj_invol (e : EventQ) : opC (opC e) = e := by
  cases e; simp [opC]

theorem parity_timeRev_comm (e : EventQ) : opP (opT e) = opT (opP e) := by
  cases e; simp [opP, opT]

theorem pt_eq_comp (e : EventQ) : opPT e = opP (opT e) := by
  cases e; simp [opPT, opP, opT]

theorem cpt_invol (e : EventQ) : opCPT (opCPT e) = e := by
  cases e; simp [opCPT, opC, opP, opT]

/-!
  Part 40B — Exact Minkowski Interval Invariance Under P, T, PT, C, CPT
-/

theorem minkowski_inv_P (e : EventQ) : minkowskiSq (opP e) = minkowskiSq e := by
  simp only [minkowskiSq, opP, Int.neg_mul_neg]

theorem minkowski_inv_T (e : EventQ) : minkowskiSq (opT e) = minkowskiSq e := by
  simp only [minkowskiSq, opT, Int.neg_mul_neg]

theorem minkowski_inv_PT (e : EventQ) : minkowskiSq (opPT e) = minkowskiSq e := by
  simp only [minkowskiSq, opPT, Int.neg_mul_neg]

theorem minkowski_inv_C (e : EventQ) : minkowskiSq (opC e) = minkowskiSq e := by
  simp only [minkowskiSq, opC]

theorem minkowski_inv_CPT (e : EventQ) : minkowskiSq (opCPT e) = minkowskiSq e := by
  simp only [minkowskiSq, opCPT, opC, opP, opT, Int.neg_mul_neg]

/-!
  Part 40C — Four Connected Components of O(1,3): (det, Λ_00) Signature
-/

structure Diag4 where
  d0 : Int
  d1 : Int
  d2 : Int
  d3 : Int
  deriving DecidableEq, Repr

def det4 (M : Diag4) : Int := M.d0 * M.d1 * M.d2 * M.d3

def matId : Diag4 := ⟨1, 1, 1, 1⟩
def matP  : Diag4 := ⟨1, -1, -1, -1⟩
def matT  : Diag4 := ⟨-1, 1, 1, 1⟩
def matPT : Diag4 := ⟨-1, -1, -1, -1⟩

/-- The four discrete representatives partition O(1,3) into all four
    distinct (det, sign(Λ_00)) pairs: (+1,+1), (-1,+1), (-1,-1), (+1,-1). -/
theorem o13_four_components_distinct :
    (det4 matId = 1  ∧ matId.d0 = 1)  ∧
    (det4 matP  = -1 ∧ matP.d0  = 1)  ∧
    (det4 matT  = -1 ∧ matT.d0  = -1) ∧
    (det4 matPT = 1  ∧ matPT.d0 = -1) := by
  decide

/-!
  Axiom Firewall Audit Commands
-/
#print axioms parity_invol
#print axioms timeRev_invol
#print axioms pt_invol
#print axioms charge_conj_invol
#print axioms parity_timeRev_comm
#print axioms pt_eq_comp
#print axioms cpt_invol
#print axioms minkowski_inv_P
#print axioms minkowski_inv_T
#print axioms minkowski_inv_PT
#print axioms minkowski_inv_C
#print axioms minkowski_inv_CPT
#print axioms o13_four_components_distinct

end ProjectBarbarosa.Module40
