/-
  Project Barbarosa — Module 41 (Pure Lean 4 Core, Zero Mathlib)
  Title: 3D Rotation Lie Algebra so(3) (Spin-1 Adjoint Generators),
         Exact Commutation Relations, Jacobi Identity, Casimir Invariant
         L^2 = -2 I_3 & Infinitesimal Norm-Preservation v · (L_k v) = 0
  Questions: Q12/Q18 (Lie Algebra & Spin-1 vs Spin-1/2),
             Q01/Q02/Q04 (3D Rotational Invariance of Emergent Flat Patches)

  Acknowledges upstream commit c6493d16 (bathtub v2 preserved with
  variance/pinning ablations; Module 40 CPT verified).
  Zero overlap with canonical Lean definitions or Modules 1–40.

  Axiom Firewall Status:
  - DRAFT proposal (pure Lean 4 core; zero Mathlib imports)
  - Zero `sorry`, zero `admit`, zero custom `axiom` declarations
  - Independent Lean 4.15.0 repaired copy; see Round 35–36 audit.
  - Check via https://live.lean-lang.org/
-/

namespace ProjectBarbarosa.Module41

/-- 3-component integer vector (x, y, z). -/
structure Vec3 where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq, Repr

/-- 3x3 integer matrix, row-major. -/
structure Mat3 where
  r00 : Int
  r01 : Int
  r02 : Int
  r10 : Int
  r11 : Int
  r12 : Int
  r20 : Int
  r21 : Int
  r22 : Int
  deriving DecidableEq, Repr

def mZero : Mat3 := ⟨0, 0, 0, 0, 0, 0, 0, 0, 0⟩
def mId   : Mat3 := ⟨1, 0, 0, 0, 1, 0, 0, 0, 1⟩

def mAdd (A B : Mat3) : Mat3 :=
  ⟨A.r00 + B.r00, A.r01 + B.r01, A.r02 + B.r02,
   A.r10 + B.r10, A.r11 + B.r11, A.r12 + B.r12,
   A.r20 + B.r20, A.r21 + B.r21, A.r22 + B.r22⟩

def mSub (A B : Mat3) : Mat3 :=
  ⟨A.r00 - B.r00, A.r01 - B.r01, A.r02 - B.r02,
   A.r10 - B.r10, A.r11 - B.r11, A.r12 - B.r12,
   A.r20 - B.r20, A.r21 - B.r21, A.r22 - B.r22⟩

def mNeg (A : Mat3) : Mat3 :=
  ⟨-A.r00, -A.r01, -A.r02, -A.r10, -A.r11, -A.r12, -A.r20, -A.r21, -A.r22⟩

def mTrans (A : Mat3) : Mat3 :=
  ⟨A.r00, A.r10, A.r20, A.r01, A.r11, A.r21, A.r02, A.r12, A.r22⟩

def mScale (k : Int) (A : Mat3) : Mat3 :=
  ⟨k * A.r00, k * A.r01, k * A.r02,
   k * A.r10, k * A.r11, k * A.r12,
   k * A.r20, k * A.r21, k * A.r22⟩

def mTrace (A : Mat3) : Int := A.r00 + A.r11 + A.r22

def dot3 (a0 a1 a2 b0 b1 b2 : Int) : Int := a0 * b0 + a1 * b1 + a2 * b2

def mMul (A B : Mat3) : Mat3 :=
  ⟨dot3 A.r00 A.r01 A.r02 B.r00 B.r10 B.r20,
   dot3 A.r00 A.r01 A.r02 B.r01 B.r11 B.r21,
   dot3 A.r00 A.r01 A.r02 B.r02 B.r12 B.r22,
   dot3 A.r10 A.r11 A.r12 B.r00 B.r10 B.r20,
   dot3 A.r10 A.r11 A.r12 B.r01 B.r11 B.r21,
   dot3 A.r10 A.r11 A.r12 B.r02 B.r12 B.r22,
   dot3 A.r20 A.r21 A.r22 B.r00 B.r10 B.r20,
   dot3 A.r20 A.r21 A.r22 B.r01 B.r11 B.r21,
   dot3 A.r20 A.r21 A.r22 B.r02 B.r12 B.r22⟩

