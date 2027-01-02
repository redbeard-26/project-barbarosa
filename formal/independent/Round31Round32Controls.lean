/-
Round 31–32 controls: necessary CHSH ceiling is not a sufficient state model;
Euler count algebra needs incidence/boundary/metric assumptions.
-/
namespace ProjectBarbarosa.Round31Round32Controls

theorem sub_tsirelson_table :
    let s := (2 : Int) + 2 + 2 - 1
    4 * (2 * 2) < s * s ∧ s * s < 8 * (2 * 2) := by decide

-- Three perfect positive correlations force equality of unit vectors
-- in a positive inner-product representation. Express the equality
-- consequences separately, without claiming to derive positivity.
theorem perfect_links_force_fourth {A : Type} (a0 a1 b0 b1 : A)
    (h0 : a0 = b0) (h1 : a0 = b1) (h2 : a1 = b0) : a1 = b1 :=
  h2.trans (h0.symm.trans h1)

-- Nonnegative integer weights with denominator 8 give uniform marginal
-- independent of settings. E = (weight00+weight11-weight01-weight10)/8.
def w (x y a b : Bool) : Nat :=
  if x && y then (if a == b then 3 else 1) else (if a == b then 4 else 0)
theorem table_uniform_marginals :
    ∀ x y a b : Bool,
      w x y a false + w x y a true = 4 ∧
      w x y false b + w x y true b = 4 := by decide

def corrNumer (x y : Bool) : Int :=
  (Int.ofNat (w x y false false) + Int.ofNat (w x y true true)) -
  (Int.ofNat (w x y false true) + Int.ofNat (w x y true false))
theorem table_correlations_exact :
    corrNumer false false = 8 ∧ corrNumer false true = 8 ∧
    corrNumer true false = 8 ∧ corrNumer true true = 4 := by decide

-- Euclidean closed triangulations: total triangle angle sum 180F and
-- each edge has two incident triangle sides. No topology assumed beyond
-- the incidence relation; physical curvature requires a geometric model.
theorem closed_triangular_defect (V E F : Int) (h : 3 * F = 2 * E) :
    360 * V - 180 * F = 360 * (V - E + F) := by omega

-- Single triangle (disk) has chi=1; the closed-surface defect formula
-- overcounts its boundary vertices by 180 degrees each.
theorem triangle_boundary_control :
    (360 * (3 : Int) - 180 = 900) ∧
    (180 * (3 : Int) - 180 = 360 * (3 - 3 + 1)) := by decide

-- Formula chi=0 alone does not make these counts a valid finite grid.
theorem zero_euler_allows_negative_counts :
    let m := (-1 : Int)
    let n := (1 : Int)
    m*n - 2*(m*n) + m*n = 0 ∧ m*n < 0 := by decide

#print axioms sub_tsirelson_table
#print axioms perfect_links_force_fourth
#print axioms table_uniform_marginals
#print axioms table_correlations_exact
#print axioms closed_triangular_defect
#print axioms triangle_boundary_control
#print axioms zero_euler_allows_negative_counts
end ProjectBarbarosa.Round31Round32Controls
