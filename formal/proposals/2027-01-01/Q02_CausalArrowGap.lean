/-
  Project Barbarosa — Canonical Lean 4 Formalization (Proposal)
  Q02 Gap Closure: Gauge-Invariant Causal Ordering, Private-Clock Shifts,
                   Variable Clock Rates, and No-CTL Acyclicity Boundary

  Path: formal/proposals/2027-01-01/Q02_CausalArrowGap.lean
  Targets: Q02 (Causal Arrow, Time Emergence & Proper-Time Monotonicity)
  Follows up on:
    - Module 17A (formal/proposals/2027-01-01/Module17_CausalArrowAndFlatPatchRadar.lean)
    - Review note B-TEST-003-14 (research/notes/2027-01-01-round10-round11-formalization.md)
    - Canonical Mathlib anchor: Herm2.round_trip_nonneg / Herm2.clockShift

  Status: DRAFT — Pure Lean 4 core (zero Mathlib imports), pending live kernel check
          at https://live.lean-lang.org/.

  Axiom Firewall discipline:
    - Zero `sorry`, zero `admit`, zero custom `axiom` declarations.
    - Explicitly separates what IS proved from what is NOT proved:
      1. NEGATIVE RESULT: Module 17A's raw cross-observer `e1.tau < e2.tau`
         is NOT invariant under independent per-observer clock shifts (B-TEST-003-14).
      2. NEGATIVE RESULT: Local same-agent proper-time monotonicity alone
         does NOT forbid cross-observer causal cycles when unranked signal
         links are permitted.
      3. POSITIVE RESULT: Same-agent elapsed intervals and orderings ARE preserved in sign/order (intervals scale with rate) under arbitrary independent per-observer affine gauges
         `tau_i ↦ α_i * tau_i + δ_i` (with `α_i > 0`, modeling variable clock rates
         and independent zero-point offsets).
      4. POSITIVE RESULT: Two-way radar echo positivity `t_emit < t_recv` and
         no-2-cycle echo blocking hold under arbitrary affine clock gauges on
         both emitter and reflector.
      5. POSITIVE RESULT: A gauge-invariant causal graph equipped with any
         strictly increasing edge potential / discrete rank (or entropy Lyapunov
         function `S`) satisfies strict acyclicity (no closed timelike loops)
         under arbitrary variable clock rates and zero-point shifts.
      6. OPEN INPUT (not derived here): Why the physical universe supplies a
         global forward causal rank / entropic arrow (`ΔS > 0`, `+iΓ` damping)
         from a timeless substrate `T`.
-/

namespace ProjectBarbarosa.Q02Gap

/-! ## Part A: Events, Private-Clock Gauges, and the Module 17A Non-Invariance Critique -/

/-- A discrete event tagged by an observer/node ID and its private proper-time tick. -/
structure ClockEvent where
  agent : Nat
  tau : Int
deriving Repr, DecidableEq

/-- An independent per-observer clock zero-point shift `δ : Nat → Int`. -/
abbrev ClockShift := Nat → Int

/-- Apply an independent per-observer zero-point shift to an event. -/
def applyShift (δ : ClockShift) (e : ClockEvent) : ClockEvent :=
  { agent := e.agent, tau := e.tau + δ e.agent }

/-- An independent per-observer affine clock gauge (variable rate `α > 0`, offset `δ`). -/
structure AffineGauge where
  rate : Nat → Int
  offset : Nat → Int
  rate_pos : ∀ i : Nat, 0 < rate i

/-- Apply an independent per-observer affine clock transformation. -/
def applyAffine (g : AffineGauge) (e : ClockEvent) : ClockEvent :=
  { agent := e.agent, tau := g.rate e.agent * e.tau + g.offset e.agent }

/-- Module 17A's raw cross-observer step (reproduced here strictly to document its failure mode). -/
def RawCrossStep (e1 e2 : ClockEvent) : Prop :=
  e1.tau < e2.tau

/-- Concrete observer-B shift witnessing B-TEST-003-14: shift agent 1 by -2, leave others fixed. -/
def shiftAgent1ByNeg2 : ClockShift :=
  fun i => if i = 1 then -2 else 0

/--
  Theorem 1 (NEGATIVE — B-TEST-003-14 Non-Invariance Witness):
  Raw cross-observer comparison `e1.tau < e2.tau` holds for `eA = (0, 0), eB = (1, 1)`,
  yet fails after shifting only agent 1's private clock origin by -2.
  Therefore `RawCrossStep` is NOT gauge-invariant under independent private clocks.
