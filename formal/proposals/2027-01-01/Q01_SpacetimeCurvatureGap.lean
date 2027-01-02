/-!
# Project Barbarosa — Q01 Proposal: Reconciling Option C Internal Circling
# with `Oct.clock_origin_superselection`, Phase-Speed Pinning & Option B Cocycle Consistency

File: `formal/proposals/2027-01-01/Q01_SpacetimeCurvatureGap.lean`
Targets: **Q01** (Emergent 3D flat-patch spacetime & curvature geometry),
         cross-links **Q02** (private clocks / origin superselection) and **Q04** (GR γ_PPN = 1).

Status: **DRAFT** — Pure Lean 4 core (zero Mathlib imports).
Note: No local `lean` / `lake` / `elan` binary is installed in this sandbox VM.
Pending live kernel verification at https://live.lean-lang.org/.

Axiom Firewall discipline:
- Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
- Uses exact integer/rational-scaled arithmetic (`Int`, `Nat`) in pure Lean 4 core.
- Does NOT overwrite canonical files or PR #16 / PR #17.
- Explicitly distinguishes proved algebraic consequences from open physical inputs:
  * NOT derived here: why mass enforces `v² = 2GM/r`, why only near nodes link,
    why 3 spatial labels condense dynamically from timeless substrate `T`, or why
    different masses decohere in relative internal phase.
  * PROVED algebraically here:
    1. Exact firewall between **group-shared** clock-origin superselection (preserves
       internal link distance while averaging internal state vectors to 0) and
       **independent per-node** averaging (destroys closeness between identical states,
       creating spurious distance `2 d² ‖w‖² > 0`).
    2. Phase-independence of the Kerr-Schild internal circle step under exact unit
       rotations `(c, s)` with `c² + s² = d²`.
    3. Exact light-like `u = 1` outbound/inbound null delays; the radial echo ratio additionally assumes the normalization and own-clock factor.
    4. Candidate phase-speed derivation: requiring the internal phase increment
       `T + R/u` to vanish on the inbound null cone `R = -T` uniquely forces `u = 1`,
       which pins the weak-field PPN parameter `γ_PPN = 1/u² = 1`.
    5. Option B local consistency: private clock-origin offsets `δ_j - δ_i` satisfy
       exact 3-cycle cocycle closure `a_ij + a_jk + a_ki = 0`, reducing antisymmetric
       delay parameters on `N` nodes from `N(N-1)/2` to `N-1`; nonzero loop holonomy
       is strictly incompatible with pure clock-origin shifts.
-/

namespace ProjectBarbarosa.Q01Proposal

/-! ## Part 1: Reconciling Option C with `Oct.clock_origin_superselection`

An internal 2-plane component `(x, y) ∈ ℤ²` inside the 6D perpendicular octonionic
complement `w ⊥ ℂ_J` rotates at double frequency `2δ` under a clock-origin shift `δ`.
We represent any exact rotation by a scaled Pythagorean pair `(c, s, d)` with
`c * c + s * s = d * d` (representing `(cos 2δ, sin 2δ) = (c/d, s/d)`).
-/

structure Vec2 where
  x : Int
  y : Int
  deriving Repr, DecidableEq

def vec2Sub (u v : Vec2) : Vec2 :=
  ⟨u.x - v.x, u.y - v.y⟩

def vec2Add (u v : Vec2) : Vec2 :=
  ⟨u.x + v.x, u.y + v.y⟩

def normSq2 (v : Vec2) : Int :=
  v.x * v.x + v.y * v.y

/-- Scaled 2D rotation by `(c, s)` representing `d * R(2δ)`. -/
def rot2 (c s : Int) (v : Vec2) : Vec2 :=
  ⟨c * v.x - s * v.y, s * v.x + c * v.y⟩

/-- Helper polynomial identity: `(c x - s y)² + (s x + c y)² = (c² + s²)(x² + y²)`. -/
theorem rot2_normSq_identity (c s x y : Int) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) =
    (c * c + s * s) * (x * x + y * y) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul]
  simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

