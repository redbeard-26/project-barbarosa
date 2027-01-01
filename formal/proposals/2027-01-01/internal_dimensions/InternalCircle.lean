import EmergentSpace
import CurvedStates

/-! Proposal, 2027-01-01. Outside the canonical model. Q01, Q02, Q04.
Option C: every node has one state, delays are plain differences of states, and only near nodes are
linked. The state is the canonical octonion block: one clock number, the three canonical numbers, and
the six internal numbers that `Oct.clock_origin_superselection` averages away. -/

noncomputable section

namespace InternalCircle

/-- Difference of two octonions. -/
def diff (x y : Oct) : Oct := ⟨x.a.sub y.a, x.b.sub y.b⟩

/-! ### The six internal numbers and the clock -/

/-- A clock shift does not change the length of an off-diagonal entry. -/
theorem shift_keeps_length (δ : ℝ) (x : Oct) :
    (Oct.clockConjugate δ x).normSq = x.normSq := by
  have h := Real.cos_sq_add_sin_sq (2 * δ)
  rw [Oct.clock_shift_decomposition]
  simp only [Oct.normSq, Oct.add, Oct.mul, Oct.expJ, Oct.projCJ, Oct.perpCJ, Quat.normSq, Quat.add,
    Quat.sub, Quat.mul, Quat.conj]
  linear_combination (x.a.j ^ 2 + x.a.k ^ 2 + x.b.r ^ 2 + x.b.i ^ 2 + x.b.j ^ 2 + x.b.k ^ 2) * h

/-- The same clock shift at both ends leaves the distance between two states unchanged. -/
theorem common_shift_keeps_distance (δ : ℝ) (x y : Oct) :
    (diff (Oct.clockConjugate δ x) (Oct.clockConjugate δ y)).normSq = (diff x y).normSq := by
  have e : diff (Oct.clockConjugate δ x) (Oct.clockConjugate δ y) =
      Oct.clockConjugate δ (diff x y) := by
    rw [Oct.clock_shift_decomposition, Oct.clock_shift_decomposition, Oct.clock_shift_decomposition]
    ext <;> simp only [diff, Oct.add, Oct.mul, Oct.expJ, Oct.projCJ, Oct.perpCJ, Quat.add,
      Quat.sub, Quat.mul, Quat.conj] <;> ring
  rw [e, shift_keeps_length]

/-- The canonical average over clock origins removes the six internal numbers from the state, but
the average of their squared size is unchanged. -/
theorem average_keeps_size (δ : ℝ) (x : Oct) :
    Oct.perpCJ (Oct.smul (1 / 2) (Oct.add (Oct.clockConjugate δ x)
      (Oct.clockConjugate (δ + Real.pi / 2) x))) = ⟨⟨0, 0, 0, 0⟩, ⟨0, 0, 0, 0⟩⟩ ∧
    ((Oct.clockConjugate δ x).normSq + (Oct.clockConjugate (δ + Real.pi / 2) x).normSq) / 2 =
      x.normSq := by
  refine ⟨by rw [Oct.clock_origin_superselection]; rfl, ?_⟩
  rw [shift_keeps_length, shift_keeps_length]; ring

/-- If only one end is averaged over clock origins, the internal parts add instead of subtracting,
so two equal internal parts no longer count as close. Linked nodes must share a clock origin. -/
theorem private_origins_lose_closeness (δ : ℝ) (x y : Oct) (hx : x = x.perpCJ) :
    ((diff (Oct.clockConjugate δ x) y).normSq +
      (diff (Oct.clockConjugate (δ + Real.pi / 2) x) y).normSq) / 2 = x.normSq + y.normSq := by
  have h := Real.cos_sq_add_sin_sq (2 * δ)
  have hc : Real.cos (2 * (δ + Real.pi / 2)) = -Real.cos (2 * δ) := by
    rw [show 2 * (δ + Real.pi / 2) = 2 * δ + Real.pi by ring, Real.cos_add_pi]
  have hs : Real.sin (2 * (δ + Real.pi / 2)) = -Real.sin (2 * δ) := by
    rw [show 2 * (δ + Real.pi / 2) = 2 * δ + Real.pi by ring, Real.sin_add_pi]
  rw [Oct.clock_shift_decomposition, Oct.clock_shift_decomposition, hx]
  simp only [diff, Oct.normSq, Oct.add, Oct.mul, Oct.expJ, Oct.projCJ, Oct.perpCJ, Quat.normSq,
    Quat.add, Quat.sub, Quat.mul, Quat.conj, hc, hs]
  linear_combination (x.a.j ^ 2 + x.a.k ^ 2 + x.b.r ^ 2 + x.b.i ^ 2 + x.b.j ^ 2 + x.b.k ^ 2) * h

/-- A running clock carries an internal number around a circle, at twice the clock angle. -/
theorem clock_runs_a_circle (δ ρ : ℝ) :
    Oct.clockConjugate δ ⟨⟨0, 0, ρ, 0⟩, ⟨0, 0, 0, 0⟩⟩ =
      ⟨⟨0, 0, ρ * Real.cos (2 * δ), ρ * Real.sin (2 * δ)⟩, ⟨0, 0, 0, 0⟩⟩ := by
  rw [Oct.clock_shift_decomposition]
  ext <;> simp [Oct.add, Oct.mul, Oct.expJ, Oct.projCJ, Oct.perpCJ, Quat.add, Quat.sub, Quat.mul,
    Quat.conj] <;> ring

/-! ### A circle whose phase moves with light -/