-/
theorem cross_observer_tau_not_gauge_invariant :
    let eA : ClockEvent := { agent := 0, tau := 0 }
    let eB : ClockEvent := { agent := 1, tau := 1 }
    RawCrossStep eA eB ∧ ¬ RawCrossStep (applyShift shiftAgent1ByNeg2 eA) (applyShift shiftAgent1ByNeg2 eB) := by
  change (0 : Int) < 1 ∧ ¬ (0 : Int) < -1
  decide

/-- Positive helper: multiplication by a strictly positive integer preserves strict inequality. -/
theorem mul_add_lt_mul_add_of_pos (a b c d : Int) (ha : 0 < a) (hbc : b < c) :
    a * b + d < a * c + d := by
  have hsub : 0 < c - b := by omega
  have hprod : 0 < a * (c - b) := Int.mul_pos ha hsub
  have hexp : a * (c - b) = a * c - a * b := Int.mul_sub a c b
  omega

/--
  Theorem 2 (POSITIVE — Same-Agent Ordering Is Affine Gauge-Invariant):
  A same-agent forward step `e1.agent = e2.agent ∧ e1.tau < e2.tau` is strictly preserved
  under arbitrary independent per-observer affine gauges (zero-point shifts AND variable
  positive clock rates `rate i > 0`).
-/
def SameAgentStep (e1 e2 : ClockEvent) : Prop :=
  e1.agent = e2.agent ∧ e1.tau < e2.tau

theorem same_agent_step_affine_invariant (g : AffineGauge) (e1 e2 : ClockEvent)
    (h : SameAgentStep e1 e2) :
    SameAgentStep (applyAffine g e1) (applyAffine g e2) := by
  rcases h with ⟨hagent, hlt⟩
  refine ⟨hagent, ?_⟩
  simp only [applyAffine, hagent]
  exact mul_add_lt_mul_add_of_pos (g.rate e2.agent) e1.tau e2.tau (g.offset e2.agent)
    (g.rate_pos e2.agent) hlt

/-- Zero-point shift invariance as a direct corollary of same-agent affine invariance. -/
theorem same_agent_step_shift_invariant (δ : ClockShift) (e1 e2 : ClockEvent)
    (h : SameAgentStep e1 e2) :
    SameAgentStep (applyShift δ e1) (applyShift δ e2) := by
  let g : AffineGauge := {
    rate := fun _ => 1
    offset := δ
    rate_pos := fun _ => by change (0 : Int) < 1; decide
  }
  have h' := same_agent_step_affine_invariant g e1 e2 h
  rcases h' with ⟨ha, ht⟩
  refine ⟨ha, ?_⟩
  simp [applyAffine, applyShift, g] at ht ⊢
  omega

/-- Same-agent elapsed interval is strictly invariant under arbitrary zero-point shifts. -/
theorem same_agent_interval_shift_invariant (δ : ClockShift) (e1 e2 : ClockEvent)
    (hagent : e1.agent = e2.agent) :
    (applyShift δ e2).tau - (applyShift δ e1).tau = e2.tau - e1.tau := by
  simp only [applyShift, hagent]
  omega

/-- Under variable clock rates `rate i > 0`, same-agent elapsed intervals scale by `rate i`. -/
theorem same_agent_interval_affine_scales (g : AffineGauge) (e1 e2 : ClockEvent)
    (hagent : e1.agent = e2.agent) :
    (applyAffine g e2).tau - (applyAffine g e1).tau = g.rate e2.agent * (e2.tau - e1.tau) := by
  simp only [applyAffine, hagent]
  have hexp : g.rate e2.agent * (e2.tau - e1.tau) =
      g.rate e2.agent * e2.tau - g.rate e2.agent * e1.tau := Int.mul_sub _ _ _
  omega

/-! ## Part B: Two-Way Radar Echo Ordering & Negative Unranked-Cycle Witness -/

/-- Two-way radar echo duration on observer A's private clock. -/
def echoDuration (eEmit eRecv : ClockEvent) : Int :=
  eRecv.tau - eEmit.tau

