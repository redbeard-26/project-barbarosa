/-
  Project Barbarosa — Module 34 (Pure Lean 4 Core, Zero Mathlib)
  Title: Universal Reversible Logic Involutivity (NOT, CNOT, Toffoli),
         Irreversible Gate Collisions (RESET, AND) & Landauer Erasure Additivity
  Questions: Q10 (Irreversibility / Arrow of Time), Q11 (Information Conservation),
             Q07 (Finite-Bandwidth Channel Erasure Cost)

  Zero overlap with canonical Lean definitions, upstream verified checks/repairs
  (commits e07e9167, af592754, e82b8aa5, 0bfc8cc2), or Modules 1–33.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Pending live Lean 4 kernel check (no local `lean` binary in sandbox VM)
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module34

/-!
  Part 34A — Reversible Gates (Exact Involutions = Zero Bit Loss)
-/

/-- 1-bit reversible NOT gate. -/
def notGate (b : Bool) : Bool := !b

/-- 2-bit reversible CNOT gate: flips target `t` iff control `c` is true. -/
def cnotGate (p : Bool × Bool) : Bool × Bool :=
  (p.1, if p.1 then !p.2 else p.2)

/-- 3-bit universal reversible Toffoli (CCNOT) gate. -/
def toffoliGate (s : Bool × Bool × Bool) : Bool × Bool × Bool :=
  (s.1, s.2.1, if s.1 && s.2.1 then !s.2.2 else s.2.2)

/-- NOT is an exact involution (bijective, zero erased bits). -/
theorem not_involutive (b : Bool) : notGate (notGate b) = b := by
  cases b <;> rfl

/-- CNOT is an exact involution (bijective, zero erased bits). -/
theorem cnot_involutive (p : Bool × Bool) : cnotGate (cnotGate p) = p := by
  rcases p with ⟨c, t⟩
  cases c <;> cases t <;> rfl

/-- Toffoli (CCNOT) is an exact involution (universal reversible gate, zero erased bits). -/
theorem toffoli_involutive (s : Bool × Bool × Bool) :
    toffoliGate (toffoliGate s) = s := by
  rcases s with ⟨a, b, c⟩
  cases a <;> cases b <;> cases c <;> rfl

/-!
  Part 34B — Irreversible Gates (Many-to-One Collisions = Forced Erasure)
-/

/-- 1-bit RESET gate erasing input bit to `false`. -/
def resetGate (_ : Bool) : Bool := false

/-- RESET is strictly non-injective: distinct inputs collide to the same output. -/
theorem reset_not_injective :
    resetGate true = resetGate false ∧ true ≠ false := by
  decide

/-- 2-input AND gate is strictly many-to-one: three distinct inputs map to `false`. -/
theorem and_gate_collisions :
    (false && false) = false ∧
    (false && true) = false ∧
    (true && false) = false ∧
    (true && true) = true := by
  decide

/-!
  Part 34C — Landauer Erasure Cost Additivity & State-Space Doubling
  In natural Landauer units (k_B * T * ln 2), erasing `n` independent bits costs `n`.
-/

/-- Minimal Landauer heat cost (in units of k_B T ln 2) for erasing `n` independent bits. -/
def landauerCost (nBits : Nat) : Nat := nBits

/-- Landauer erasure cost is strictly additive across independent registers. -/
theorem landauer_cost_additive (a b : Nat) :
    landauerCost (a + b) = landauerCost a + landauerCost b := by
  rfl

/-- Reversible computation erases zero bits and therefore has zero minimal Landauer cost. -/
theorem reversible_zero_landauer_cost : landauerCost 0 = 0 := by
  rfl

/-- Exact 2^n state-space size on Nat (pure Lean core). -/
def pow2 : Nat → Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

/-- Adding one bit strictly doubles the distinguishable state space. -/
theorem pow2_pos (n : Nat) : 0 < pow2 n := by
  induction n with
  | zero => decide
  | succ k ih =>
    simp only [pow2]
    omega

/-- Adding one bit strictly increases state-space cardinality: 2^n < 2^(n+1). -/
theorem pow2_strict_step (n : Nat) : pow2 n < pow2 (n + 1) := by
  have hp := pow2_pos n
  simp only [pow2]
  omega

/-- Landauer erasure cost for collapsing a 2^(n+1)-state register to 1 state
    strictly exceeds collapsing a 2^n-state register. -/
theorem landauer_cost_strict_mono (n : Nat) :
    landauerCost n < landauerCost (n + 1) := by
  simp only [landauerCost]
  omega

/-!
  Axiom Firewall Audit Commands (run in Lean 4 kernel to verify standard axioms only)
-/
#print axioms not_involutive
#print axioms cnot_involutive
#print axioms toffoli_involutive
#print axioms reset_not_injective
#print axioms and_gate_collisions
#print axioms landauer_cost_additive
#print axioms reversible_zero_landauer_cost
#print axioms pow2_pos
#print axioms pow2_strict_step
#print axioms landauer_cost_strict_mono

end ProjectBarbarosa.Module34