/-- Small step between neighbouring states: clock `T`, toward or away from the mass `R`, sideways
`S`, and the step `v (T + R)` along an internal circle at angle `φ`. -/
def step (v φ T R S : ℝ) : OctHerm2 :=
  ⟨T + R, T - R,
    ⟨⟨S, 0, -(v * (T + R) * Real.sin φ), v * (T + R) * Real.cos φ⟩, ⟨0, 0, 0, 0⟩⟩⟩

/-- The canonical determinant of the step. The angle drops out. -/
theorem step_det (v φ T R S : ℝ) :
    (step v φ T R S).det = T ^ 2 - R ^ 2 - S ^ 2 - v ^ 2 * (T + R) ^ 2 := by
  have h := Real.cos_sq_add_sin_sq φ
  simp only [OctHerm2.det, step, Oct.normSq, Quat.normSq]
  linear_combination (-(v ^ 2 * (T + R) ^ 2)) * h

/-- A node that stays put: the square of its own clock is `1 - v²` times the far clock's. -/
theorem own_clock (v φ T : ℝ) : (step v φ T 0 0).det = (1 - v ^ 2) * T ^ 2 := by
  rw [step_det]; ring

/-- Light to a neighbour closer to the mass takes `1`, and light back takes `(1+v²)/(1-v²)`. On the
node's own clock the squared half echo is `1/(1-v²)`: the GR value when `v² = 2GM/r`. -/
theorem radial_echo (v φ : ℝ) (hv : v ^ 2 < 1) :
    (step v φ 1 (-1) 0).det = 0 ∧ (step v φ ((1 + v ^ 2) / (1 - v ^ 2)) 1 0).det = 0 ∧
      (1 - v ^ 2) * ((1 + (1 + v ^ 2) / (1 - v ^ 2)) / 2) ^ 2 = 1 / (1 - v ^ 2) := by
  have h : (1 - v ^ 2) ≠ 0 := by linarith
  refine ⟨by rw [step_det]; ring, ?_, ?_⟩
  · rw [step_det]; field_simp; ring
  · field_simp; ring

/-- Sideways distance is unchanged: the squared half echo on the node's own clock is `S²`. -/
theorem sideways_echo (v φ S T₁ T₂ : ℝ) (h₁ : (step v φ T₁ 0 S).det = 0)
    (h₂ : (step v φ T₂ 0 S).det = 0) (p₁ : 0 ≤ T₁) (p₂ : 0 ≤ T₂) (hv : v ^ 2 < 1) :
    (1 - v ^ 2) * ((T₁ + T₂) / 2) ^ 2 = S ^ 2 := by
  rw [step_det] at h₁ h₂
  have e : T₁ = T₂ := by
    have : (1 - v ^ 2) * ((T₁ - T₂) * (T₁ + T₂)) = 0 := by linear_combination h₁ - h₂
    rcases mul_eq_zero.mp this with h | h
    · linarith
    · rcases mul_eq_zero.mp h with h | h <;> linarith
  subst e; linear_combination h₁

/-! ### One static extra dimension is not enough -/

/-- A three-dimensional sheet with one extra flat dimension bends by a symmetric matrix `a b c d e f`
(diagonal `a b c`, off-diagonal `d = xy`, `e = xz`, `f = yz`). Its curvatures are the two-by-two
minors. When the mixed ones vanish, the product of the three plane curvatures is a square. -/
theorem one_extra_product (a b c d e f : ℝ) (h₁ : a * f - d * e = 0) (h₂ : b * e - d * f = 0)
    (h₃ : c * d - e * f = 0) :
    (a * b - d ^ 2) * (a * c - e ^ 2) * (b * c - f ^ 2) =
      (a * b * c + 2 * d * e * f - a * f ^ 2 - b * e ^ 2 - c * d ^ 2) ^ 2 := by
  linear_combination ((b * c - f ^ 2) * (a * f - d * e) + 2 * (b * e - d * f) * (c * d - e * f)) * h₁ +
    (a * c - e ^ 2) * (b * e - d * f) * h₂ + (a * b - d ^ 2) * (c * d - e * f) * h₃

/-- Two equal masses seen at right angles need plane curvatures `-2k, k, k`. No sheet with one extra
dimension has them. -/
theorem two_masses_need_more (k : ℝ) (hk : 0 < k) :
    ¬ ∃ a b c d e f : ℝ, a * f - d * e = 0 ∧ b * e - d * f = 0 ∧ c * d - e * f = 0 ∧
      a * b - d ^ 2 = -2 * k ∧ a * c - e ^ 2 = k ∧ b * c - f ^ 2 = k := by
  rintro ⟨a, b, c, d, e, f, h₁, h₂, h₃, p, q, r⟩
  have h := one_extra_product a b c d e f h₁ h₂ h₃
  rw [p, q, r] at h
  have : 0 < k ^ 3 := by positivity
  nlinarith [sq_nonneg (a * b * c + 2 * d * e * f - a * f ^ 2 - b * e ^ 2 - c * d ^ 2)]

end InternalCircle

#print axioms InternalCircle.common_shift_keeps_distance
#print axioms InternalCircle.average_keeps_size
#print axioms InternalCircle.private_origins_lose_closeness
#print axioms InternalCircle.clock_runs_a_circle
#print axioms InternalCircle.step_det
#print axioms InternalCircle.own_clock
#print axioms InternalCircle.radial_echo
#print axioms InternalCircle.sideways_echo
#print axioms InternalCircle.two_masses_need_more