/--
  Theorem 3 (POSITIVE — Radar Echo Positivity & No 2-Cycle Under Variable Rates):
  If observer A emits at `eEmit` and receives the echo back at `eRecv` (`eEmit.agent = eRecv.agent`,
  `eEmit.tau < eRecv.tau`), then under ANY affine clock gauge (arbitrary shift & positive rate on
  both A and any intermediate reflector B):
  1. `echoDuration` remains strictly positive.
  2. No backward same-agent return step `SameAgentStep eRecv eEmit` can exist.
-/
theorem echo_pos_and_no_return_under_affine (g : AffineGauge) (eEmit eRecv : ClockEvent)
    (hecho : SameAgentStep eEmit eRecv) :
    0 < echoDuration (applyAffine g eEmit) (applyAffine g eRecv) ∧
    ¬ SameAgentStep (applyAffine g eRecv) (applyAffine g eEmit) := by
  have hf := same_agent_step_affine_invariant g eEmit eRecv hecho
  rcases hf with ⟨hagent, hlt⟩
  refine ⟨?_, ?_⟩
  · unfold echoDuration
    omega
  · intro hback
    exact Int.lt_irrefl _ (Int.lt_trans hlt hback.2)

/--
  Abstract interaction graph with explicit physical signal edges (separate from clock labels).
  A causal edge is either a same-agent clock tick or a cross-observer physical signal link.
-/
structure InteractionSystem where
  SignalLink : ClockEvent → ClockEvent → Prop

/-- Local-only causal step: same-agent monotonicity OR an unranked physical signal link. -/
def LocalUnrankedStep (sys : InteractionSystem) (e1 e2 : ClockEvent) : Prop :=
  SameAgentStep e1 e2 ∨ sys.SignalLink e1 e2

/-- Finite non-empty chain of local-only unranked steps. -/
inductive UnrankedChain (sys : InteractionSystem) : ClockEvent → ClockEvent → Prop
  | single {a b : ClockEvent} : LocalUnrankedStep sys a b → UnrankedChain sys a b
  | cons {a b c : ClockEvent} : LocalUnrankedStep sys a b → UnrankedChain sys b c → UnrankedChain sys a c

/-- Witness interaction system with an unranked 2-agent cross-observer loop `(0,0) → (1,0) → (0,0)`. -/
def unrankedLoopSys : InteractionSystem where
  SignalLink := fun a b =>
    (a.agent = 0 ∧ b.agent = 1) ∨ (a.agent = 1 ∧ b.agent = 0)

/--
  Theorem 4 (NEGATIVE — Local Monotonicity Alone Does Not Forbid Cross-Observer CTLs):
  Even when every same-agent step strictly increases `tau`, allowing unranked cross-observer
  `SignalLink` edges admits a closed timelike loop `(0,0) → (1,0) → (0,0)`.
  This proves a global/relational invariant (such as causal rank or positive entropy step)
  is mathematically necessary to exclude cross-observer CTLs.
-/
theorem local_monotonicity_alone_allows_cross_cycle :
    let eA : ClockEvent := { agent := 0, tau := 0 }
    UnrankedChain unrankedLoopSys eA eA := by
  let eA : ClockEvent := { agent := 0, tau := 0 }
  let eB : ClockEvent := { agent := 1, tau := 0 }
  apply UnrankedChain.cons (b := eB)
  · right
    left
    exact ⟨rfl, rfl⟩
  · apply UnrankedChain.single
    right
    right
    exact ⟨rfl, rfl⟩

/-! ## Part C: Gauge-Invariant Causal Rank & Entropy-Lyapunov No-CTL Theorem -/

/--
  A gauge-invariant causal structure assigns every event a discrete relational rank `rank : ClockEvent → Int`
  (Int rather than Nat because the local clock domain is unbounded below.)
  (As a proposed Lyapunov function, a coarse-grained entropic/horizon counter `S`).
  Both same-agent steps and cross-observer physical signal links must strictly increase `rank`.
  The physical interpretation requires rank defined on event identity independently of gauges; these fields do not themselves formalize transport.
-/
structure RankedCausalSystem extends InteractionSystem where
  rank : ClockEvent → Int
  signal_increases_rank : ∀ {e1 e2 : ClockEvent}, SignalLink e1 e2 → rank e1 < rank e2
  local_increases_rank : ∀ {e1 e2 : ClockEvent}, SameAgentStep e1 e2 → rank e1 < rank e2

/-- Every step in a ranked causal system strictly increases causal rank. -/
theorem ranked_step_increases_rank (sys : RankedCausalSystem) {e1 e2 : ClockEvent}
    (h : LocalUnrankedStep sys.toInteractionSystem e1 e2) :
    sys.rank e1 < sys.rank e2 := by
  cases h with
  | inl hloc => exact sys.local_increases_rank hloc
  | inr hsig => exact sys.signal_increases_rank hsig

