import Module36_PauliSU2CliffordAndCasimirCore
import Module37_DiracGammaCliffordAndLorentzCore

/-!
Round 29–30 checks. Exact matrix examples over Gaussian integers.
These neither select physical signature nor demonstrate dynamical parity violation.
-/
namespace ProjectBarbarosa.Round29Round30Controls

open Module37 in
theorem imaginary_spatial_generators_square_positive :
    mMul (mScale cI γ1) (mScale cI γ1) = mId ∧
    mMul (mScale cI γ2) (mScale cI γ2) = mId ∧
    mMul (mScale cI γ3) (mScale cI γ3) = mId := by decide

open Module37 in
theorem euclidean_generators_still_anticommute :
    anticomm γ0 (mScale cI γ1) = mZero ∧
    anticomm γ0 (mScale cI γ2) = mZero ∧
    anticomm γ0 (mScale cI γ3) = mZero ∧
    anticomm (mScale cI γ1) (mScale cI γ2) = mZero ∧
    anticomm (mScale cI γ1) (mScale cI γ3) = mZero ∧
    anticomm (mScale cI γ2) (mScale cI γ3) = mZero := by decide

open Module37 in
theorem parity_conjugation_flips_chirality :
    mMul γ0 (mMul γ5 γ0) = mScale cNeg1 γ5 ∧
    mScale cNeg1 γ5 ≠ γ5 := by decide

open Module36 in
theorem doubled_spin_generators_change_square_sum :
    let X := mScale ⟨2,0⟩ σx
    let Y := mScale ⟨2,0⟩ σy
    let Z := mScale ⟨2,0⟩ σz
    mAdd (mAdd (mMul X X) (mMul Y Y)) (mMul Z Z) = mScale ⟨12,0⟩ mId := by decide

#print axioms imaginary_spatial_generators_square_positive
#print axioms euclidean_generators_still_anticommute
#print axioms parity_conjugation_flips_chirality
#print axioms doubled_spin_generators_change_square_sum
end ProjectBarbarosa.Round29Round30Controls
