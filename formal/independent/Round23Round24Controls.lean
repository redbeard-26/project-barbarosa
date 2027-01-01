namespace ProjectBarbarosa.Round23Round24Controls

-- Composition with c is defined only for nonzero denominator.
theorem opposite_null_velocities_undefined :
    (-(1 : Int))*1+1*1 = 0 ∧ 1*1+(-1)*1 = 0 := by decide

-- Unnormalized boost scales, rather than preserves, a nonzero interval.
theorem raw_boost_not_isometry :
    ((2 : Int)*1-1*0)^2-(2*0-1*1)^2 = 3 ∧ (1 : Int)^2-0^2 = 1 := by decide

-- Zero scale gives an equality of cross products without defining purity.
theorem zero_radius_degenerate :
    (0 : Int)*0+0*0+0*0+0*0 = 2*(0*0) ∧ 2*(0 : Int)*0 = 0 := by decide

-- Reversible involution on two binary digits can move a mixed macrostate
-- to the aligned macrostate with smaller multiplicity.
def flipFirst (s : Bool × Bool) : Bool × Bool := (!s.1, s.2)
def multiplicity (s : Bool × Bool) : Nat := if s.1 = s.2 then 1 else 2
theorem flipFirst_involutive (s : Bool × Bool) : flipFirst (flipFirst s) = s := by
  rcases s with ⟨a,b⟩
  cases a <;> cases b <;> decide
theorem reversible_step_can_lower_multiplicity :
    multiplicity (flipFirst (true,false)) < multiplicity (true,false) := by decide

#print axioms opposite_null_velocities_undefined
#print axioms raw_boost_not_isometry
#print axioms zero_radius_degenerate
#print axioms flipFirst_involutive
#print axioms reversible_step_can_lower_multiplicity
end ProjectBarbarosa.Round23Round24Controls
