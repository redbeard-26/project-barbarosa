/-
Round 33–34 exact controls. No claim of emergent signature, physical
CPT dynamics, or numerical convergence from these algebraic checks.
-/
namespace ProjectBarbarosa.Round33Round34Controls

-- The same coordinate sign flips preserve the Euclidean square.
def euclideanSq (t x y z : Int) := t*t+x*x+y*y+z*z
theorem sign_flips_do_not_select_signature (t x y z : Int) :
    euclideanSq (-t) (-x) (-y) (-z) = euclideanSq t x y z := by
  simp only [euclideanSq, Int.neg_mul_neg]

-- An involution of data need not be a symmetry of a chosen observable.
def chargeObservable (q : Int) : Int := q+1
theorem charge_sign_flip_not_dynamical_symmetry :
    chargeObservable 1 ≠ chargeObservable (-1) := by decide

-- A nontrivial rational boost (t',x')=(5t+3x,3t+5x)/4
-- has the identity's orientation signs but is not the identity.
theorem rational_boost_on_time_axis :
    (5 : Int)*5 - 3*3 = 4*4 ∧ (5 : Int) > 0 ∧ (3 : Int) ≠ 0 := by decide

-- Under an exact fit, replacing packet variance 4 with a four-packet
-- mean variance 1 decreases Xi² from 4/(16+4) to 1/(16+1).
-- Comparison by positive denominator cross multiplication.
theorem variance_convention_changes_fit_score :
    (1 : Int)*(16+4) < 4*(16+1) := by decide

#print axioms sign_flips_do_not_select_signature
#print axioms charge_sign_flip_not_dynamical_symmetry
#print axioms rational_boost_on_time_axis
#print axioms variance_convention_changes_fit_score
end ProjectBarbarosa.Round33Round34Controls