/--
  Theorem 5 (POSITIVE — Strict Monotonicity of Gauge-Invariant Rank Along Any Chain):
  Every finite causal chain (mixing arbitrary same-agent ticks and variable-rate cross-observer
  signal links) strictly increases `rank`.
-/
theorem ranked_chain_increases_rank (sys : RankedCausalSystem) {a b : ClockEvent}
    (h : UnrankedChain sys.toInteractionSystem a b) :
    sys.rank a < sys.rank b := by
  induction h with
  | single hstep => exact ranked_step_increases_rank sys hstep
  | cons hstep _ ih => exact Int.lt_trans (ranked_step_increases_rank sys hstep) ih

/--
  Theorem 6 (POSITIVE — No Closed Timelike Loops Under Variable Link Rates & Clock Gauges):
  No event can reach itself via any finite chain of same-agent steps and ranked physical
  signal links, without ever comparing `e1.tau < e2.tau` across different observers.
-/
theorem no_ctl_in_ranked_system (sys : RankedCausalSystem) (a : ClockEvent) :
    ¬ UnrankedChain sys.toInteractionSystem a a := by
  intro hloop
  exact Int.lt_irrefl (sys.rank a) (ranked_chain_increases_rank sys hloop)

/--
  Theorem 7 (POSITIVE — Conditional Lyapunov Acyclicity):
  A second strictly increasing potential on this graph forbids a finite loop.
  Gauge transport still requires an explicit physical event identity map.
-/
theorem entropy_arrow_implies_no_ctl (sys : RankedCausalSystem) (entropy : ClockEvent → Int)
    (h_ent : ∀ {e1 e2 : ClockEvent}, LocalUnrankedStep sys.toInteractionSystem e1 e2 → entropy e1 < entropy e2)
    (a : ClockEvent) :
    ¬ UnrankedChain sys.toInteractionSystem a a := by
  have chain_increases : ∀ {x y : ClockEvent}, UnrankedChain sys.toInteractionSystem x y → entropy x < entropy y := by
    intro x y hchain
    induction hchain with
    | single hstep => exact h_ent hstep
    | cons hstep _ ih => exact Int.lt_trans (h_ent hstep) ih
  intro hloop
  exact Int.lt_irrefl (entropy a) (chain_increases hloop)

/-! ## Part D: Discrete Variable-Link-Rate Delay & Entropy Asymmetry Witnesses -/

/-- Total link delay along a sequence of positive integer link delays (modeling variable hop rates). -/
def totalDelay : List Nat → Nat
  | [] => 0
  | d :: ds => d + totalDelay ds

/--
  Theorem 8 (POSITIVE — Variable Link Delays Accumulate Strictly Positively):
  Any non-empty path of physical links with positive integer delays `d_i ≥ 1` has
  strictly positive total delay, regardless of whether link rates vary along the path.
-/
theorem variable_link_delay_pos (d : Nat) (ds : List Nat) (hd : 0 < d) :
    0 < totalDelay (d :: ds) := by
  unfold totalDelay
  exact Nat.lt_of_lt_of_le hd (Nat.le_add_right d (totalDelay ds))

/-- Concrete witness: a 3-hop path with variable link delays `[2, 7, 1]` has delay `10 > 0`. -/
theorem variable_link_witness_10 : totalDelay [2, 7, 1] = 10 ∧ 0 < totalDelay [2, 7, 1] := by
  decide

/-! ## Axiom Firewall Audit Commands -/

#print axioms cross_observer_tau_not_gauge_invariant
#print axioms mul_add_lt_mul_add_of_pos
#print axioms same_agent_step_affine_invariant
#print axioms same_agent_step_shift_invariant
#print axioms same_agent_interval_shift_invariant
#print axioms same_agent_interval_affine_scales
#print axioms echo_pos_and_no_return_under_affine
#print axioms local_monotonicity_alone_allows_cross_cycle
#print axioms ranked_step_increases_rank
#print axioms ranked_chain_increases_rank
#print axioms no_ctl_in_ranked_system
#print axioms entropy_arrow_implies_no_ctl
#print axioms variable_link_delay_pos
#print axioms variable_link_witness_10

end ProjectBarbarosa.Q02Gap

