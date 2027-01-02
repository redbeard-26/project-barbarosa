/- Noncanonical controls B-TEST-003-32, B-TEST-007-03, B-TEST-005-06. -/
namespace ProjectBarbarosa.Round41Round42Controls
theorem negative_energy_null_headon_spacelike :
   ((1:Int)*1-1*1=0) ∧ ((-1:Int)*(-1)-1*1=0) ∧
   ((1:Int)+(-1))*((1:Int)+(-1))-(1+1)*(1+1) = -4 := by decide
theorem massless_shell_includes_past_and_zero :
   (-1:Int)*(-1)-1*1=0 ∧ (-1:Int)<0 ∧ (0:Int)*0-0*0=0 := by decide
theorem null_dot_positive_does_not_constrain_tensor :
   (1:Int)*1-1*(-1)=2 ∧ (-1:Int)*1*1+0*1*1<0 := by decide
theorem isotropic_nonphysical_negative_gram :
   let q : Int := -1
   (q-q)*(q-q)+4*(0*0+0*0)=0 ∧ q+q<0 := by decide
theorem zero_dirichlet_does_not_select_distinct_clocks :
   (1:Int)*(4-4)*(4-4)+2*(4-4)*(4-4)+3*(4-4)*(4-4)=0 := by decide
-- For L = [[2,-1],[-1,2]], the off-diagonal t^3 coefficient
-- in sin(t sqrt L)/sqrt L is -L21/6 = 1/6, not zero.
theorem dense_wave_leading_cross_coefficient_nonzero :
   -(-1:Int)=1 ∧ -(-1:Int)≠0 := by decide
#print axioms negative_energy_null_headon_spacelike
#print axioms massless_shell_includes_past_and_zero
#print axioms null_dot_positive_does_not_constrain_tensor
#print axioms isotropic_nonphysical_negative_gram
#print axioms zero_dirichlet_does_not_select_distinct_clocks
#print axioms dense_wave_leading_cross_coefficient_nonzero
end ProjectBarbarosa.Round41Round42Controls
