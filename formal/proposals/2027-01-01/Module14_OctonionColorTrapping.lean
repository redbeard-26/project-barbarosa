/-
  Project Barbarosa — Canonical Lean 4 Model
  Module 14: Octonion Color Trapping, Watch-Zero Cancellation, and Non-Associative Frustration
  Targets: Q15 (Strong Force & Color Confinement, 3/10) and Q16 (Confinement Scale / Mass Gap, 2/10)
  Extends: Module 1 (Oct / Oct.clock_origin_superselection)

  Axiom Firewall Status:
    DRAFT — zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    Pure Lean 4 core (no external Mathlib dependency required; ready for direct kernel check
    at https://live.lean-lang.org/).
    All theorems are purely algebraic identities on the Cayley-Dickson octonion algebra 𝕆
    over ℤ. Dynamical QCD confinement, running α_s(μ), Λ_QCD, Wilson area law, and the
    non-perturbative Yang-Mills mass gap (Q16) are NOT claimed or derived here.
-/

namespace Barbarosa.Module14

/-- Integer octonion represented in the Cayley-Dickson basis (e₀, e₁, e₂, e₃, e₄, e₅, e₆, e₇),
    with J = e₇ serving as the canonical clock / complex-structure axis. -/
@[ext]
structure OctInt where
  e0 : Int
  e1 : Int
  e2 : Int
  e3 : Int
  e4 : Int
  e5 : Int
  e6 : Int
  e7 : Int
  deriving Repr, DecidableEq

/-- Integer quaternion helper for Cayley-Dickson doubling. -/
structure QuatInt where
  q0 : Int
  q1 : Int
  q2 : Int
  q3 : Int
  deriving Repr, DecidableEq

def QuatInt.conj (a : QuatInt) : QuatInt :=
  ⟨a.q0, -a.q1, -a.q2, -a.q3⟩

def QuatInt.mul (a b : QuatInt) : QuatInt :=
  ⟨ a.q0 * b.q0 - a.q1 * b.q1 - a.q2 * b.q2 - a.q3 * b.q3,
    a.q0 * b.q1 + a.q1 * b.q0 + a.q2 * b.q3 - a.q3 * b.q2,
    a.q0 * b.q2 - a.q1 * b.q3 + a.q2 * b.q0 + a.q3 * b.q1,
    a.q0 * b.q3 + a.q1 * b.q2 - a.q2 * b.q1 + a.q3 * b.q0 ⟩

def QuatInt.add (a b : QuatInt) : QuatInt :=
  ⟨a.q0 + b.q0, a.q1 + b.q1, a.q2 + b.q2, a.q3 + b.q3⟩

def QuatInt.sub (a b : QuatInt) : QuatInt :=
  ⟨a.q0 - b.q0, a.q1 - b.q1, a.q2 - b.q2, a.q3 - b.q3⟩

def OctInt.zero : OctInt := ⟨0, 0, 0, 0, 0, 0, 0, 0⟩

def OctInt.add (x y : OctInt) : OctInt :=
  ⟨ x.e0 + y.e0, x.e1 + y.e1, x.e2 + y.e2, x.e3 + y.e3,
    x.e4 + y.e4, x.e5 + y.e5, x.e6 + y.e6, x.e7 + y.e7 ⟩

def OctInt.sub (x y : OctInt) : OctInt :=
  ⟨ x.e0 - y.e0, x.e1 - y.e1, x.e2 - y.e2, x.e3 - y.e3,
    x.e4 - y.e4, x.e5 - y.e5, x.e6 - y.e6, x.e7 - y.e7 ⟩

def OctInt.neg (x : OctInt) : OctInt :=
  ⟨-x.e0, -x.e1, -x.e2, -x.e3, -x.e4, -x.e5, -x.e6, -x.e7⟩

def OctInt.conj (x : OctInt) : OctInt :=
  ⟨x.e0, -x.e1, -x.e2, -x.e3, -x.e4, -x.e5, -x.e6, -x.e7⟩

/-- Standard Cayley-Dickson octonion multiplication:
    (a, b) * (c, d) = (a*c - d̄*b, d*a + b*c̄). -/
def OctInt.mul (x y : OctInt) : OctInt :=
  let a : QuatInt := ⟨x.e0, x.e1, x.e2, x.e3⟩
  let b : QuatInt := ⟨x.e4, x.e5, x.e6, x.e7⟩
  let c : QuatInt := ⟨y.e0, y.e1, y.e2, y.e3⟩
  let d : QuatInt := ⟨y.e4, y.e5, y.e6, y.e7⟩
  let r1 := QuatInt.sub (QuatInt.mul a c) (QuatInt.mul (QuatInt.conj d) b)
  let r2 := QuatInt.add (QuatInt.mul d a) (QuatInt.mul b (QuatInt.conj c))
  ⟨r1.q0, r1.q1, r1.q2, r1.q3, r2.q0, r2.q1, r2.q2, r2.q3⟩

def OctInt.dot (x y : OctInt) : Int :=
  x.e0 * y.e0 + x.e1 * y.e1 + x.e2 * y.e2 + x.e3 * y.e3 +
  x.e4 * y.e4 + x.e5 * y.e5 + x.e6 * y.e6 + x.e7 * y.e7

def OctInt.assoc (x y z : OctInt) : OctInt :=
  OctInt.sub (OctInt.mul (OctInt.mul x y) z) (OctInt.mul x (OctInt.mul y z))

-- Canonical basis elements e₀ .. e₇, with J = e₇.
def e0 : OctInt := ⟨1, 0, 0, 0, 0, 0, 0, 0⟩
def e1 : OctInt := ⟨0, 1, 0, 0, 0, 0, 0, 0⟩
def e2 : OctInt := ⟨0, 0, 1, 0, 0, 0, 0, 0⟩
def e3 : OctInt := ⟨0, 0, 0, 1, 0, 0, 0, 0⟩
def e4 : OctInt := ⟨0, 0, 0, 0, 1, 0, 0, 0⟩
def e5 : OctInt := ⟨0, 0, 0, 0, 0, 1, 0, 0⟩
def e6 : OctInt := ⟨0, 0, 0, 0, 0, 0, 1, 0⟩
def e7 : OctInt := ⟨0, 0, 0, 0, 0, 0, 0, 1⟩
def J  : OctInt := e7

/-! ## Part 14A: Orthogonal Split 𝕆 = ℂ_J ⊕ w (dim 2 + 6 = 8) -/

/-- Projection onto the clock/color-singlet complex line ℂ_J = span{e₀, e₇}. -/
def projC (x : OctInt) : OctInt :=
  ⟨x.e0, 0, 0, 0, 0, 0, 0, x.e7⟩

/-- Projection onto the 6D color complement w = span{e₁, e₂, e₃, e₄, e₅, e₆} ⊥ ℂ_J. -/
def projW (x : OctInt) : OctInt :=
  ⟨0, x.e1, x.e2, x.e3, x.e4, x.e5, x.e6, 0⟩

/-- Clock-axis conjugation J * x * (-J), which encodes the π/2 quadrature phase flip. -/
def conjJ (x : OctInt) : OctInt :=
  OctInt.mul (OctInt.mul J x) (OctInt.neg J)

theorem dim_split_eq : (2 : Nat) + 6 = 8 := by decide

theorem J_sq_eq_neg_e0 : OctInt.mul J J = OctInt.neg e0 := by
  decide

theorem oct_decomp (x : OctInt) :
    OctInt.add (projC x) (projW x) = x := by
  cases x
  simp [projC, projW, OctInt.add]

theorem oct_split_orthogonal (x y : OctInt) :
    OctInt.dot (projC x) (projW y) = 0 := by
  cases x; cases y
  simp [projC, projW, OctInt.dot]

/-! ## Part 14B: Commutation on ℂ_J, Anti-Commutation on w, and Watch-Zero Cancellation -/

theorem comm_on_C (x : OctInt) :
    OctInt.mul (projC x) J = OctInt.mul J (projC x) := by
  cases x
  ext <;> simp [projC, J, e7, OctInt.mul, QuatInt.mul, QuatInt.conj, QuatInt.add, QuatInt.sub]

theorem anticomm_on_W (x : OctInt) :
    OctInt.mul (projW x) J = OctInt.neg (OctInt.mul J (projW x)) := by
  cases x
  ext <;> simp [projW, J, e7, OctInt.mul, OctInt.neg, QuatInt.mul, QuatInt.conj, QuatInt.add, QuatInt.sub]

theorem conjJ_preserves_C (x : OctInt) :
    conjJ (projC x) = projC x := by
  cases x
  ext <;> simp [conjJ, projC, J, e7, OctInt.mul, OctInt.neg, QuatInt.mul, QuatInt.conj, QuatInt.add, QuatInt.sub]

theorem conjJ_flips_W (x : OctInt) :
    conjJ (projW x) = OctInt.neg (projW x) := by
  cases x
  ext <;> simp [conjJ, projW, J, e7, OctInt.mul, OctInt.neg, QuatInt.mul, QuatInt.conj, QuatInt.add, QuatInt.sub]

/-- Watch-zero cancellation on the color complement w:
    averaging x_w with its π/2 quadrature image conjJ(x_w) vanishes identically. -/
theorem watch_zero_on_W (x : OctInt) :
    OctInt.add (projW x) (conjJ (projW x)) = OctInt.zero := by
  rw [conjJ_flips_W]
  cases x
  simp [projW, OctInt.add, OctInt.neg, OctInt.zero]

/-- 100% survival on the clock/singlet line ℂ_J:
    averaging x_C with conjJ(x_C) yields 2 * x_C (unnormalized 100% survival). -/
theorem singlet_survival_on_C (x : OctInt) :
    OctInt.add (projC x) (conjJ (projC x)) = OctInt.add (projC x) (projC x) := by
  rw [conjJ_preserves_C]

/-- Exact C_J filter theorem: x + conjJ(x) = 2 * projC(x) for every octonion x ∈ 𝕆. -/
theorem watch_filter_eq_twice_projC (x : OctInt) :
    OctInt.add x (conjJ x) = OctInt.add (projC x) (projC x) := by
  cases x
  ext <;> simp [conjJ, projC, J, e7, OctInt.add, OctInt.mul, OctInt.neg, QuatInt.mul, QuatInt.conj, QuatInt.add, QuatInt.sub] <;> omega

/-! ## Part 14C: Meson/Baryon Color Singlets vs. Isolated Quarks & Non-Associativity -/

theorem quark_e1_killed : OctInt.add e1 (conjJ e1) = OctInt.zero := by decide
theorem quark_e2_killed : OctInt.add e2 (conjJ e2) = OctInt.zero := by decide
theorem quark_e3_killed : OctInt.add e3 (conjJ e3) = OctInt.zero := by decide
theorem quark_e4_killed : OctInt.add e4 (conjJ e4) = OctInt.zero := by decide
theorem quark_e5_killed : OctInt.add e5 (conjJ e5) = OctInt.zero := by decide
theorem quark_e6_killed : OctInt.add e6 (conjJ e6) = OctInt.zero := by decide

/-- Meson color-singlet sum Σ_{k=1}^6 e_k * ē_k = 6 * e₀ ∈ ℂ_J (100% survival). -/
def mesonSingletSum : OctInt :=
  OctInt.add (OctInt.mul e1 (OctInt.conj e1))
  (OctInt.add (OctInt.mul e2 (OctInt.conj e2))
  (OctInt.add (OctInt.mul e3 (OctInt.conj e3))
  (OctInt.add (OctInt.mul e4 (OctInt.conj e4))
  (OctInt.add (OctInt.mul e5 (OctInt.conj e5))
              (OctInt.mul e6 (OctInt.conj e6))))))

theorem meson_singlet_in_C : projW mesonSingletSum = OctInt.zero := by decide

theorem meson_singlet_value : mesonSingletSum = ⟨6, 0, 0, 0, 0, 0, 0, 0⟩ := by decide

/-- Baryon color-singlet triple product e₁ * (e₂ * e₃) = -e₀ ∈ ℂ_J (100% survival). -/
theorem baryon_triple_in_C : projW (OctInt.mul e1 (OctInt.mul e2 e3)) = OctInt.zero := by decide

theorem baryon_triple_value : OctInt.mul e1 (OctInt.mul e2 e3) = OctInt.neg e0 := by decide

/-- Non-associativity (color frustration) witness on w:
    [e₁, e₂, e₄] = (e₁ * e₂) * e₄ - e₁ * (e₂ * e₄) = 2 * e₇ ≠ 0. -/
theorem color_frustration_witness :
    OctInt.assoc e1 e2 e4 = ⟨0, 0, 0, 0, 0, 0, 0, 2⟩ := by decide

theorem color_frustration_nonzero : OctInt.assoc e1 e2 e4 ≠ OctInt.zero := by decide

/-- Contrast: the singlet complex line ℂ_J is strictly associative. -/
theorem assoc_zero_on_C (x y z : OctInt) :
    OctInt.assoc (projC x) (projC y) (projC z) = OctInt.zero := by
  cases x; cases y; cases z
  ext <;> simp [OctInt.assoc, OctInt.sub, OctInt.mul, projC, OctInt.zero,
                QuatInt.mul, QuatInt.conj, QuatInt.add, QuatInt.sub] <;> omega

/-! ## Part 14D: g₂ / su(3)_c Dimension Ledger & Axiom Firewall Boundary -/

def dimG2  : Nat := 14
def dimSU3 : Nat := 8
def dimW   : Nat := 6

/-- Deriving the coset dimension dim(g₂ / su(3)_c) = 14 - 8 = 6 = dim(w).
    OPEN (Axiom Firewall): Dynamical QCD running α_s(μ), Λ_QCD, Wilson area law,
    and the non-perturbative Yang-Mills mass gap (Q16) are NOT proved by this module. -/
theorem g2_su3_coset_dim_eq_dimW : dimG2 - dimSU3 = dimW := by decide

#print axioms oct_decomp
#print axioms conjJ_flips_W
#print axioms watch_zero_on_W
#print axioms watch_filter_eq_twice_projC
#print axioms meson_singlet_in_C
#print axioms baryon_triple_in_C
#print axioms color_frustration_witness
#print axioms assoc_zero_on_C
#print axioms g2_su3_coset_dim_eq_dimW

end Barbarosa.Module14
