/-
  Project Barbarosa — Q15 Gap Proposal (Pure Lean 4 Core, Zero Mathlib)
  Title: SU(3)_c Center-Symmetry (Z_3) Color Trapping & Strong-Coupling
         Wilson-Loop Area-Law / Creutz-Ratio Core
  Question: Q15 (How does the strong force emerge? — SU(3)_c color trapping)
  Extends:
    - Module 14 (OctonionColorTrapping.lean: Z_2 watch-zero & C_J ⊕ w split)
    - Module 26 (QCDAsymptoticFreedomAndCasimirCore.lean: N_c = 3 Casimirs & 1-loop beta_0)

  File: formal/proposals/2027-01-01/Q15_StrongForceGap.lean

  Axiom Firewall Status:
  - DRAFT (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Independently kernel-checked with Lean 4.15.0; see the verification receipt.
  - Check via https://live.lean-lang.org/

  Honest Scope Boundary:
  - This file formalizes EXACT discrete algebraic identities under the displayed premises; center averaging is an imposed projection, not a derivation of confinement.
      (A) Z_3 = Z(SU(3)_c) center-symmetry trapping over the Eisenstein integers Z[ω],
          killing isolated quarks (charge 1) and diquarks (charge 2) while preserving
          mesons (q q̄, charge 0) and baryons (q q q, charge 0).
      (B) Minimal R × T lattice Wilson-loop area/perimeter algebra and the exact Creutz
          ratio cancellation isolating the area-law factor u = β / (2 N_c^2) = β / 18
          from arbitrary constant and perimeter prefactors.
      (C) Strict monotonic area-law decay for 0 < p < q, linear confining potential
          with constant discrete force F(R) = σ, and a trivial perimeter-law null control.
  - It does NOT prove the continuum limit (β → ∞), absence of a roughening/deconfining
    phase transition, the non-perturbative Yang–Mills mass gap (Q16), or Λ_QCD ≈ 200 MeV.
-/

namespace Barbarosa.Q15Gap

/-!
  ## Part A: Z_3 = Z(SU(3)_c) Center-Symmetry Trapping over Eisenstein Integers Z[ω]

  An element a + b·ω ∈ Z[ω] satisfies ω^2 = -1 - ω, hence 1 + ω + ω^2 = 0.
  This upgrades Module 14's Z_2 watch-zero cancellation (x + (-x) = 0) to the exact
  center symmetry Z(SU(3)_c) = Z_3 acting on Polyakov / color-charge states.
-/

@[ext]
structure Eisenstein where
  a : Int
  b : Int
  deriving Repr, DecidableEq

def Eisenstein.zero : Eisenstein := ⟨0, 0⟩
def Eisenstein.one : Eisenstein := ⟨1, 0⟩
def Eisenstein.omega : Eisenstein := ⟨0, 1⟩
def Eisenstein.omegaSq : Eisenstein := ⟨-1, -1⟩

def Eisenstein.add (x y : Eisenstein) : Eisenstein :=
  ⟨x.a + y.a, x.b + y.b⟩

def Eisenstein.mul (x y : Eisenstein) : Eisenstein :=
  ⟨x.a * y.a - x.b * y.b, x.a * y.b + x.b * y.a - x.b * y.b⟩

/-- Exact cube-root-of-unity relation: ω^2 = -1 - ω. -/
theorem omega_sq_eq : Eisenstein.mul Eisenstein.omega Eisenstein.omega = Eisenstein.omegaSq := by
  decide

/-- Exact cube relation: ω^3 = 1. -/
theorem omega_cube_eq_one :
    Eisenstein.mul Eisenstein.omegaSq Eisenstein.omega = Eisenstein.one := by
  decide

/-- Exact Z_3 sum cancellation: 1 + ω + ω^2 = 0. -/
theorem z3_roots_sum_zero :
    Eisenstein.add (Eisenstein.add Eisenstein.one Eisenstein.omega) Eisenstein.omegaSq =
      Eisenstein.zero := by
  decide

/-- Center-symmetry average over Z_3 for a state of integer triality (N-ality) k ∈ {0,1,2}. -/
def z3Phase : Nat → Eisenstein
  | 0 => Eisenstein.one
  | 1 => Eisenstein.omega
  | _ => Eisenstein.omegaSq

def z3Average (charge : Nat) (x : Eisenstein) : Eisenstein :=
  let m := charge % 3
  let p0 := Eisenstein.mul (z3Phase 0) x
  let p1 := Eisenstein.mul (z3Phase m) x
  let p2 := Eisenstein.mul (z3Phase ((2 * m) % 3)) x
  Eisenstein.add (Eisenstein.add p0 p1) p2

/-- Isolated quark (charge 1, fundamental 3): Z_3 average vanishes identically. -/
theorem quark_z3_killed (x : Eisenstein) : z3Average 1 x = Eisenstein.zero := by
  cases x
  ext <;> simp [z3Average, z3Phase, Eisenstein.one, Eisenstein.omega, Eisenstein.omegaSq,
    Eisenstein.add, Eisenstein.mul, Eisenstein.zero] <;> omega

/-- Diquark (charge 2, anti-fundamental 3*): Z_3 average vanishes identically. -/
theorem diquark_z3_killed (x : Eisenstein) : z3Average 2 x = Eisenstein.zero := by
  cases x
  ext <;> simp [z3Average, z3Phase, Eisenstein.one, Eisenstein.omega, Eisenstein.omegaSq,
    Eisenstein.add, Eisenstein.mul, Eisenstein.zero] <;> omega

/-- Meson q q̄ (charge 1 + 2 = 3 ≡ 0 mod 3): 100% survival (unnormalized sum = 3·x). -/
theorem meson_z3_survives (x : Eisenstein) :
    z3Average (1 + 2) x = Eisenstein.add (Eisenstein.add x x) x := by
  cases x
  ext <;> simp [z3Average, z3Phase, Eisenstein.one, Eisenstein.omega, Eisenstein.omegaSq,
    Eisenstein.add, Eisenstein.mul] <;> omega

/-- Baryon q q q (charge 1 + 1 + 1 = 3 ≡ 0 mod 3): 100% survival (unnormalized sum = 3·x). -/
theorem baryon_z3_survives (x : Eisenstein) :
    z3Average (1 + 1 + 1) x = Eisenstein.add (Eisenstein.add x x) x := by
  cases x
  ext <;> simp [z3Average, z3Phase, Eisenstein.one, Eisenstein.omega, Eisenstein.omegaSq,
    Eisenstein.add, Eisenstein.mul] <;> omega

/-- General triality selection rule: a composite survives Z_3 averaging iff charge ≡ 0 (mod 3). -/
theorem z3_average_nonzero_classification (charge : Nat) (x : Eisenstein) :
    (charge % 3 = 0 → z3Average charge x = Eisenstein.add (Eisenstein.add x x) x) ∧
    (charge % 3 ≠ 0 → z3Average charge x = Eisenstein.zero) := by
  constructor
  · intro h
    cases x
    ext <;> simp [z3Average, h, z3Phase, Eisenstein.one, Eisenstein.add, Eisenstein.mul] <;> omega
  · intro h
    have hcases : charge % 3 = 1 ∨ charge % 3 = 2 := by omega
    cases hcases with
    | inl h1 =>
      cases x
      ext <;> simp [z3Average, h1, z3Phase, Eisenstein.one, Eisenstein.omega, Eisenstein.omegaSq,
        Eisenstein.add, Eisenstein.mul, Eisenstein.zero] <;> omega
    | inr h2 =>
      cases x
      ext <;> simp [z3Average, h2, z3Phase, Eisenstein.one, Eisenstein.omega, Eisenstein.omegaSq,
        Eisenstein.add, Eisenstein.mul, Eisenstein.zero] <;> omega

/-!
  ## Part B: Minimal R × T Plaquette Lattice & Exact Strong-Coupling Wilson Area Law

  Connects to Module 26's color count `nColor = 3`.
  For SU(N_c) with N_c ≥ 3 and Wilson action S = (β / N_c) Σ_p Re Tr(U_p),
  the assumed leading-order strong-coupling model for the normalized Wilson loop is:
      W(R, T) = (β / (2 N_c^2))^(R·T) = (β / 18)^(R·T)   for N_c = 3.
-/

def nColor : Nat := 3
def su3StrongCouplingDen : Nat := 2 * nColor * nColor
def su2StrongCouplingDen : Nat := 2 * 2

/-- For SU(3)_c, the exact leading strong-coupling denominator is 2·N_c^2 = 18. -/
theorem su3_strong_coupling_denom_eq_18 : su3StrongCouplingDen = 18 := by
  decide

/-- Minimal spanning surface area (number of unit plaquettes tiling an R × T loop). -/
def loopArea (R T : Nat) : Nat := R * T

/-- Loop perimeter (number of gauge links on the boundary of an R × T rectangle). -/
def loopPerimeter (R T : Nat) : Nat := 2 * (R + T)

/-- Exact plaquette-tiling additivity when gluing two rectangles along a shared edge. -/
theorem loopArea_add_spatial (R1 R2 T : Nat) :
    loopArea (R1 + R2) T = loopArea R1 T + loopArea R2 T := by
  simp [loopArea, Nat.add_mul]

theorem loopArea_add_temporal (R T1 T2 : Nat) :
    loopArea R (T1 + T2) = loopArea R T1 + loopArea R T2 := by
  simp [loopArea, Nat.mul_add]

/-- General factorized Wilson loop with constant c0, perimeter factor s, and area factor u:
    W(R, T) = c0 * s^(2(R+T)) * u^(R·T). -/
def wilsonFactorized (c0 s u R T : Nat) : Nat :=
  c0 * s ^ loopPerimeter R T * u ^ loopArea R T

/-- Exact algebraic Creutz ratio identity (cross-multiplied to avoid division):
    W(R+1, T+1) * W(R, T) = u * W(R+1, T) * W(R, T+1)
    for ALL R, T, c0, s, u. Perimeter and constant prefactors cancel identically! -/
theorem creutz_ratio_exact_area_law (c0 s u R T : Nat) :
    wilsonFactorized c0 s u (R + 1) (T + 1) * wilsonFactorized c0 s u R T =
    u * (wilsonFactorized c0 s u (R + 1) T * wilsonFactorized c0 s u R (T + 1)) := by
  have hP : loopPerimeter (R + 1) (T + 1) + loopPerimeter R T =
      loopPerimeter (R + 1) T + loopPerimeter R (T + 1) := by
    simp [loopPerimeter]; omega
  have hA : loopArea (R + 1) (T + 1) + loopArea R T =
      1 + (loopArea (R + 1) T + loopArea R (T + 1)) := by
    simp [loopArea, Nat.add_mul, Nat.mul_add]; omega
  calc
    wilsonFactorized c0 s u (R + 1) (T + 1) * wilsonFactorized c0 s u R T
      = (c0 * c0) * (s ^ loopPerimeter (R + 1) (T + 1) * s ^ loopPerimeter R T) *
          (u ^ loopArea (R + 1) (T + 1) * u ^ loopArea R T) := by
            simp [wilsonFactorized]; ac_rfl
    _ = (c0 * c0) * s ^ (loopPerimeter (R + 1) (T + 1) + loopPerimeter R T) *
          u ^ (loopArea (R + 1) (T + 1) + loopArea R T) := by
            rw [← Nat.pow_add, ← Nat.pow_add]
    _ = (c0 * c0) * s ^ (loopPerimeter (R + 1) T + loopPerimeter R (T + 1)) *
          u ^ (1 + (loopArea (R + 1) T + loopArea R (T + 1))) := by
            rw [hP, hA]
    _ = u * ((c0 * c0) * (s ^ loopPerimeter (R + 1) T * s ^ loopPerimeter R (T + 1)) *
          (u ^ loopArea (R + 1) T * u ^ loopArea R (T + 1))) := by
            rw [Nat.pow_add, Nat.pow_add, Nat.pow_add, Nat.pow_one]; ac_rfl
    _ = u * (wilsonFactorized c0 s u (R + 1) T * wilsonFactorized c0 s u R (T + 1)) := by
            simp [wilsonFactorized]; ac_rfl

/-- Null control — pure perimeter law (u = 1):
    Creutz ratio is identically 1 (zero string tension). -/
theorem perimeter_law_creutz_trivial (c0 s R T : Nat) :
    wilsonFactorized c0 s 1 (R + 1) (T + 1) * wilsonFactorized c0 s 1 R T =
    wilsonFactorized c0 s 1 (R + 1) T * wilsonFactorized c0 s 1 R (T + 1) := by
  have h := creutz_ratio_exact_area_law c0 s 1 R T
  simpa using h

/-!
  ## Part C: Strict Area-Law Decay & Linear Static Quark Potential
-/

/-- Strict monotonic decay of (p/q)^A for 0 < p < q and A_1 < A_2,
    cross-multiplied in Nat: p^A2 * q^A1 < p^A1 * q^A2. -/
theorem wilson_strict_area_decay (p q A1 A2 : Nat)
    (hp : 0 < p) (hpq : p < q) (hA : A1 < A2) :
    p ^ A2 * q ^ A1 < p ^ A1 * q ^ A2 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt hA
  clear hA
  have hpow : p ^ (k + 1) < q ^ (k + 1) := by
    induction k with
    | zero => simpa using hpq
    | succ k ih =>
      have h1 : p ^ (k + 1) * p < q ^ (k + 1) * p := Nat.mul_lt_mul_of_pos_right ih hp
      have hqpos : 0 < q ^ (k + 1) := Nat.pow_pos (Nat.lt_trans hp hpq)
      have h2 : q ^ (k + 1) * p < q ^ (k + 1) * q := Nat.mul_lt_mul_of_pos_left hpq hqpos
      simpa [Nat.pow_succ] using Nat.lt_trans h1 h2
  have hscale : 0 < p ^ A1 * q ^ A1 :=
    Nat.mul_pos (Nat.pow_pos hp) (Nat.pow_pos (Nat.lt_trans hp hpq))
  calc
    p ^ (A1 + k + 1) * q ^ A1
      = (p ^ A1 * q ^ A1) * p ^ (k + 1) := by
          have he : A1 + k + 1 = A1 + (k + 1) := by omega
          rw [he, Nat.pow_add]; ac_rfl
    _ < (p ^ A1 * q ^ A1) * q ^ (k + 1) := Nat.mul_lt_mul_of_pos_left hpow hscale
    _ = p ^ A1 * q ^ (A1 + k + 1) := by
          have he : A1 + k + 1 = A1 + (k + 1) := by omega
          rw [he, Nat.pow_add q A1 (k + 1)]; ac_rfl

/-- Linear static quark-antiquark potential V(R) = σ·R + V0 yields a strictly positive,
    distance-independent confining force F(R) = V(R+1) - V(R) = σ. -/
def linearPotential (sigma V0 R : Nat) : Nat := sigma * R + V0

theorem confining_force_constant (sigma V0 R : Nat) :
    linearPotential sigma V0 (R + 1) - linearPotential sigma V0 R = sigma := by
  simp [linearPotential, Nat.mul_succ]
  omega

theorem confining_potential_strictly_grows (sigma V0 R1 R2 : Nat)
    (hs : 0 < sigma) (hR : R1 < R2) :
    linearPotential sigma V0 R1 < linearPotential sigma V0 R2 := by
  simp only [linearPotential]
  have hmul : sigma * R1 < sigma * R2 := Nat.mul_lt_mul_of_pos_left hR hs
  omega

/-!
  Axiom Firewall Audit Commands (verify standard axioms only in live Lean 4 kernel)
-/
#print axioms omega_sq_eq
#print axioms omega_cube_eq_one
#print axioms z3_roots_sum_zero
#print axioms quark_z3_killed
#print axioms diquark_z3_killed
#print axioms meson_z3_survives
#print axioms baryon_z3_survives
#print axioms z3_average_nonzero_classification
#print axioms su3_strong_coupling_denom_eq_18
#print axioms loopArea_add_spatial
#print axioms loopArea_add_temporal
#print axioms creutz_ratio_exact_area_law
#print axioms perimeter_law_creutz_trivial
#print axioms wilson_strict_area_decay
#print axioms confining_force_constant
#print axioms confining_potential_strictly_grows

end Barbarosa.Q15Gap
