import EmergentSpacetime
import Mathlib.LinearAlgebra.Dual
import Mathlib.LinearAlgebra.Matrix.DotProduct
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.Fin.VecNotation

/-! Proposal, 2027-01-01. Outside the canonical model. Q01, Q03, Q04.
One metric per region, defined from many echoes that need not agree.

Each flash between two events of the region says "the squared interval is 0". Each tick of one clock
says "the squared interval is the elapsed reading squared". The metric of the region is the
quadratic form that fits all of these statements best. -/

noncomputable section

open Finset Matrix

namespace EchoMetric

/-! ## 1. Best fit to many statements -/

section Fit

variable {ι E : Type*} [Fintype ι] [AddCommGroup E] [Module ℝ E]

/-- Total weighted squared disagreement between a candidate `g` and the data. `ev a g` is the
squared interval `g` predicts for statement `a`, and `s a` is the reported one. -/
def misfit (ev : ι → E →ₗ[ℝ] ℝ) (w s : ι → ℝ) (g : E) : ℝ := ∑ a, w a * (s a - ev a g) ^ 2

/-- `g` disagrees with the data no more than any other candidate does. -/
def IsMetric (ev : ι → E →ₗ[ℝ] ℝ) (w s : ι → ℝ) (g : E) : Prop :=
  ∀ h, misfit ev w s g ≤ misfit ev w s h

/-- The statements are varied enough to pin down a candidate. -/
def Rich (ev : ι → E →ₗ[ℝ] ℝ) : Prop := ∀ h, (∀ a, ev a h = 0) → h = 0

def Balanced (ev : ι → E →ₗ[ℝ] ℝ) (w s : ι → ℝ) (g : E) : Prop :=
  ∀ h, ∑ a, w a * (s a - ev a g) * ev a h = 0

/-- Disagreement splits exactly into the part no metric can remove and the distance from the
best fit. -/
theorem misfit_split {ev : ι → E →ₗ[ℝ] ℝ} {w s : ι → ℝ} {g : E} (hg : Balanced ev w s g) (h : E) :
    misfit ev w s h = misfit ev w s g + ∑ a, w a * (ev a g - ev a h) ^ 2 := by
  have := hg (g - h)
  simp only [map_sub] at this
  have e : misfit ev w s h = misfit ev w s g + ∑ a, w a * (ev a g - ev a h) ^ 2 +
      2 * ∑ a, w a * (s a - ev a g) * (ev a g - ev a h) := by
    simp only [misfit]
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ => by ring
  rw [e, this]; ring

