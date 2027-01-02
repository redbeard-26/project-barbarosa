/-
Round 35–36 exact controls. A chosen infinitesimal rotation and a
Schwarzschild-coordinate lapse identity do not derive the dynamics.
-/
namespace ProjectBarbarosa.Round35Round36Controls

def sqNorm (x y z : Int) : Int := x*x+y*y+z*z
-- One forward Euler step for rotation around z, v=(1,0,0),
-- Lv=(0,1,0), yields orthogonality but increases norm.
theorem explicit_rotation_step_increases_norm :
    (1 : Int)*0 + 0*1 + 0*0 = 0 ∧
    sqNorm 1 1 0 = 2 ∧ sqNorm 1 0 0 = 1 := by decide

-- For opposite-sign denominators cross multiplication reverses order.
-- r_s=1, r1=-1, r2=2 gives ratios 2 and 1/2.
theorem lapse_cross_product_requires_positive_product :
    ((-1 : Int)-1)*2 < (2-1)*(-1) ∧ 2*2 > 1 := by decide

-- Ingoing Eddington–Finkelstein radial-time block in units c=1:
-- [[f,-1],[-1,0]], determinant -1 independent of the lapse,
-- including the horizon f=0.
theorem regular_metric_block_det (f : Int) :
    f*0 - (-1 : Int)*(-1) = -1 := by simp

-- Interior and exterior examples have the same negative determinant.
-- Numerator sign is not a change in Lorentzian inertia.
theorem regular_block_both_sides :
    ((-1 : Int)*0 - (-1)*(-1) = -1) ∧
    (1*0 - (-1 : Int)*(-1) = -1) := by decide

#print axioms explicit_rotation_step_increases_norm
#print axioms lapse_cross_product_requires_positive_product
#print axioms regular_metric_block_det
#print axioms regular_block_both_sides
end ProjectBarbarosa.Round35Round36Controls