def mVec (A : Mat3) (v : Vec3) : Vec3 :=
  ⟨dot3 A.r00 A.r01 A.r02 v.x v.y v.z,
   dot3 A.r10 A.r11 A.r12 v.x v.y v.z,
   dot3 A.r20 A.r21 A.r22 v.x v.y v.z⟩

def vDot (u v : Vec3) : Int := u.x * v.x + u.y * v.y + u.z * v.z

def comm (A B : Mat3) : Mat3 := mSub (mMul A B) (mMul B A)

/-- Standard real skew-symmetric basis generators of so(3). -/
def Lx : Mat3 := ⟨0, 0, 0,  0, 0, -1,  0, 1, 0⟩
def Ly : Mat3 := ⟨0, 0, 1,  0, 0,  0, -1, 0, 0⟩
def Lz : Mat3 := ⟨0, -1, 0, 1, 0,  0,  0, 0, 0⟩

/-!
  Part 41A — Skew-Symmetry & Tracelessness
-/

theorem so3_skew_symmetric :
    mTrans Lx = mNeg Lx ∧ mTrans Ly = mNeg Ly ∧ mTrans Lz = mNeg Lz := by
  decide

theorem so3_traceless :
    mTrace Lx = 0 ∧ mTrace Ly = 0 ∧ mTrace Lz = 0 := by
  decide

/-!
  Part 41B — Lie Algebra Commutators, Jacobi Identity & Spin-1 Casimir
-/

theorem so3_comm_xy : comm Lx Ly = Lz := by decide
theorem so3_comm_yz : comm Ly Lz = Lx := by decide
theorem so3_comm_zx : comm Lz Lx = Ly := by decide

theorem so3_jacobi_xyz :
    mAdd (mAdd (comm Lx (comm Ly Lz)) (comm Ly (comm Lz Lx)))
         (comm Lz (comm Lx Ly)) = mZero := by
  decide

/-- Real Casimir L_x^2 + L_y^2 + L_z^2 = -2 I_3 (so Hermitian J^2 = -L^2 = 2 I_3 = j(j+1) I_3 for j = 1). -/
theorem so3_casimir_spin_one :
    mAdd (mAdd (mMul Lx Lx) (mMul Ly Ly)) (mMul Lz Lz) = mScale (-2) mId := by
  decide

/-!
  Part 41C — Infinitesimal Norm Conservation v · (L_k v) = 0
-/

theorem so3_norm_preserved_x (v : Vec3) : vDot v (mVec Lx v) = 0 := by
  simp only [vDot, mVec, dot3, Lx, Int.zero_mul, Int.one_mul, Int.neg_mul, Int.mul_neg, Int.add_zero, Int.zero_add]
  have h : v.y * v.z = v.z * v.y := Int.mul_comm _ _
  omega

theorem so3_norm_preserved_y (v : Vec3) : vDot v (mVec Ly v) = 0 := by
  simp only [vDot, mVec, dot3, Ly, Int.zero_mul, Int.one_mul, Int.neg_mul, Int.mul_neg, Int.add_zero, Int.zero_add]
  have h : v.x * v.z = v.z * v.x := Int.mul_comm _ _
  omega

theorem so3_norm_preserved_z (v : Vec3) : vDot v (mVec Lz v) = 0 := by
  simp only [vDot, mVec, dot3, Lz, Int.zero_mul, Int.one_mul, Int.neg_mul, Int.mul_neg, Int.add_zero, Int.zero_add]
  have h : v.x * v.y = v.y * v.x := Int.mul_comm _ _
  omega

/-!
  Axiom Firewall Audit Commands
-/
#print axioms so3_skew_symmetric
#print axioms so3_traceless
#print axioms so3_comm_xy
#print axioms so3_comm_yz
#print axioms so3_comm_zx
#print axioms so3_jacobi_xyz
#print axioms so3_casimir_spin_one
#print axioms so3_norm_preserved_x
#print axioms so3_norm_preserved_y
#print axioms so3_norm_preserved_z

end ProjectBarbarosa.Module41