/-- If the statements are varied enough, there is exactly one best-fit metric, however much they
disagree with each other. -/
theorem exists_unique_metric [FiniteDimensional ℝ E] (ev : ι → E →ₗ[ℝ] ℝ) (w s : ι → ℝ)
    (hw : ∀ a, 0 < w a) (hr : Rich ev) :
    ∃ g, Balanced ev w s g ∧ IsMetric ev w s g ∧ ∀ g', IsMetric ev w s g' → g' = g := by
  let B : E →ₗ[ℝ] Module.Dual ℝ E := ∑ a, w a • (ev a).smulRight (ev a)
  have hB : ∀ g h, B g h = ∑ a, w a * (ev a g * ev a h) := by
    intro g h
    simp [B, LinearMap.sum_apply]
  have inj : Function.Injective B := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro g hg
    refine hr g fun a => ?_
    have h0 : ∑ a, w a * (ev a g * ev a g) = 0 := by rw [← hB, hg]; rfl
    have h1 := (sum_eq_zero_iff_of_nonneg fun a _ =>
      mul_nonneg (hw a).le (mul_self_nonneg _)).1 h0 a (mem_univ a)
    exact mul_self_eq_zero.1 ((mul_eq_zero.1 h1).resolve_left (hw a).ne')
  have sur : Function.Surjective B :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank Subspace.dual_finrank_eq.symm).1 inj
  obtain ⟨g, hg⟩ := sur (∑ a, (w a * s a) • ev a)
  have bal : Balanced ev w s g := by
    intro h
    have h1 := congrArg (fun L : Module.Dual ℝ E => L h) hg
    simp only [hB, LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul] at h1
    have : ∑ a, w a * (s a - ev a g) * ev a h =
        ∑ a, w a * s a * ev a h - ∑ a, w a * (ev a g * ev a h) := by
      rw [← sum_sub_distrib]; exact sum_congr rfl fun _ _ => by ring
    rw [this, h1, sub_self]
  have nn : ∀ h, 0 ≤ ∑ a, w a * (ev a g - ev a h) ^ 2 := fun h =>
    sum_nonneg fun a _ => mul_nonneg (hw a).le (sq_nonneg _)
  refine ⟨g, bal, fun h => by rw [misfit_split bal h]; linarith [nn h], fun g' hg' => ?_⟩
  have h1 := hg' g
  rw [misfit_split bal g'] at h1
  have h2 : ∑ a, w a * (ev a g - ev a g') ^ 2 = 0 := le_antisymm (by linarith) (nn g')
  have h3 : g - g' = 0 := hr _ fun a => by
    have := (sum_eq_zero_iff_of_nonneg fun a _ =>
      mul_nonneg (hw a).le (sq_nonneg _)).1 h2 a (mem_univ a)
    rw [map_sub]
    exact pow_eq_zero_iff two_ne_zero |>.1 ((mul_eq_zero.1 this).resolve_left (hw a).ne')
  exact (sub_eq_zero.1 h3).symm

/-- If every statement agrees with one metric `g₀`, the definition returns `g₀` with no misfit. -/
theorem exact_when_consistent [FiniteDimensional ℝ E] (ev : ι → E →ₗ[ℝ] ℝ) (w s : ι → ℝ)
    (hw : ∀ a, 0 < w a) (hr : Rich ev) (g₀ : E) (h : ∀ a, s a = ev a g₀) (g : E)
    (hg : IsMetric ev w s g) : g = g₀ ∧ misfit ev w s g = 0 := by
  have z : misfit ev w s g₀ = 0 := by simp [misfit, h]
  have m0 : IsMetric ev w s g₀ := fun h' => by
    rw [z]; exact sum_nonneg fun a _ => mul_nonneg (hw a).le (sq_nonneg _)
  obtain ⟨g₁, _, _, u⟩ := exists_unique_metric ev w s hw hr
  have : g = g₀ := (u g hg).trans (u g₀ m0).symm
  exact ⟨this, this ▸ z⟩

/-- If every statement agrees with `g₀` to within `ε`, then the leftover misfit and the error of
the best fit together are at most `ε²` per unit of weight. -/
theorem messy_bound {ev : ι → E →ₗ[ℝ] ℝ} {w s : ι → ℝ} (hw : ∀ a, 0 < w a) {g g₀ : E} {ε : ℝ}
    (hg : Balanced ev w s g) (h : ∀ a, |s a - ev a g₀| ≤ ε) :
    misfit ev w s g + ∑ a, w a * (ev a g - ev a g₀) ^ 2 ≤ (∑ a, w a) * ε ^ 2 := by
  rw [← misfit_split hg g₀, misfit, sum_mul]
  refine sum_le_sum fun a _ => mul_le_mul_of_nonneg_left ?_ (hw a).le
  rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) (h a) 2

/-- With fewer statements than the metric has independent numbers, they never pin it down. -/
theorem too_few [FiniteDimensional ℝ E] (ev : ι → E →ₗ[ℝ] ℝ)
    (h : Fintype.card ι < Module.finrank ℝ E) : ¬ Rich ev := by
  intro hr
  have inj : Function.Injective (LinearMap.pi ev) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    exact fun g hg => hr g fun a => congrFun hg a
  have := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_fintype_fun_eq_card] at this
  omega

end Fit

/-! ## 2. Quadratic forms on labels, and independence of the labels -/

