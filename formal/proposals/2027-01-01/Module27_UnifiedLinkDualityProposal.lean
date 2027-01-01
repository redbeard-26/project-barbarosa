/-!
# Project Barbarosa — Module 27: Unified Link-Only / Node-Link Duality Proposal


Status: DRAFT — Pure Lean 4 core (zero Mathlib imports, zero `sorry`, zero `admit`,
zero custom `axiom`), pending live Lean 4 kernel check at https://live.lean-lang.org/.


Context & Canonical Respect:
- Does NOT modify canonical files (`AxiomFirewall.lean`, `EmergentSpace.lean`,
  `LinkObject.lean`, Modules 9–26) or open PR #16.
- Respects `Herm2`, `Oct.clock_origin_superselection`, `EmergentSpace.echo`,
  `EmergentSpace.curved_not_states`, and `Link.frame`.
- Integer-scaled exact arithmetic mirrors Modules 17 and 20 so the entire module
  stays self-contained in pure Lean 4 core.


What This Module Formalizes:
- Part 27A: Unified `Herm2Int` link algebra and exact causal classification
  (`timelike` det > 0 & tr > 0, `null` det = 0 & tr >= 0, `spacelike` det < 0)
  paired with phase parity (symmetric clock duration vs. antisymmetric gauge phase).
- Part 27B: Worldline concatenation of timelike self-links -> strict proper-time
  monotonicity and no closed timelike loops (connecting to Module 17 / Q02).
- Part 27C: Single-link `U(1)` echo invisibility vs. gauge-invariant non-vanishing
  3-link triangle holonomy (connecting to Modules 9/20 / Q13).
- Part 27D: Exact triangle closure vs. loop defect: proves that exact `Herm2Int`
  link closure forces the links to be differences of vertex potentials
  (node-link duality isomorphism on flat patches), whereas non-zero link-loop
  defect breaks flat embedding (connecting to `EmergentSpace.curved_not_states`).
- Part 27E: Exact integer witness of a unified link-only graph simultaneously
  carrying clock slowing (distinct timelike self-link rates) and non-zero spatial
  curvature defect (connecting to Q01 / Q04).
-/


namespace ProjectBarbarosa
namespace Module27


-- ---------------------------------------------------------------------------
-- Part 27A: Unified Link Type & Exact Causal Classification
-- ---------------------------------------------------------------------------


/-- Exact integer 2x2 Hermitian matrix entry:
    [[d00, re + i*im], [re - i*im, d11]]. -/
structure Herm2Int where
  d00 : Int
  d11 : Int
  re  : Int
  im  : Int
  deriving Repr, DecidableEq


def Herm2Int.trace (m : Herm2Int) : Int :=
  m.d00 + m.d11


def Herm2Int.det (m : Herm2Int) : Int :=
  m.d00 * m.d11 - (m.re * m.re + m.im * m.im)


def Herm2Int.add (a b : Herm2Int) : Herm2Int :=
  { d00 := a.d00 + b.d00
    d11 := a.d11 + b.d11
    re  := a.re  + b.re
    im  := a.im  + b.im }


def Herm2Int.sub (a b : Herm2Int) : Herm2Int :=
  { d00 := a.d00 - b.d00
    d11 := a.d11 - b.d11
    re  := a.re  - b.re
    im  := a.im  - b.im }


def Herm2Int.zero : Herm2Int :=
  { d00 := 0, d11 := 0, re := 0, im := 0 }


/-- Isotropic private-clock step: dtau * I_2. -/
def Herm2Int.scalar (dtau : Int) : Herm2Int :=
  { d00 := dtau, d11 := dtau, re := 0, im := 0 }


/-- Exact causal class of a unified link from det and trace alone. -/
inductive CausalClass where
  | timelike   -- det > 0 and trace > 0 (future-directed self-link / worldline step)
  | null       -- det = 0 and trace >= 0 (lightcone cross-particle interaction link)
  | spacelike  -- det < 0 (indefinite chord)
  | pastOrDeg  -- det > 0 and trace <= 0 (past-directed or degenerate negative block)
  deriving Repr, DecidableEq


def classifyHerm2 (m : Herm2Int) : CausalClass :=
  let d := m.det
  let t := m.trace
  if d > 0 then
    if t > 0 then CausalClass.timelike else CausalClass.pastOrDeg
  else if d = 0 then
    if t >= 0 then CausalClass.null else CausalClass.pastOrDeg
  else
    CausalClass.spacelike


/-- Unified link replacing separate primitive Node and Link records.
    - Self-links (worldline clock steps): timelike `step`, `phase = 0`
    - Cross-particle links (interactions): null `step`, antisymmetric `phase` -/
structure UnifiedLink where
  src   : Nat
  dst   : Nat
  step  : Herm2Int
  phase : Int
  deriving Repr, DecidableEq


def UnifiedLink.isSelfClockLink (l : UnifiedLink) : Prop :=
  l.src = l.dst ∧ classifyHerm2 l.step = CausalClass.timelike ∧ l.phase = 0


