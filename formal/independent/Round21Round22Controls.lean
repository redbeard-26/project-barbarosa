/- Independent controls, not canonical. B-TEST-003-20 and B-TEST-006-31.
   Evaluate Module28's AM-GM minimum interpretation and Module29's count/fraction premises. -/
namespace Barbarosa.Round21Round22Controls

/-- Equality at a later window does not imply smaller total error even with decreasing micro and increasing macro terms. -/
theorem amgm_equality_not_window_minimum :
    (3 : Int) < 4 ∧ (1 : Int) < 3 ∧
    (3 + 3 : Int) * (3 + 3) = 4 * 3 * 3 ∧ (4 + 1 : Int) < 3 + 3 := by
  decide

/-- Face-incidences and distinct boundary lattice sites are different counting conventions. -/
def faceCount (L : Nat) := 6 * L * L
def volumeCount (L : Nat) := L * L * L
def shellCount (L : Nat) := volumeCount L - volumeCount (L - 2)

theorem count_conventions_differ :
    faceCount 3 > volumeCount 3 ∧ shellCount 3 < volumeCount 3 ∧
    faceCount 6 = volumeCount 6 ∧ shellCount 6 = 152 := by
  decide

/-- An area inequality alone does not define an admissible retained mass fraction. -/
theorem area_inequality_allows_zero_denominator :
    (2 : Nat) * 0 * 0 ≤ 4 * 0 * 0 ∧ ¬ (0 : Nat) < 0 := by
  decide

#print axioms amgm_equality_not_window_minimum
#print axioms count_conventions_differ
#print axioms area_inequality_allows_zero_denominator
end Barbarosa.Round21Round22Controls