/-- Candidate metrics on `k` labels: symmetric `k × k` arrays. -/
def Form (k : ℕ) : Submodule ℝ (Matrix (Fin k) (Fin k) ℝ) where
  carrier := {G | Gᵀ = G}
  add_mem' := fun {a b} ha hb => by
    simp only [Set.mem_setOf_eq] at *; rw [transpose_add, ha, hb]
  zero_mem' := by simp
  smul_mem' := fun c a ha => by simp only [Set.mem_setOf_eq] at *; rw [transpose_smul, ha]

/-- Squared interval that `G` gives to a separation `v`. -/
def interval {k : ℕ} (v : Fin k → ℝ) : Form k →ₗ[ℝ] ℝ where
  toFun G := v ⬝ᵥ (G.1 *ᵥ v)
  map_add' G H := by simp [add_mulVec]
  map_smul' c G := by simp [smul_mulVec_assoc]

/-- The same form written in new labels `v = A v'`. -/
def relabel {k : ℕ} (A : Matrix (Fin k) (Fin k) ℝ) (G : Form k) : Form k :=
  ⟨Aᵀ * G.1 * A, by
    have h : G.1ᵀ = G.1 := G.2
    show (Aᵀ * G.1 * A)ᵀ = _
    rw [transpose_mul, transpose_mul, transpose_transpose, h, Matrix.mul_assoc]⟩

theorem interval_relabel {k : ℕ} (A : Matrix (Fin k) (Fin k) ℝ) (G : Form k) (v : Fin k → ℝ) :
    interval v (relabel A G) = interval (A *ᵥ v) G := by
  show v ⬝ᵥ ((Aᵀ * G.1 * A) *ᵥ v) = (A *ᵥ v) ⬝ᵥ (G.1 *ᵥ (A *ᵥ v))
  rw [← mulVec_mulVec, ← mulVec_mulVec, dotProduct_mulVec, vecMul_transpose]

