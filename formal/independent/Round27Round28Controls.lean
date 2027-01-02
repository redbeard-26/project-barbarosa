/-
Round 27–28 exact controls. These are finite logical/algebraic examples,
not a thermal bath model or physical operator representation.
-/
namespace ProjectBarbarosa.Round27Round28Controls

-- Two stored bits can carry only one independent logical bit.
def duplicateBit (b : Bool) : Bool × Bool := (b, b)
theorem duplicate_only_two_states (p : Bool × Bool)
    (h : p.1 = p.2) : p = duplicateBit false ∨ p = duplicateBit true := by
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> simp_all [duplicateBit]

-- A known input need not lose any distinguishability under RESET.
def reset (_ : Bool) : Bool := false
theorem reset_on_known_input_injective (a b : Bool)
    (ha : a = false) (hb : b = false) (_ : reset a = reset b) : a = b := by
  exact ha.trans hb.symm

-- Truncated lowering and raising matrices have a nonzero commutator
-- with opposite diagonal entries, not a scalar identity.
def mul (a b : Int × Int × Int × Int) : Int × Int × Int × Int :=
  (a.1*b.1+a.2.1*b.2.2.1, a.1*b.2.1+a.2.1*b.2.2.2,
   a.2.2.1*b.1+a.2.2.2*b.2.2.1, a.2.2.1*b.2.1+a.2.2.2*b.2.2.2)
def sub (a b : Int × Int × Int × Int) : Int × Int × Int × Int :=
  (a.1-b.1,a.2.1-b.2.1,a.2.2.1-b.2.2.1,a.2.2.2-b.2.2.2)
theorem truncated_commutator :
    sub (mul (0,1,0,0) (0,0,1,0)) (mul (0,0,1,0) (0,1,0,0)) = (1,0,0,-1) := by
  decide

#print axioms duplicate_only_two_states
#print axioms reset_on_known_input_injective
#print axioms truncated_commutator
end ProjectBarbarosa.Round27Round28Controls