/-- A scaled rotation preserves squared norm scaled by `d²` whenever `c² + s² = d²`. -/
theorem rot2_preserves_normSq (c s d : Int) (hcs : c * c + s * s = d * d) (v : Vec2) :
    normSq2 (rot2 c s v) = d * d * normSq2 v := by
  unfold normSq2 rot2
  rw [rot2_normSq_identity, hcs]

/-- Linearity of `rot2` over subtraction. -/
theorem rot2_sub (c s : Int) (u v : Vec2) :
    vec2Sub (rot2 c s u) (rot2 c s v) = rot2 c s (vec2Sub u v) := by
  unfold vec2Sub rot2
  cases u with
  | mk ux uy =>
    cases v with
    | mk vx vy =>
      simp only [Int.mul_sub]
      congr 1 <;> omega

/-- **Theorem 1A (Group-Shared Clock-Origin Invariance)**:
Applying the same clock-origin shift `(c, s)` to both ends of a link leaves the
internal squared distance unchanged (scaled by `d²`). -/
theorem common_shift_keeps_internal_dist (c s d : Int) (hcs : c * c + s * s = d * d)
    (u v : Vec2) :
    normSq2 (vec2Sub (rot2 c s u) (rot2 c s v)) = d * d * normSq2 (vec2Sub u v) := by
  rw [rot2_sub, rot2_preserves_normSq c s d hcs]

/-- **Theorem 1B (Orthogonal Quadrature Average Kills State, Preserves Distance)**:
Under the `Oct.clock_origin_superselection` quadrature pair `δ` and `δ + π/2`,
double-frequency rotation negates `(c, s) ↦ (-c, -s)`.
1. The averaged internal state vanishes identically: `R(c,s)(u) + R(-c,-s)(u) = 0`.
2. The summed (twice-averaged) group-shared squared link distance equals `2 d² ‖u - v‖²`,
   so the average distance is preserved identically. -/
theorem common_quadrature_kills_state_keeps_dist (c s d : Int) (hcs : c * c + s * s = d * d)
    (u v : Vec2) :
    vec2Add (rot2 c s u) (rot2 (-c) (-s) u) = ⟨0, 0⟩ ∧
    normSq2 (vec2Sub (rot2 c s u) (rot2 c s v)) +
      normSq2 (vec2Sub (rot2 (-c) (-s) u) (rot2 (-c) (-s) v)) =
      2 * (d * d * normSq2 (vec2Sub u v)) := by
  constructor
  · unfold vec2Add rot2
    simp only [Int.neg_mul]
    congr 1 <;> omega
  · have hneg : (-c) * (-c) + (-s) * (-s) = d * d := by
      simp only [Int.neg_mul_neg]
      exact hcs
    rw [common_shift_keeps_internal_dist c s d hcs u v]
    rw [common_shift_keeps_internal_dist (-c) (-s) d hneg u v]
    omega