/-- The metric does not depend on the labels: relabelling the events by an invertible `A` changes
the best fit by the usual tensor rule and leaves the misfit alone. -/
theorem metric_relabel {k : ℕ} {ι : Type*} [Fintype ι] (v : ι → Fin k → ℝ) (w s : ι → ℝ)
    (A A' : Matrix (Fin k) (Fin k) ℝ) (hA : A' * A = 1) (G : Form k) :
    misfit (fun a => interval (v a)) w s (relabel A G) =
        misfit (fun a => interval (A *ᵥ v a)) w s G ∧
      (IsMetric (fun a => interval (A *ᵥ v a)) w s G ↔
        IsMetric (fun a => interval (v a)) w s (relabel A G)) := by
  have m : ∀ G : Form k, misfit (fun a => interval (v a)) w s (relabel A G) =
      misfit (fun a => interval (A *ᵥ v a)) w s G := fun G => by
    simp only [misfit, interval_relabel]
  have back : ∀ H : Form k, relabel A (relabel A' H) = H := fun H => by
    apply Subtype.ext
    show Aᵀ * (A'ᵀ * H.1 * A') * A = H.1
    calc _ = (A' * A)ᵀ * H.1 * (A' * A) := by rw [transpose_mul]; simp only [Matrix.mul_assoc]
      _ = H.1 := by rw [hA]; simp
  refine ⟨m G, fun h H => ?_, fun h H => ?_⟩
  · rw [m G, ← back H, m]; exact h _
  · rw [← m G, ← m H]; exact h _

/-! ## 3. Spacetime: flashes fix the metric up to scale, one clock fixes the scale -/

/-- The four labels of a canonical block: clock part first, then the three clock-free numbers. -/
def labels (X : Herm2) : Fin 4 → ℝ :=
  ![(X.d00 + X.d11) / 2, Herm2.c1 X, Herm2.c2 X, Herm2.c3 X]

/-- The canonical determinant as a form on the four labels. -/
def detForm : Form 4 := ⟨!![1, 0, 0, 0; 0, -1, 0, 0; 0, 0, -1, 0; 0, 0, 0, -1], by
  show _ᵀ = _; ext i j; fin_cases i <;> fin_cases j <;> rfl⟩

theorem interval_det (X : Herm2) : interval (labels X) detForm = Herm2.det X := by
  show labels X ⬝ᵥ (detForm.1 *ᵥ labels X) = _
  simp [labels, detForm, dotProduct, mulVec, Fin.sum_univ_four, Herm2.det, Herm2.c1, Herm2.c2,
    Herm2.c3, Complex.normSq_apply]
  ring

/-- Between events of canonical states, a pure flash reports 0 and a tick `τ` reports `τ²`. So both
kinds of statement agree exactly with the determinant form. -/
theorem canonical_statements (ψ0 ψ1 : ℂ) (τ : ℝ) :
    interval (labels (Herm2.pureLink ψ0 ψ1)) detForm = 0 ∧
      interval (labels (Herm2.clockShift τ ⟨0, 0, 0⟩)) detForm = τ ^ 2 := by
  rw [interval_det, interval_det, Herm2.det_pureLink]
  refine ⟨rfl, ?_⟩
  simp [Herm2.det, Herm2.clockShift]; ring

theorem interval_four (H : Form 4) (t x y z : ℝ) : interval ![t, x, y, z] H =
    H.1 0 0 * t ^ 2 + H.1 1 1 * x ^ 2 + H.1 2 2 * y ^ 2 + H.1 3 3 * z ^ 2 +
      2 * (H.1 0 1 * (t * x) + H.1 0 2 * (t * y) + H.1 0 3 * (t * z) +
        H.1 1 2 * (x * y) + H.1 1 3 * (x * z) + H.1 2 3 * (y * z)) := by
  have h : ∀ i j, H.1 i j = H.1 j i := fun i j => congrFun (congrFun H.2 j) i
  show ![t, x, y, z] ⬝ᵥ (H.1 *ᵥ ![t, x, y, z]) = _
  simp [dotProduct, mulVec, Fin.sum_univ_four]
  rw [h 1 0, h 2 0, h 3 0, h 2 1, h 3 1, h 3 2]; ring

/-- Nine flash directions, each null for the canonical determinant, and one clock tick. -/
def tenStatements : Fin 10 → Fin 4 → ℝ :=
  ![![1, 1, 0, 0], ![1, -1, 0, 0], ![1, 0, 1, 0], ![1, 0, -1, 0], ![1, 0, 0, 1], ![1, 0, 0, -1],
    ![5, 3, 4, 0], ![5, 3, 0, 4], ![5, 0, 3, 4], ![1, 0, 0, 0]]

theorem nine_are_flashes (a : Fin 10) (ha : a ≠ 9) : interval (tenStatements a) detForm = 0 := by
  fin_cases a <;> first | exact absurd rfl ha | (
    simp only [tenStatements]
    show interval ![_, _, _, _] detForm = 0
    rw [interval_four]; simp [detForm]; try norm_num)

/-- Nine flashes and one tick are enough to pin down a spacetime metric. -/
theorem ten_suffice : Rich (fun a => interval (tenStatements a)) := by
  intro H h
  have h0 := h 0; have h1 := h 1; have h2 := h 2; have h3 := h 3; have h4 := h 4
  have h5 := h 5; have h6 := h 6; have h7 := h 7; have h8 := h 8; have h9 := h 9
  change interval ![1, 1, 0, 0] H = 0 at h0
  change interval ![1, -1, 0, 0] H = 0 at h1
  change interval ![1, 0, 1, 0] H = 0 at h2
  change interval ![1, 0, -1, 0] H = 0 at h3
  change interval ![1, 0, 0, 1] H = 0 at h4
  change interval ![1, 0, 0, -1] H = 0 at h5
  change interval ![5, 3, 4, 0] H = 0 at h6
  change interval ![5, 3, 0, 4] H = 0 at h7
  change interval ![5, 0, 3, 4] H = 0 at h8
  change interval ![1, 0, 0, 0] H = 0 at h9
  rw [interval_four] at h0 h1 h2 h3 h4 h5 h6 h7 h8 h9
  have s : ∀ i j, H.1 i j = H.1 j i := fun i j => congrFun (congrFun H.2 j) i
  have a00 : H.1 0 0 = 0 := by linarith
  have a01 : H.1 0 1 = 0 := by linarith
  have a02 : H.1 0 2 = 0 := by linarith
  have a03 : H.1 0 3 = 0 := by linarith
  have a11 : H.1 1 1 = 0 := by linarith
  have a22 : H.1 2 2 = 0 := by linarith
  have a33 : H.1 3 3 = 0 := by linarith
  have a12 : H.1 1 2 = 0 := by linarith
  have a13 : H.1 1 3 = 0 := by linarith
  have a23 : H.1 2 3 = 0 := by linarith
  apply Subtype.ext
  ext i j
  fin_cases i <;> fin_cases j <;>
    first
    | assumption
    | (show H.1 _ _ = 0; rw [s]; assumption)

/-- If every flash in all directions reports 0, the form is the determinant form up to scale:
flashes alone cannot fix the scale, and nothing else is left free. -/
theorem flashes_fix_up_to_scale (H : Form 4)
    (h : ∀ v, interval v detForm = 0 → interval v H = 0) : H = (H.1 0 0) • detForm := by
  have key : H - (H.1 0 0) • detForm = 0 := by
    refine ten_suffice _ fun a => ?_
    rw [map_sub, LinearMap.map_smul]
    by_cases ha : a = 9
    · subst ha
      show interval ![1, 0, 0, 0] H - _ • interval ![1, 0, 0, 0] detForm = 0
      rw [interval_four, interval_four]; simp [detForm]
    · rw [h _ (nine_are_flashes a ha), nine_are_flashes a ha]; simp
  exact sub_eq_zero.1 key

instance : FiniteDimensional ℝ (Form 4) := inferInstance

/-- Fewer than ten statements never pin down a spacetime metric, so a small enough region has
none. This is where the object stops existing. -/
theorem breaks_down_below_ten {ι : Type*} [Fintype ι] (v : ι → Fin 4 → ℝ)
    (h : Fintype.card ι < 10) : ¬ Rich (fun a => interval (v a)) := by
  have inj : Function.Injective (LinearMap.pi fun a => interval (tenStatements a)) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    exact fun g hg => ten_suffice g fun a => congrFun hg a
  -- ten independent forms, so the dimension is at least ten
  let F : (Fin 10 → ℝ) →ₗ[ℝ] Form 4 :=
    { toFun := fun c => ⟨!![c 0, c 1, c 2, c 3; c 1, c 4, c 5, c 6; c 2, c 5, c 7, c 8;
        c 3, c 6, c 8, c 9], by
          show _ᵀ = _; ext i j; fin_cases i <;> fin_cases j <;> rfl⟩
      map_add' := fun a b => by
        apply Subtype.ext; ext i j; fin_cases i <;> fin_cases j <;> rfl
      map_smul' := fun a b => by
        apply Subtype.ext; ext i j; fin_cases i <;> fin_cases j <;> rfl }
  have hF : Function.Injective F := by
    intro a b hab
    have e : ∀ i j, (F a).1 i j = (F b).1 i j := fun i j => by rw [hab]
    funext i
    fin_cases i
    · exact e 0 0
    · exact e 0 1
    · exact e 0 2
    · exact e 0 3
    · exact e 1 1
    · exact e 1 2
    · exact e 1 3
    · exact e 2 2
    · exact e 2 3
    · exact e 3 3
  have := LinearMap.finrank_le_finrank_of_injective hF
  rw [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at this
  exact too_few _ (by omega)

end EchoMetric

#print axioms EchoMetric.exists_unique_metric
#print axioms EchoMetric.exact_when_consistent
#print axioms EchoMetric.messy_bound
#print axioms EchoMetric.metric_relabel
#print axioms EchoMetric.canonical_statements
#print axioms EchoMetric.ten_suffice
#print axioms EchoMetric.flashes_fix_up_to_scale
#print axioms EchoMetric.breaks_down_below_ten
