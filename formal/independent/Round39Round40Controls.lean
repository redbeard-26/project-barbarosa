/- Noncanonical exact negative controls for B-TEST-003-31 and B-TEST-007-02. -/
namespace ProjectBarbarosa.Round39Round40Controls
-- Squared superadditivity cannot by itself distinguish an inertial from bent path.
theorem collinear_strict_squared_no_twin_defect :
    (2+2 : Int)*(2+2) > 2*2+2*2 ∧ (2+2 : Int) = 4 ∧
    (2:Int)*2-2*2=0 := by decide
-- Affine time scaling preserves order but not elapsed numeric duration.
theorem affine_elapsed_not_invariant :
    (3:Int)*5+7-(3*2+7) = 9 ∧ (5:Int)-2=3 ∧ (9:Int) ≠ 3 := by decide
-- Timelike det=1, alpha=0, beta=1: A=I, all eigenvalue moduli equal.
theorem timelike_scalar_kernel_zero_lagrangian :
    (1:Int)*1>0 ∧ (0:Int)*1+1=1 ∧ (2:Int)*0*1=0 ∧
    (2:Int)*(1-1)*(1-1)=0 := by decide
-- A symbolic difference of eigenvalues is not their difference of moduli.
theorem opposite_roots_equal_moduli :
    (0:Int)+1*1=1 ∧ (0:Int)-1*1 = -1 ∧
    (1:Int).natAbs = (-1:Int).natAbs ∧ (8:Int)*1*1>0 := by decide
-- Rank/signature alone leaves all local operators identical if all clocks agree.
-- Any rank r aligned subspaces have all squared singular values 1.
theorem aligned_two_plane_objective_zero :
    ((1:Int)-1)*((1:Int)-1)=0 ∧ (2:Int)-1-1=0 := by decide
#print axioms collinear_strict_squared_no_twin_defect
#print axioms affine_elapsed_not_invariant
#print axioms timelike_scalar_kernel_zero_lagrangian
#print axioms opposite_roots_equal_moduli
#print axioms aligned_two_plane_objective_zero
end ProjectBarbarosa.Round39Round40Controls
