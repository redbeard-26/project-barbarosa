namespace ProjectBarbarosa.Round25Round26Controls
-- Same rational w = -1/4, opposite unnormalized acceleration signs.
theorem eos_sign_requires_positive_den :
    (-(4+3*(-1)) : Int) = -1 ∧ ( -((-4)+3*1) : Int) = 1 := by decide
-- With radiation the matter+Lambda-only threshold is not sufficient.
-- m=0, radiation=6, Lambda=4, closure S=10; 3 Lambda>S but
-- rho+3p proportional to m+2 radiation-2 Lambda = 4 > 0.
theorem radiation_changes_acceleration_threshold :
    (10 : Int) < 3 * 4 ∧ (0 : Int) + 6 + 4 = 10 ∧ (0 : Int) + 2*6-2*4 > 0 := by decide
-- Area-one shear (q,p) -> (q+p,p) changes Euclidean oscillator energy.
theorem area_preservation_not_energy_preservation :
    (1 : Int)*1-1*0=1 ∧ ((0+1 : Int)^2+1^2) > (0^2+1^2) := by decide
-- A Pythagorean raw rotation is scaled, not an energy-isometry before division.
theorem unnormalized_rotation_increases_energy :
    (3 : Int)^2+4^2=5^2 ∧ (3*1+4*0 : Int)^2+(-4*1+3*0)^2=25 ∧ (1 : Int)^2+0^2=1 := by decide
#print axioms eos_sign_requires_positive_den
#print axioms radiation_changes_acceleration_threshold
#print axioms area_preservation_not_energy_preservation
#print axioms unnormalized_rotation_increases_energy
end ProjectBarbarosa.Round25Round26Controls
