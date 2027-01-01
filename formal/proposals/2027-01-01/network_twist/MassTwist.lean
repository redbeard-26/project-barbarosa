import TwistJoin
import Mathlib.Algebra.Order.Floor
import Mathlib.Algebra.Order.Archimedean.Basic

/-! Proposal, 2026-12-31. Outside the canonical model.
Does a group's mass set the twist around it? Part 1: the current rules do not say so.
Part 2: which rules are possible if groups must behave like single blocks. -/

noncomputable section

open Matrix

namespace MassTwist

/-! ### Part 1: the current rules leave twist free -/

/-- Any two states can be joined by a link with any frame change. States put no limit on frames. -/
theorem any_frame_fits (X Y : Herm2) (U : M2) :
    ∃ L : Link, L.frame = U ∧ L.carry X.toMat = Y.toMat :=
  ⟨⟨U, Y.toMat - U * X.toMat * Uᴴ⟩, rfl, by simp [Link.carry]⟩

/-- Every choice of node states, hence of masses, allows a network with no twist at all. -/
theorem any_masses_allow_no_twist {V : Type*} [Fintype V] [DecidableEq V] (s t : V → V)
    (hst : ∀ i, s (t i) = t (s i)) (X : V → Herm2) :
    ∃ K L : V → Link, (∀ i, (K i).carry (X i).toMat = (X (s i)).toMat) ∧
      (∀ i, (L i).carry (X i).toMat = (X (t i)).toMat) ∧
      TwistJoin.tw (TwistJoin.array t fun i => (L i).frame)
        (TwistJoin.array s fun i => (K i).frame) = 0 :=
  ⟨fun i => Link.ofStates (X i) (X (s i)), fun i => Link.ofStates (X i) (X (t i)),
    fun _ => Link.ofStates_carry _ _, fun _ => Link.ofStates_carry _ _,
    TwistJoin.canonical_no_twist s t hst X⟩

/-- The order twist of two light blocks: its squared size is twice the squared overlap of the halves
times the determinant (squared mass) of the pair. -/
theorem pair_order_twist (a b c d : ℂ) :
    trace ((TwistJoin.tw (Herm2.pureLink a b).toMat (Herm2.pureLink c d).toMat)ᴴ *
      TwistJoin.tw (Herm2.pureLink a b).toMat (Herm2.pureLink c d).toMat) =
    ((2 * Complex.normSq (star a * c + star b * d) *
      Herm2.det (Herm2.add (Herm2.pureLink a b) (Herm2.pureLink c d)) : ℝ) : ℂ) := by
  apply Complex.ext <;>
  simp [TwistJoin.tw, Herm2.toMat, Herm2.pureLink, Herm2.add, Herm2.det, trace, mul_apply,
    Fin.sum_univ_two, conjTranspose_apply, Complex.normSq_apply] <;> ring

/-- A massive pair at rest has no order twist, so that quantity cannot be what mass produces. -/
theorem rest_pair_no_order_twist :
    Herm2.det (Herm2.add (Herm2.pureLink 1 0) (Herm2.pureLink 0 1)) = 1 ∧
    TwistJoin.tw (Herm2.pureLink 1 0).toMat (Herm2.pureLink 0 1).toMat = 0 := by
  constructor
  · simp [Herm2.det, Herm2.add, Herm2.pureLink]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [TwistJoin.tw, Herm2.toMat, Herm2.pureLink, mul_apply, Fin.sum_univ_two]

/-- If a loop must return a massive block at rest to itself without a shift, its leftover is a pure
rotation: mass limits the kind of twist, not the amount. -/
theorem rest_block_leftover_is_rotation (W : M2) (m : ℂ) (hm : m ≠ 0)
    (h : W * (m • (1 : M2)) * Wᴴ = m • (1 : M2)) : W * Wᴴ = 1 := by
  rw [mul_smul_comm, Matrix.mul_one, smul_mul_assoc] at h
  exact smul_right_injective _ hm h

/-! ### Part 2: rules that respect grouping -/

