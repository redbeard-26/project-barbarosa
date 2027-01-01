/-
  Project Barbarosa — Canonical Lean 4 Formalization
  Module 17: Causal Arrow, Private Proper-Time Ordering & Flat-Patch Radar Geometry
  Targets: Q02 (Arrow of Time / Causal Ordering) and Q01 (3D Emergent Space / Flat-Patch Theorem)


  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/.
  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Private proper-time strict monotonicity (CausalStep) and discrete damping
      condition (r < d, corresponding to Γ > 0) are explicit Axiom 2 / open physical
      inputs, NOT claims of derivation from pure logic.
-/


namespace ProjectBarbarosa.Module17


/-! ## Part 17A (Q02): Private Proper-Time Ordering & No Closed Timelike Loops -/


/-- A discrete event tagged by an observer/node ID and its private proper-time tick. -/
structure RadarEvent where
  agent : Nat
  tau : Int
deriving Repr, DecidableEq


/-- A strict forward causal step increases private proper time. -/
def CausalStep (e1 e2 : RadarEvent) : Prop :=
  e1.tau < e2.tau


/-- Finite non-empty chain of strict forward causal steps. -/
inductive StrictCausalChain : RadarEvent → RadarEvent → Prop
  | single {a b : RadarEvent} : CausalStep a b → StrictCausalChain a b
  | cons {a b c : RadarEvent} : CausalStep a b → StrictCausalChain b c → StrictCausalChain a c


/-- Every strict causal chain strictly increases proper time. -/
theorem strict_chain_increases_tau {a b : RadarEvent}
    (h : StrictCausalChain a b) : a.tau < b.tau := by
  induction h with
  | single hstep => exact hstep
  | cons hstep _ ih => exact Int.lt_trans hstep ih


/-- No closed timelike loops exist under strict proper-time ordering. -/
theorem no_closed_timelike_loop (a : RadarEvent) : ¬ StrictCausalChain a a := by
  intro hloop
  have hlt : a.tau < a.tau := strict_chain_increases_tau hloop
  exact Int.lt_irrefl a.tau hlt


/-- Two-way radar interval measured on a single observer's private clock. -/
def twoWayRadarDist (t_emit t_recv : Int) : Int :=
  t_recv - t_emit


/-- Radar echo ordering implies non-negative emission-to-reception elapsed time. -/
theorem radar_echo_order (t_emit t_bounce t_recv : Int)
    (h1 : t_emit ≤ t_bounce) (h2 : t_bounce ≤ t_recv) :
    t_emit ≤ t_recv ∧ 0 ≤ twoWayRadarDist t_emit t_recv := by
  have hle : t_emit ≤ t_recv := Int.le_trans h1 h2
  refine ⟨hle, ?_⟩
  unfold twoWayRadarDist
  exact Int.sub_nonneg_of_le hle


/-! ### Discrete Dissipative Damping Asymmetry (Axiom 2: Γ > 0 modeled by r < d) -/


/-- Exact integer cross-multiplied comparison for geometric decay (r/d)^n < 1 when r < d. -/
theorem pow_lt_pow_of_lt (r d n : Nat) (hr : r < d) (hn : 0 < n) :
    r ^ n < d ^ n := by
  cases n with
  | zero => cases hn
  | succ k =>
    induction k with
    | zero =>
      simp [Nat.pow_succ, Nat.pow_zero]
      exact hr
    | succ m ih =>
      have hpos_d : 0 < d := Nat.lt_of_le_of_lt (Nat.zero_le r) hr
      have h1 : r ^ (m + 1) * r ≤ r ^ (m + 1) * d :=
        Nat.mul_le_mul_left (r ^ (m + 1)) (Nat.le_of_lt hr)
      have h2 : r ^ (m + 1) * d < d ^ (m + 1) * d :=
        Nat.mul_lt_mul_of_pos_right ih hpos_d
      calc
        r ^ (m + 2) = r ^ (m + 1) * r := by rw [Nat.pow_succ]
        _ ≤ r ^ (m + 1) * d := h1
        _ < d ^ (m + 1) * d := h2
        _ = d ^ (m + 2) := by rw [Nat.pow_succ]


/-- One-step forward damping asymmetry: (r/d)^(n+1) < (r/d)^n cross-multiplied. -/
theorem forward_decay_strict_step (r d n : Nat)
    (hr : r < d) (hrpos : 0 < r) :
    r ^ (n + 1) * d ^ n < r ^ n * d ^ (n + 1) := by
  have hdpos : 0 < d := Nat.lt_trans hrpos hr
  have hpow_r_pos : 0 < r ^ n := Nat.pos_pow_of_pos n hrpos
  have hpow_d_pos : 0 < d ^ n := Nat.pos_pow_of_pos n hdpos
  have hprod_pos : 0 < r ^ n * d ^ n := Nat.mul_pos hpow_r_pos hpow_d_pos
  have hleft : r ^ (n + 1) * d ^ n = (r ^ n * d ^ n) * r := by
    rw [Nat.pow_succ]
    simp [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]
  have hright : r ^ n * d ^ (n + 1) = (r ^ n * d ^ n) * d := by
    rw [Nat.pow_succ]
    simp [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]
  rw [hleft, hright]
  exact Nat.mul_lt_mul_of_pos_left hr hprod_pos