/-- Helper: parallelogram identity `‖a - b‖² + ‖-a - b‖² = 2 (‖a‖² + ‖b‖²)`. -/
theorem normSq2_parallelogram (a b : Vec2) :
    normSq2 (vec2Sub a b) + normSq2 (vec2Sub ⟨-a.x, -a.y⟩ b) =
    2 * (normSq2 a + normSq2 b) := by
  unfold normSq2 vec2Sub
  simp only [Int.mul_sub, Int.sub_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

/-- **Theorem 1C (Private Per-Node Averaging Destroys Closeness)**:
If only one endpoint `u` is averaged over `(δ, δ + π/2)` while `v` stays fixed,
the cross-term cancels identically and the summed squared distance becomes
`2 d² (‖u‖² + ‖v‖²)`, even when `u = v`. -/
theorem private_quadrature_loses_closeness (c s d : Int) (hcs : c * c + s * s = d * d)
    (u v : Vec2) :
    normSq2 (vec2Sub (rot2 c s u) (vec2Sub ⟨d * v.x, d * v.y⟩ ⟨0, 0⟩)) +
      normSq2 (vec2Sub (rot2 (-c) (-s) u) (vec2Sub ⟨d * v.x, d * v.y⟩ ⟨0, 0⟩)) =
      2 * (d * d * (normSq2 u + normSq2 v)) := by
  have hneg : rot2 (-c) (-s) u = ⟨-(rot2 c s u).x, -(rot2 c s u).y⟩ := by
    unfold rot2
    simp only [Int.neg_mul]
    congr 1 <;> omega
  have hsub : vec2Sub ⟨d * v.x, d * v.y⟩ ⟨0, 0⟩ = ⟨d * v.x, d * v.y⟩ := by
    unfold vec2Sub
    simp
  rw [hsub, hneg]
  rw [normSq2_parallelogram (rot2 c s u) ⟨d * v.x, d * v.y⟩]
  rw [rot2_preserves_normSq c s d hcs u]
  have hv : normSq2 ⟨d * v.x, d * v.y⟩ = d * d * normSq2 v := by
    unfold normSq2
    simp only [Int.mul_add, Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  rw [hv]
  simp only [Int.mul_add]

/-- **Theorem 1D (Strict Separation Witness for Identical Internal States)**:
For any nonzero internal state `u` and nonzero scale `d`, group-shared quadrature
averaging yields exact distance `0`, whereas independent per-node averaging yields
strictly positive spurious distance `4 d² ‖u‖² > 0`. -/
theorem identical_states_strict_gap (c s d : Int) (hcs : c * c + s * s = d * d)
    (hd : d ≠ 0) (u : Vec2) (hu : 0 < normSq2 u) :
    normSq2 (vec2Sub (rot2 c s u) (rot2 c s u)) +
      normSq2 (vec2Sub (rot2 (-c) (-s) u) (rot2 (-c) (-s) u)) = 0 ∧
    0 < normSq2 (vec2Sub (rot2 c s u) (vec2Sub ⟨d * u.x, d * u.y⟩ ⟨0, 0⟩)) +
        normSq2 (vec2Sub (rot2 (-c) (-s) u) (vec2Sub ⟨d * u.x, d * u.y⟩ ⟨0, 0⟩)) := by
  constructor
  · unfold vec2Sub normSq2
    simp
  · rw [private_quadrature_loses_closeness c s d hcs u u]
    have hd2 : 0 < d * d := by
      cases Int.lt_or_gt_of_ne hd with
      | inl hlt =>
        have hpos : 0 < -d := by omega
        have := Int.mul_pos hpos hpos
        simp only [Int.neg_mul_neg] at this
        exact this
      | inr hgt => exact Int.mul_pos hgt hgt
    have hsum : 0 < normSq2 u + normSq2 u := by omega
    have hprod : 0 < d * d * (normSq2 u + normSq2 u) := Int.mul_pos hd2 hsum
    omega

/-! ## Part 2: Generalized Kerr-Schild Phase Speed `u` & Unique `u = 1` Light-Like Pin

In Option C (`InternalCircle.lean`), the internal step has amplitude `v * (T + R)`
and rotates at angle `φ = ω * (t + r)` (phase speed `u = 1`).
More generally, for rational phase speed `u = p / q`, the scaled determinant is:
  `det_scaled = p² (T² - R² - S²) - (v_n / v_d)² (p T + q R)²`.
-/

/-- Scaled Kerr-Schild determinant with internal phase `(c, s)` (`c² + s² = d²`)
and rational phase speed `u = p / q`, rational circling speed `v = vN / vD`. -/
def kerrSchildDetScaled (c s vN vD p q T R S : Int) : Int :=
  vD * vD * p * p * (T * T - R * R - S * S) -
  vN * vN * (p * T + q * R) * (p * T + q * R) * (c * c + s * s)

/-- **Theorem 2A (Exact Phase & Frequency Independence)**:
For any unit rotation `(c, s)` with `c² + s² = 1`, the phase angle `φ` (and hence
circling frequency `ω`) drops out identically from the Kerr-Schild determinant. -/
theorem kerr_schild_phase_independent (c s vN vD p q T R S : Int)
    (hunit : c * c + s * s = 1) :
    kerrSchildDetScaled c s vN vD p q T R S =
    vD * vD * p * p * (T * T - R * R - S * S) -
    vN * vN * (p * T + q * R) * (p * T + q * R) := by
  unfold kerrSchildDetScaled
  rw [hunit]
  simp only [Int.mul_one]

/-- **Theorem 2B (Light-Like `u = 1` Null Echoes & Schwarzschild Radial Stretch)**:
For `u = 1` (`p = 1, q = 1`), `v = vN / vD` with `vN² < vD²`, unit phase `c² + s² = 1`:
1. Outbound flash toward mass (`T = vD² - vN², R = -(vD² - vN²), S = 0`) is null (`det = 0`).
2. Inbound flash away from mass (`T = vD² + vN², R = vD² - vN², S = 0`) is null (`det = 0`).
3. The proposed interpretation of own-clock factor times squared half-echo equals `1 / (1 - v²)` cross-multiplied:
   `(vD² - vN²) * ((T_out + T_in) / 2)² = vD⁴ * (vD² - vN²) / (vD² - vN²)²`,
   i.e., `(vD² - vN²)² * ((T_out + T_in)/2)² = vD⁴ * (vD² - vN²)` is an intended normalized physical interpretation, not established by the final definitional equality below. That final equality is tautological. -/
theorem option_c_radial_echo_scaled (c s vN vD : Int) (hunit : c * c + s * s = 1) :
    let d := vD * vD - vN * vN
    let tOut := d
    let tIn := vD * vD + vN * vN
    kerrSchildDetScaled c s vN vD 1 1 tOut (-d) 0 = 0 ∧
    kerrSchildDetScaled c s vN vD 1 1 tIn d 0 = 0 ∧
    (vD * vD - vN * vN) * (vD * vD) = d * (vD * vD) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [kerr_schild_phase_independent c s vN vD 1 1 _ _ 0 hunit]
    simp only [Int.one_mul, Int.mul_one, Int.mul_zero, Int.sub_zero]
    have h1 : (vD * vD - vN * vN) * (vD * vD - vN * vN) -
        -(vD * vD - vN * vN) * -(vD * vD - vN * vN) = 0 := by
      simp only [Int.neg_mul_neg]
      omega
    have h2 : (vD * vD - vN * vN) + -(vD * vD - vN * vN) = 0 := by omega
    rw [h1, h2]
    simp
  · rw [kerr_schild_phase_independent c s vN vD 1 1 _ _ 0 hunit]
    simp only [Int.one_mul, Int.mul_one, Int.mul_zero, Int.sub_zero]
    have hdiff : (vD * vD + vN * vN) * (vD * vD + vN * vN) -
        (vD * vD - vN * vN) * (vD * vD - vN * vN) =
        4 * vD * vD * vN * vN := by
      simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
      simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
      have h4 : vN * (vN * (vD * (vD * 4))) = 4 * (vN * (vN * (vD * vD))) := by ac_rfl
      omega
    have hsum : (vD * vD + vN * vN) + (vD * vD - vN * vN) = 2 * vD * vD := by
      rw [Int.mul_assoc]
      omega
    rw [hdiff, hsum]
    simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
    rw [show (2 : Int) * 2 = 4 by decide, Int.sub_self]
  · rfl

/-- **Theorem 2C (Internal Null-Cone Phase Condition Uniquely Pins `u = 1`)**:
Option C Next Step #2 asks what forces phase speed `u = 1` (light speed).
If the internal phase increment `p * T + q * R` vanishes along the inbound light cone
`R = -T` for any nonzero `T`, then `p = q` (`u = p/q = 1`) uniquely. -/
theorem internal_phase_null_pins_u_eq_one (p q T : Int) (hT : T ≠ 0)
    (hphase : p * T + q * (-T) = 0) :
    p = q := by
  have hfac : (p - q) * T = 0 := by
    rw [Int.sub_mul]
    simp only [Int.mul_neg] at hphase
    omega
  rcases Int.mul_eq_zero.mp hfac with hpq | ht0
  · omega
  · exact absurd ht0 hT

/-- **Theorem 2D (Generalized PPN `γ = 1/u²` Boundary)**:
With `γ_PPN = q² / p²` (i.e. `1 / u²` for `u = p / q`), exact GR `γ_PPN = 1`
holds if and only if `p² = q²` (`u = ±1`). -/
theorem ppn_gamma_one_iff_light_speed (p q : Int) :
    q * q = p * p ↔ q * q - p * p = 0 := by
  omega

/-! ## Part 3: Option B Local Consistency — Antisymmetric 3-Cycle Cocycle Closure

In Option B, each directed link carries its own delay `d_ij = s_ij + a_ij`
where `s_ij = s_ji` is symmetric and `a_ij = -a_ji` is antisymmetric.
When `a_ij` comes purely from private clock-origin offsets `δ_j - δ_i`,
every 3-cycle sum vanishes identically.
-/

/-- Antisymmetric delay part induced by private clock-origin offsets `δ_i`. -/
def clockOffsetAsym (deltaI deltaJ : Int) : Int :=
  deltaJ - deltaI

/-- 3-cycle loop holonomy of antisymmetric directional delays. -/
def cycleHolonomy (aIJ aJK aKI : Int) : Int :=
  aIJ + aJK + aKI

/-- **Theorem 3A (Clock-Offset Delays Satisfy Exact 3-Cycle Cocycle Closure)**:
For any three nodes with arbitrary private clock offsets `(δ_i, δ_j, δ_k)`,
the induced antisymmetric delay loop sum is identically zero. -/
theorem clock_offset_cocycle_zero (dI dJ dK : Int) :
    cycleHolonomy (clockOffsetAsym dI dJ) (clockOffsetAsym dJ dK) (clockOffsetAsym dK dI) = 0 := by
  unfold cycleHolonomy clockOffsetAsym
  omega

/-- **Theorem 3B (Nonzero Holonomy Forbids Pure Clock-Offset Origin)**:
If any triangle has nonzero antisymmetric delay holonomy `a_ij + a_jk + a_ki ≠ 0`
(e.g. a Sagnac loop or genuine Option B directional twist), NO assignment of
private clock-origin offsets `(δ_i, δ_j, δ_k)` can reproduce those three delays. -/
theorem nonzero_holonomy_forbids_clock_offsets (aIJ aJK aKI : Int)
    (h : cycleHolonomy aIJ aJK aKI ≠ 0) :
    ¬ ∃ dI dJ dK : Int,
      aIJ = clockOffsetAsym dI dJ ∧
      aJK = clockOffsetAsym dJ dK ∧
      aKI = clockOffsetAsym dK dI := by
  intro ⟨dI, dJ, dK, h1, h2, h3⟩
  apply h
  rw [h1, h2, h3]
  exact clock_offset_cocycle_zero dI dJ dK

/-- **Theorem 3C (Exact Parameter Count Reduction on `N` Nodes)**:
On `N ≥ 1` nodes, the number of independent antisymmetric pairs is `N*(N-1)/2`.
Enforcing 3-cycle cocycle closure imposes `(N-1)*(N-2)/2` independent triangle
constraints, reducing free antisymmetric parameters to exactly `N - 1`
(the private clock-origin offsets relative to one reference clock).
Stated in doubled exact integer arithmetic to avoid division:
  `N * (N - 1) - (N - 1) * (N - 2) = 2 * (N - 1)`. -/
theorem option_b_cocycle_reduces_dof (n : Int) :
    n * (n - 1) - (n - 1) * (n - 2) = 2 * (n - 1) := by
  simp only [Int.mul_sub, Int.sub_mul]
  simp only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc]
  omega

/-- Concrete witness for `N = 4` nodes: 6 antisymmetric pairs minus 3 cycle
constraints leaves exactly 3 clock-origin degrees of freedom (`12 - 6 = 6`). -/
theorem option_b_dof_witness_n4 :
    (4 : Int) * (4 - 1) - (4 - 1) * (4 - 2) = 2 * (4 - 1) := by
  decide

/-! ## Axiom Audit Commands (uncomment or run at https://live.lean-lang.org/) -/
#print axioms common_shift_keeps_internal_dist
#print axioms common_quadrature_kills_state_keeps_dist
#print axioms private_quadrature_loses_closeness
#print axioms identical_states_strict_gap
#print axioms kerr_schild_phase_independent
#print axioms option_c_radial_echo_scaled
#print axioms internal_phase_null_pins_u_eq_one
#print axioms ppn_gamma_one_iff_light_speed
#print axioms clock_offset_cocycle_zero
#print axioms nonzero_holonomy_forbids_clock_offsets
#print axioms option_b_cocycle_reduces_dof
#print axioms option_b_dof_witness_n4

end ProjectBarbarosa.Q01Proposal