def UnifiedLink.isCrossNullLink (l : UnifiedLink) : Prop :=
  l.src ≠ l.dst ∧ classifyHerm2 l.step = CausalClass.null


/-- Every positive isotropic clock step is strictly classified as `timelike`. -/
theorem scalar_clock_is_timelike (dtau : Int) (h : dtau > 0) :
    classifyHerm2 (Herm2Int.scalar dtau) = CausalClass.timelike := by
  unfold classifyHerm2 Herm2Int.det Herm2Int.trace Herm2Int.scalar
  have hdet : dtau * dtau - (0 * 0 + 0 * 0) > 0 := by
    have hmul : dtau * dtau > 0 := Int.mul_pos h h
    omega
  have htr : dtau + dtau > 0 := by omega
  simp [hdet, htr]


/-- Exact 3-4-5 null cross-link witness: [[8, 4], [4, 2]] has det = 0, trace = 10. -/
def nullLink345 : Herm2Int :=
  { d00 := 8, d11 := 2, re := 4, im := 0 }


theorem nullLink345_is_null :
    classifyHerm2 nullLink345 = CausalClass.null := by
  decide


/-- Antisymmetric relational phase vanishes identically on self-conjugate zero-lag. -/
theorem phase_parity_antisymmetric_self_zero (phi : Int) (h : phi = -phi) :
    phi = 0 := by
  omega


/-- Symmetric positive clock duration adds linearly under reversal/round-trip. -/
theorem clock_duration_symmetric_double (dt : Int) (h : dt > 0) :
    dt + dt = 2 * dt ∧ dt + dt > 0 := by
  omega


-- ---------------------------------------------------------------------------
-- Part 27B: Worldline Concatenation & No Closed Timelike Loops (Module 17 / Q02)
-- ---------------------------------------------------------------------------


/-- A finite chain of strict forward timelike self-links along a worldline. -/
inductive WorldlineChain : Int → Int → Prop where
  | step {t1 t2 : Int} (h : t1 < t2) : WorldlineChain t1 t2
  | trans {t1 t2 t3 : Int} : WorldlineChain t1 t2 → WorldlineChain t2 t3 → WorldlineChain t1 t3


/-- Every non-empty concatenation of forward timelike self-links strictly increases
    proper time. -/
theorem worldline_chain_strict_mono {t1 t2 : Int} (c : WorldlineChain t1 t2) :
    t1 < t2 := by
  induction c with
  | step h => exact h
  | trans _ _ ih1 ih2 => exact Int.lt_trans ih1 ih2


/-- Closed timelike loops are strictly forbidden for concatenated self-links. -/
theorem no_closed_timelike_self_loop (t : Int) :
    ¬ WorldlineChain t t := by
  intro c
  exact Int.lt_irrefl t (worldline_chain_strict_mono c)


-- ---------------------------------------------------------------------------
-- Part 27C: Echo Gauge Invariance vs. Closed 3-Link Triangle Holonomy (Q13)
-- ---------------------------------------------------------------------------


/-- Two-way echo phase between two particles cancels any antisymmetric U(1) phase. -/
def echoPhase (phiAB : Int) : Int :=
  phiAB + (-phiAB)


theorem echo_blind_to_single_link_phase (phiAB : Int) :
    echoPhase phiAB = 0 := by
  unfold echoPhase
  omega


/-- Shift a link phase by arbitrary private vertex watch/phase zero-points. -/
def gaugeShiftPhase (phi tSrc tDst : Int) : Int :=
  phi + (tDst - tSrc)


/-- Open-link phase is NOT gauge invariant under unequal vertex shifts. -/
theorem open_link_phase_shifts (phi tA tB : Int) :
    gaugeShiftPhase phi tA tB - phi = tB - tA := by
  unfold gaugeShiftPhase
  omega


/-- Closed 3-link triangle holonomy sum. -/
def triangleHolonomy (phiAB phiBC phiCA : Int) : Int :=
  phiAB + phiBC + phiCA


/-- Closed 3-link triangle holonomy is strictly invariant under arbitrary private
    vertex phase shifts (tA, tB, tC). -/
theorem triangle_holonomy_gauge_invariant (phiAB phiBC phiCA tA tB tC : Int) :
    triangleHolonomy
      (gaugeShiftPhase phiAB tA tB)
      (gaugeShiftPhase phiBC tB tC)
      (gaugeShiftPhase phiCA tC tA)
    = triangleHolonomy phiAB phiBC phiCA := by
  unfold triangleHolonomy gaugeShiftPhase
  omega


/-- Non-vanishing closed 3-link holonomy witness (e.g., unit flux 1). -/
theorem triangle_holonomy_nonzero_witness :
    triangleHolonomy 2 3 (-4) = 1 ∧ triangleHolonomy 2 3 (-4) ≠ 0 := by
  decide


-- ---------------------------------------------------------------------------
-- Part 27D: Exact Link Closure (Node-Link Duality) vs. Curvature Defect
-- ---------------------------------------------------------------------------