/-- `f P` is the total twist around a group with block `P`. -/
structure GroupRule (f : Herm2 → ℝ) : Prop where
  /-- The twist around a group is the sum of the twists around its parts. -/
  adds : ∀ X Y, f (Herm2.add X Y) = f X + f Y
  /-- For a light link only its energy matters, not its direction. -/
  no_direction : ∀ a b c d : ℂ,
    Complex.normSq a + Complex.normSq b = Complex.normSq c + Complex.normSq d →
    f (Herm2.pureLink a b) = f (Herm2.pureLink c d)
  /-- A light link never makes negative twist. -/
  nonneg : ∀ a b : ℂ, 0 ≤ f (Herm2.pureLink a b)

/-- A rule that uses only the determinant (squared mass) and respects grouping gives no twist to any
pair of light links, however massive the pair. -/
theorem mass_only_rule_is_zero (g : ℝ → ℝ)
    (adds : ∀ X Y : Herm2, g (Herm2.det (Herm2.add X Y)) = g (Herm2.det X) + g (Herm2.det Y))
    (a b c d : ℂ) :
    g (Herm2.det (Herm2.add (Herm2.pureLink a b) (Herm2.pureLink c d))) = 0 := by
  have z : g 0 = 0 := by
    have := adds ⟨0, 0, 0⟩ ⟨0, 0, 0⟩
    simp [Herm2.det, Herm2.add] at this
    exact this
  rw [adds, Herm2.det_pureLink, Herm2.det_pureLink, z, add_zero]

/-- An additive function that is nonnegative on nonnegative numbers is multiplication by a constant. -/
theorem additive_nonneg_linear (h : ℝ →+ ℝ) (pos : ∀ s, 0 ≤ s → 0 ≤ h s) (s : ℝ) :
    h s = h 1 * s := by
  have mono : ∀ x y, x ≤ y → h x ≤ h y := fun x y hxy => by
    have := pos (y - x) (sub_nonneg.2 hxy); rw [map_sub] at this; linarith
  have bound : ∀ n : ℕ, |h s - h 1 * s| * n ≤ h 1 := by
    intro n
    have e : h (n * s) = n * h s := by simpa [nsmul_eq_mul] using map_nsmul h n s
    have k : h (⌊(n : ℝ) * s⌋ : ℝ) = ⌊(n : ℝ) * s⌋ * h 1 := by
      simpa [zsmul_eq_mul] using map_zsmul h ⌊(n : ℝ) * s⌋ 1
    have l1 := mono _ _ (Int.floor_le ((n : ℝ) * s))
    have l2 := mono _ _ (Int.lt_floor_add_one ((n : ℝ) * s)).le
    rw [map_add] at l2
    rw [k, e] at l1 l2
    have p1 := pos 1 zero_le_one
    have f1 := mul_le_mul_of_nonneg_right (Int.floor_le ((n : ℝ) * s)) p1
    have f2 := mul_le_mul_of_nonneg_right (Int.lt_floor_add_one ((n : ℝ) * s)).le p1
    rw [← abs_of_nonneg (Nat.cast_nonneg n : (0 : ℝ) ≤ n), ← abs_mul, abs_le]
    constructor <;> nlinarith
  by_contra hne
  have hp : 0 < |h s - h 1 * s| := abs_pos.2 (sub_ne_zero.2 hne)
  obtain ⟨n, hn⟩ := exists_nat_gt (h 1 / |h s - h 1 * s|)
  rw [div_lt_iff₀ hp] at hn
  have := bound n
  linarith [mul_comm (n : ℝ) |h s - h 1 * s|]

/-- A group built from light links. -/
def group (L : List (ℂ × ℂ)) : Herm2 :=
  L.foldr (fun p X => Herm2.add (Herm2.pureLink p.1 p.2) X) ⟨0, 0, 0⟩