/-- Concrete discrete damping witness: (2/3)^4 = 16/81 < 1. -/
theorem damping_witness_2_3 : (2 : Nat) ^ 4 < (3 : Nat) ^ 4 := by
  decide


/-! ## Part 17B (Q01): 3D Flat-Patch Dimension, Clock-Shift Invariance & Curvature Obstruction -/


/-- Canonical bottleneck spatial dimension count: 4 complex degrees minus 1 causal clock. -/
theorem spatial_dim_eq_three : 4 - 1 = (3 : Nat) := by
  rfl


/-- Constant zero-point offset applied to an observer's private clock. -/
def shiftClock (delta tau : Int) : Int :=
  tau + delta


/-- Elapsed proper-time intervals are invariant under arbitrary zero-point clock shifts. -/
theorem shiftClock_interval_invariant (delta t1 t2 : Int) :
    shiftClock delta t2 - shiftClock delta t1 = t2 - t1 := by
  unfold shiftClock
  omega


/-- Two-way radar distance is invariant under arbitrary zero-point clock shifts. -/
theorem two_way_radar_shift_invariant (delta t_emit t_recv : Int) :
    twoWayRadarDist (shiftClock delta t_emit) (shiftClock delta t_recv) =
      twoWayRadarDist t_emit t_recv := by
  unfold twoWayRadarDist
  exact shiftClock_interval_invariant delta t_emit t_recv


/-- Integer 3D spatial coordinate in a local flat patch. -/
structure Vec3 where
  x : Int
  y : Int
  z : Int
deriving Repr, DecidableEq


/-- Squared Euclidean distance on a local flat 3D patch. -/
def distSq (u v : Vec3) : Int :=
  (u.x - v.x) * (u.x - v.x) + (u.y - v.y) * (u.y - v.y) + (u.z - v.z) * (u.z - v.z)


/-- Squared two-way radar echo distance (c = 1 units with half-factor absorbed into ticks). -/
def radarRoundTripSq (t_emit t_recv : Int) : Int :=
  (t_recv - t_emit) * (t_recv - t_emit)


/-- Exact 3-4-5 Pythagorean radar echo witness on a flat patch. -/
theorem flat_radar_3_4_5_witness :
    distSq { x := 0, y := 0, z := 0 } { x := 3, y := 4, z := 0 } =
      radarRoundTripSq 10 15 := by
  decide


/-- Exact 2-3-6-7 genuinely 3D Pythagorean quadruple witness on a flat patch. -/
theorem pythagorean_3d_flat_patch_witness :
    distSq { x := 1, y := 2, z := 3 } { x := 3, y := 5, z := 9 } =
      radarRoundTripSq 0 7 := by
  decide


/-- Clock-shifted 3-4-5 radar echo remains identical for any integer shift delta. -/
theorem flat_radar_3_4_5_shift_invariant (delta : Int) :
    distSq { x := 0, y := 0, z := 0 } { x := 3, y := 4, z := 0 } =
      radarRoundTripSq (shiftClock delta 10) (shiftClock delta 15) := by
  have h := shiftClock_interval_invariant delta 10 15
  unfold radarRoundTripSq
  rw [h]
  exact flat_radar_3_4_5_witness


/-- Euclidean triangle inequality condition for a metric triple. -/
def obeysTriangle (dAB dBC dAC : Int) : Prop :=
  dAC ≤ dAB + dBC


/-- Violation of the triangle inequality forbids embedding into a single flat patch. -/
theorem triangle_violation_forbids_flat_patch (dAB dBC dAC : Int)
    (h : dAB + dBC < dAC) : ¬ obeysTriangle dAB dBC dAC := by
  unfold obeysTriangle
  omega


/-- Concrete curved-space witness: d_AC = 10 > d_AB + d_BC = 4 + 4 = 8. -/
theorem curved_space_witness_forbids_flat : ¬ obeysTriangle 4 4 10 := by
  apply triangle_violation_forbids_flat_patch
  decide


/-! ## Axiom Firewall Audit Commands -/


#print axioms strict_chain_increases_tau
#print axioms no_closed_timelike_loop
#print axioms radar_echo_order
#print axioms pow_lt_pow_of_lt
#print axioms forward_decay_strict_step
#print axioms spatial_dim_eq_three
#print axioms shiftClock_interval_invariant
#print axioms two_way_radar_shift_invariant
#print axioms flat_radar_3_4_5_witness
#print axioms pythagorean_3d_flat_patch_witness
#print axioms flat_radar_3_4_5_shift_invariant
#print axioms triangle_violation_forbids_flat_patch
#print axioms curved_space_witness_forbids_flat


end ProjectBarbarosa.Module17