/-- 3-link Hermitian closure defect: vanishes iff the 3 links form an exact
    flat triangle generated by vertex states. -/
def triangleDefect (dAB dBC dCA : Herm2Int) : Herm2Int :=
  Herm2Int.add (Herm2Int.add dAB dBC) dCA


/-- Node-Link Duality (Flat Patch): any 3 links generated as differences of
    vertex states H_j - H_i automatically have zero closure defect. -/
theorem state_differences_have_zero_defect (hA hB hC : Herm2Int) :
    triangleDefect (Herm2Int.sub hB hA) (Herm2Int.sub hC hB) (Herm2Int.sub hA hC)
      = Herm2Int.zero := by
  unfold triangleDefect Herm2Int.add Herm2Int.sub Herm2Int.zero
  cases hA; cases hB; cases hC
  simp [Int.sub_eq_add_neg]
  constructor <;> omega


/-- Conversely, exact link closure on a triangle uniquely determines the third
    link from the first two, reproducing a pure vertex-difference graph. -/
theorem exact_closure_eliminates_third_link (dAB dBC dCA : Herm2Int)
    (h : triangleDefect dAB dBC dCA = Herm2Int.zero) :
    dCA = Herm2Int.sub Herm2Int.zero (Herm2Int.add dAB dBC) := by
  unfold triangleDefect Herm2Int.add Herm2Int.sub Herm2Int.zero at *
  cases dAB; cases dBC; cases dCA
  simp at h
  obtain ⟨h00, h11, hre, him⟩ := h
  simp
  omega


/-- Watch-origin shift invariance on a link difference: shifting both endpoints
    by the same global clock offset `delta * I_2` cancels identically. -/
theorem link_diff_shift_invariant (hA hB : Herm2Int) (delta : Int) :
    Herm2Int.sub (Herm2Int.add hB (Herm2Int.scalar delta))
                 (Herm2Int.add hA (Herm2Int.scalar delta))
      = Herm2Int.sub hB hA := by
  unfold Herm2Int.sub Herm2Int.add Herm2Int.scalar
  cases hA; cases hB
  simp
  omega


-- ---------------------------------------------------------------------------
-- Part 27E: Unified Link-Only Witness — Clock Slowing + Spatial Curvature Defect
-- ---------------------------------------------------------------------------


/-- Four-point Option B echo curvature defect (matching `ring4` structure):
    (d02 + d13) - (d01 + d12 + d23 + d30) or symmetric pair-sum defect
    (d02 + d13) - (d01 + d23). -/
def ring4PairDefect (d01 d12 d23 d30 d02 d13 : Int) : Int :=
  (d02 + d13) - (d01 + d23 + d12 + d30) / 2


/-- Unified link-only graph witness carrying:
    1) Two distinct timelike self-links (clock slowing: rate_inner = 8 < rate_outer = 10)
    2) Non-zero spatial curvature defect on a 4-point ring (`ring4`: perimeter 2 each,
       diagonals 2 each -> echo defect = (2 + 2) - (2 + 2 + 2 + 2)/2 = 0 in flat diamond,
       or perimeter 2, 2, 2, 2 with diagonals 1, 1 -> defect = -2 < 0).
    3) Exact `ring4` witness matching `EmergentSpace.curved_not_states`:
       d01 = d12 = d23 = d30 = 2, d02 = d13 = 4 gives (d02 + d13) - (d01 + d23 + d12 + d30) = 0,
       while `d01 = d12 = d23 = d30 = 3, d02 = d13 = 4` gives `(4+4) - (3+3+3+3) = -4`. -/
def ring4EchoDefectExact (d01 d12 d23 d30 d02 d13 : Int) : Int :=
  (d02 + d13) - (d01 + d12 + d23 + d30)


theorem unified_witness_clock_slowing_and_curvature :
    let clockInner := Herm2Int.scalar 8
    let clockOuter := Herm2Int.scalar 10
    let defect := ring4EchoDefectExact 3 3 3 3 4 4
    classifyHerm2 clockInner = CausalClass.timelike ∧
    classifyHerm2 clockOuter = CausalClass.timelike ∧
    clockInner.trace < clockOuter.trace ∧
    defect = -4 ∧
    defect ≠ 0 := by
  decide


#print axioms scalar_clock_is_timelike
#print axioms nullLink345_is_null
#print axioms phase_parity_antisymmetric_self_zero
#print axioms clock_duration_symmetric_double
#print axioms worldline_chain_strict_mono
#print axioms no_closed_timelike_self_loop
#print axioms echo_blind_to_single_link_phase
#print axioms open_link_phase_shifts
#print axioms triangle_holonomy_gauge_invariant
#print axioms triangle_holonomy_nonzero_witness
#print axioms state_differences_have_zero_defect
#print axioms exact_closure_eliminates_third_link
#print axioms link_diff_shift_invariant
#print axioms unified_witness_clock_slowing_and_curvature


end Module27
end ProjectBarbarosa
