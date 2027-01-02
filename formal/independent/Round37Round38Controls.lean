/-
Round 37–38 exact controls. Order and conformal geometry are weaker
than metric normalization, invariant volume, or a lattice automorphism.
-/
namespace ProjectBarbarosa.Round37Round38Controls

-- Closed null-lattice rectangle endpoints (0,0),(0,2):
-- zero area, but three causal events.
def inClosedRect (u v : Int) : Prop :=
  0 ≤ u ∧ u ≤ 0 ∧ 0 ≤ v ∧ v ≤ 2
theorem null_interval_contains_three_lattice_events :
    inClosedRect 0 0 ∧ inClosedRect 0 1 ∧ inClosedRect 0 2 ∧
    (0 : Int)*2 = 0 ∧
    (∀ u v : Int, inClosedRect u v → u = 0 ∧ (v = 0 ∨ v = 1 ∨ v = 2)) := by
  refine ⟨by unfold inClosedRect; decide, by unfold inClosedRect; decide, by unfold inClosedRect; decide, by decide, ?_⟩
  intro u v h
  unfold inClosedRect at h
  omega

-- For t,x integer the u,v transformation imposes the same parity:
-- u+v = 2t. The pair (0,1) has no integer preimage.
theorem null_grid_not_integer_spacetime_surjective :
    ¬ ∃ t x : Int, t+x = 0 ∧ t-x = 1 := by
  intro h
  rcases h with ⟨t,x,h1,h2⟩
  omega

-- Independent positive coordinate changes preserve order, but
-- (a,b)=(2,1) sends area 1 to area 4.
theorem order_preserved_not_area :
    (∀ u v : Int, u ≤ v ↔ 4*u ≤ 4*v) ∧
    (4 : Int)*1 = 4 ∧ (4 : Int)*1 ≠ 1 := by
  refine ⟨?_, by decide, by decide⟩
  intro u v
  omega

-- Cleared denominator boosts are not integer lattice automorphisms.
theorem cleared_boost_non_surjective :
    ¬ ∃ u : Int, (2 : Int)*2*u = 1 := by
  intro h
  rcases h with ⟨u,hu⟩
  omega

-- Reversing (a,b) clears denominators again rather than inverting.
theorem cleared_boost_inverse_requires_normalization :
    (1 : Int)*1*(2*2*1) = 4 ∧
    (2 : Int)*2*(1*1*1) = 4 ∧
    (4 : Int)*4 = 16 := by decide

#print axioms null_interval_contains_three_lattice_events
#print axioms null_grid_not_integer_spacetime_surjective
#print axioms order_preserved_not_area
#print axioms cleared_boost_non_surjective
#print axioms cleared_boost_inverse_requires_normalization
end ProjectBarbarosa.Round37Round38Controls