/-- Any rule that respects grouping is one constant times the group's energy (half trace). -/
theorem group_rule_is_energy (f : Herm2 → ℝ) (hf : GroupRule f) :
    ∃ κ : ℝ, 0 ≤ κ ∧ ∀ L, f (group L) = κ * Herm2.halfTrace (group L) := by
  have z : f ⟨0, 0, 0⟩ = 0 := by
    have := hf.adds ⟨0, 0, 0⟩ ⟨0, 0, 0⟩
    simp [Herm2.add] at this; exact this
  let h : ℝ →+ ℝ :=
    { toFun := fun s => f ⟨s, 0, 0⟩, map_zero' := z,
      map_add' := fun x y => by
        have := hf.adds ⟨x, 0, 0⟩ ⟨y, 0, 0⟩
        simpa [Herm2.add] using this }
  have pl : ∀ s : ℝ, 0 ≤ s → Herm2.pureLink (Real.sqrt s : ℂ) 0 = ⟨s, 0, 0⟩ := fun s hs => by
    simp [Herm2.pureLink, Complex.normSq_ofReal, Real.mul_self_sqrt hs]
  have pos : ∀ s, 0 ≤ s → 0 ≤ h s := fun s hs => by
    have := hf.nonneg (Real.sqrt s) 0; rwa [pl s hs] at this
  have one : ∀ a b : ℂ, f (Herm2.pureLink a b) =
      h 1 * (Complex.normSq a + Complex.normSq b) := fun a b => by
    have nn : 0 ≤ Complex.normSq a + Complex.normSq b :=
      add_nonneg (Complex.normSq_nonneg _) (Complex.normSq_nonneg _)
    rw [hf.no_direction a b (Real.sqrt (Complex.normSq a + Complex.normSq b)) 0
      (by simp [Complex.normSq_ofReal, Real.mul_self_sqrt nn]), pl _ nn]
    exact additive_nonneg_linear h pos _
  refine ⟨2 * h 1, mul_nonneg zero_le_two (pos 1 zero_le_one), fun L => ?_⟩
  induction L with
  | nil => simp [group, z, Herm2.halfTrace]
  | cons p L ih =>
    have : group (p :: L) = Herm2.add (Herm2.pureLink p.1 p.2) (group L) := rfl
    rw [this, hf.adds, one, ih]
    simp only [Herm2.halfTrace, Herm2.add, Herm2.pureLink]
    ring

/-- Every constant `κ ≥ 0`, including zero, gives a rule of this kind. The rules fix the form of the
law, not its strength, and do not force any twist. -/
theorem every_strength_allowed (κ : ℝ) (hκ : 0 ≤ κ) :
    GroupRule fun X => κ * Herm2.halfTrace X where
  adds X Y := by simp only [Herm2.halfTrace, Herm2.add]; ring
  no_direction a b c d h := by simp only [Herm2.halfTrace, Herm2.pureLink, h]
  nonneg a b := mul_nonneg hκ (div_nonneg
    (add_nonneg (Complex.normSq_nonneg _) (Complex.normSq_nonneg _)) zero_le_two)

/-- At rest the energy is the mass, so the twist is `κ` times the mass. -/
theorem rest_energy_is_mass (X : Herm2) (h1 : Herm2.c1 X = 0) (h2 : Herm2.c2 X = 0)
    (h3 : Herm2.c3 X = 0) (hE : 0 ≤ Herm2.halfTrace X) :
    Herm2.halfTrace X = Real.sqrt (Herm2.det X) := by
  have := Herm2.clock_budget X
  rw [h1, h2, h3] at this
  rw [show Herm2.det X = Herm2.halfTrace X ^ 2 by linarith, Real.sqrt_sq hE]

end MassTwist

#print axioms MassTwist.any_frame_fits
#print axioms MassTwist.any_masses_allow_no_twist
#print axioms MassTwist.pair_order_twist
#print axioms MassTwist.rest_pair_no_order_twist
#print axioms MassTwist.rest_block_leftover_is_rotation
#print axioms MassTwist.mass_only_rule_is_zero
#print axioms MassTwist.additive_nonneg_linear
#print axioms MassTwist.group_rule_is_energy
#print axioms MassTwist.every_strength_allowed
#print axioms MassTwist.rest_energy_is_mass
