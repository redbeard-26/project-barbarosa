import EmergentSpacetime
import Mathlib.Topology.MetricSpace.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Archimedean
import Mathlib.Data.Fin.VecNotation

/-! Proposal, 2027-01-01. Outside the canonical model. Q01, Q03, Q04.
Space defined from a network of private clocks and links, with no grid, no coordinates and no
chosen dimension. `Herm2` is the canonical block of `EmergentSpacetime.lean` (repaired revision). -/

noncomputable section

open Finset

namespace EmergentSpace

/-! ## 1. Primitive data and causal order -/

/-- Nodes `N`, which pairs are directly linked, and the reading difference between emission on the
sender's clock and arrival on the receiver's clock. A delay can be negative, because the
zero of each clock is private. -/
structure Network (N : Type*) where
  link : N → N → Prop
  delay : N → N → ℝ

variable {N : Type*}

/-- `Route G i j t`: a signal can go from `i` to `j` along links with total delay `t`. -/
inductive Route (G : Network N) : N → N → ℝ → Prop
  | refl (i : N) : Route G i i 0
  | step {i j k : N} {t : ℝ} : G.link i j → Route G j k t → Route G i k (G.delay i j + t)

theorem Route.trans {G : Network N} {i j k : N} {s t : ℝ}
    (h : Route G i j s) (h' : Route G j k t) : Route G i k (s + t) := by
  induction h with
  | refl _ => simpa using h'
  | step hl _ ih => rw [add_assoc]; exact Route.step hl (ih h')

/-- An event is a node together with a reading of its own clock. `e` precedes `f` when a signal
leaving at `e` can reach the node of `f` no later than `f`. -/
def Precedes (G : Network N) (e f : N × ℝ) : Prop :=
  ∃ t, Route G e.1 f.1 t ∧ t ≤ f.2 - e.2

theorem Precedes.refl (G : Network N) (e : N × ℝ) : Precedes G e e :=
  ⟨0, Route.refl _, by simp⟩

theorem Precedes.trans {G : Network N} {e f g : N × ℝ}
    (h : Precedes G e f) (h' : Precedes G f g) : Precedes G e g := by
  obtain ⟨s, hs, hs'⟩ := h
  obtain ⟨t, ht, ht'⟩ := h'
  exact ⟨s + t, hs.trans ht, by linarith⟩

/-- The two conditions on a network: signals can get from any node to any other, and no signal
returns before it left. -/
structure Causal (G : Network N) : Prop where
  connected : ∀ i j, ∃ t, Route G i j t
  no_loop : ∀ i t, Route G i i t → 0 ≤ t

/-! ## 2. Distance = half the earliest echo -/

/-- Earliest arrival at `j` of a signal leaving `i`. -/
def arrival (G : Network N) (i j : N) : ℝ := sInf {t | Route G i j t}

/-- Half the earliest round trip, read on one clock. -/
def echo (G : Network N) (i j : N) : ℝ := (arrival G i j + arrival G j i) / 2

theorem bddBelow_routes {G : Network N} (hG : Causal G) (i j : N) :
    BddBelow {t | Route G i j t} := by
  obtain ⟨s, hs⟩ := hG.connected j i
  exact ⟨-s, fun t ht => by linarith [hG.no_loop i _ (Route.trans ht hs)]⟩

theorem arrival_le {G : Network N} (hG : Causal G) {i j : N} {t : ℝ} (h : Route G i j t) :
    arrival G i j ≤ t := csInf_le (bddBelow_routes hG i j) h

theorem arrival_triangle {G : Network N} (hG : Causal G) (i j k : N) :
    arrival G i k ≤ arrival G i j + arrival G j k := by
  have h1 : arrival G i k - arrival G j k ≤ arrival G i j := by
    refine le_csInf (hG.connected i j) fun s hs => ?_
    have h2 : arrival G i k - s ≤ arrival G j k := by
      refine le_csInf (hG.connected j k) fun t ht => ?_
      linarith [arrival_le hG (Route.trans hs ht)]
    linarith
  linarith

theorem arrival_self {G : Network N} (hG : Causal G) (i : N) : arrival G i i = 0 :=
  le_antisymm (arrival_le hG (Route.refl i))
    (le_csInf (hG.connected i i) fun t ht => hG.no_loop i t ht)

theorem echo_self {G : Network N} (hG : Causal G) (i : N) : echo G i i = 0 := by
  simp [echo, arrival_self hG]

theorem echo_comm (G : Network N) (i j : N) : echo G i j = echo G j i := by
  simp [echo, add_comm]

/-- The triangle inequality is a theorem about signals, not an assumption about space. -/
theorem echo_triangle {G : Network N} (hG : Causal G) (i j k : N) :
    echo G i k ≤ echo G i j + echo G j k := by
  have h1 := arrival_triangle hG i j k
  have h2 := arrival_triangle hG k j i
  simp only [echo]; linarith

/-- The causal order alone fixes every distance. -/
theorem order_determines_echo {G H : Network N} (hG : Causal G) (hH : Causal H)
    (h : ∀ e f, Precedes G e f ↔ Precedes H e f) (i j : N) : echo G i j = echo H i j := by
  have key : ∀ {A B : Network N}, Causal A → Causal B →
      (∀ e f, Precedes A e f → Precedes B e f) → ∀ i j, arrival B i j ≤ arrival A i j := by
    intro A B hA hB hAB i j
    refine le_csInf (hA.connected i j) fun t ht => ?_
    obtain ⟨s, hs, hs'⟩ := hAB (i, 0) (j, t) ⟨t, ht, by simp⟩
    have := arrival_le hB hs
    simp at hs'
    linarith
  have e : ∀ i j, arrival G i j = arrival H i j := fun i j =>
    le_antisymm (key hH hG (fun e f => (h e f).2) i j) (key hG hH (fun e f => (h e f).1) i j)
  simp [echo, e]

/-- Resetting every private clock by its own amount. -/
def Network.reset (G : Network N) (s : N → ℝ) : Network N :=
  ⟨G.link, fun i j => G.delay i j + s j - s i⟩

theorem route_reset {G : Network N} (s : N → ℝ) {i j : N} {t : ℝ} (h : Route G i j t) :
    Route (G.reset s) i j (t + s j - s i) := by
  induction h with
  | refl i => simpa using Route.refl (G := G.reset s) i
  | @step i j k t hl _ ih =>
    have := Route.step (G := G.reset s) hl ih
    convert this using 1
    simp only [Network.reset]; ring

theorem reset_reset (G : Network N) (s : N → ℝ) : (G.reset s).reset (fun i => -s i) = G := by
  cases G
  simp only [Network.reset, Network.mk.injEq, true_and]
  funext i j; ring

theorem causal_reset {G : Network N} (hG : Causal G) (s : N → ℝ) : Causal (G.reset s) := by
  refine ⟨fun i j => ?_, fun i t h => ?_⟩
  · obtain ⟨t, ht⟩ := hG.connected i j
    exact ⟨_, route_reset s ht⟩
  · have := route_reset (fun i => -s i) h
    rw [reset_reset] at this
    linarith [hG.no_loop i _ this]

/-- Distance does not depend on where any private clock was set to zero. -/
theorem echo_reset {G : Network N} (hG : Causal G) (s : N → ℝ) (i j : N) :
    echo (G.reset s) i j = echo G i j := by
  have key : ∀ {A : Network N}, Causal A → ∀ (s : N → ℝ) i j,
      arrival (A.reset s) i j ≤ arrival A i j + s j - s i := by
    intro A hA s i j
    have : arrival (A.reset s) i j - s j + s i ≤ arrival A i j :=
      le_csInf (hA.connected i j) fun t ht => by
        linarith [arrival_le (causal_reset hA s) (route_reset s ht)]
    linarith
  have e : ∀ i j, arrival (G.reset s) i j = arrival G i j + s j - s i := fun i j => by
    refine le_antisymm (key hG s i j) ?_
    have := key (causal_reset hG s) (fun i => -s i) i j
    rw [reset_reset] at this
    linarith
  simp only [echo, e]; ring

/-- If links have the same delay both ways (after some choice of clock zeros), then every distance
is the length of a chain of links, up to any error `ε`. Distances add up along links. -/
theorem echo_is_chained {G : Network N} (hG : Causal G) (hl : ∀ i j, G.link i j → G.link j i)
    (hd : ∀ i j, G.delay i j = G.delay j i) (i j : N) (ε : ℝ) (hε : 0 < ε) :
    ∃ t, Route G i j t ∧ echo G i j ≤ t ∧ t < echo G i j + ε := by
  have rev : ∀ {i j t}, Route G i j t → Route G j i t := by
    intro i j t h
    induction h with
    | refl i => exact Route.refl i
    | @step i j k t h _ ih =>
      have := ih.trans (Route.step (hl _ _ h) (Route.refl i))
      rwa [add_zero, hd j i, add_comm] at this
  have hs : arrival G j i = arrival G i j := by
    unfold arrival; congr 1; ext t; exact ⟨rev, rev⟩
  have he : echo G i j = arrival G i j := by rw [echo, hs]; ring
  obtain ⟨t, ht, hlt⟩ := exists_lt_of_csInf_lt (hG.connected i j)
    (show sInf {t | Route G i j t} < arrival G i j + ε by unfold arrival; linarith)
  exact ⟨t, ht, he ▸ arrival_le hG ht, he ▸ hlt⟩

/-! ## 3. The space object: points, metric, topology -/

/-- The echo distance as a (pseudo)metric on nodes. Its topology is the one generated by
echo balls. -/
def echoMetric (G : Network N) (hG : Causal G) : PseudoMetricSpace N where
  dist := echo G
  dist_self := echo_self hG
  dist_comm := echo_comm G
  dist_triangle := echo_triangle hG

/-- A point of space: nodes with zero echo between them are the same point. -/
def Space (G : Network N) (hG : Causal G) : Type _ :=
  @SeparationQuotient N (echoMetric G hG).toUniformSpace.toTopologicalSpace

instance (G : Network N) (hG : Causal G) : MetricSpace (Space G hG) :=
  letI := echoMetric G hG
  inferInstanceAs (MetricSpace (SeparationQuotient N))

/-- With finitely many nodes the exact topology is discrete: every set is open. So "3D" cannot be
read from the exact topology and has to be a statement at a scale. -/
theorem finite_space_discrete [Finite N] (G : Network N) (hG : Causal G) :
    DiscreteTopology (Space G hG) := by
  letI := echoMetric G hG
  haveI : Finite (Space G hG) :=
    Finite.of_surjective (SeparationQuotient.mk : N → SeparationQuotient N)
      SeparationQuotient.surjective_mk
  infer_instance

/-! ## 4. Flat reference patches of any dimension -/

/-- Distance between lists of `k` numbers, used only as a ruler to compare the network with. -/
def flat {k : ℕ} (x y : Fin k → ℝ) : ℝ := Real.sqrt (∑ a, (x a - y a) ^ 2)

theorem flat_sq {k : ℕ} (x y : Fin k → ℝ) : flat x y ^ 2 = ∑ a, (x a - y a) ^ 2 :=
  Real.sq_sqrt (sum_nonneg fun _ _ => sq_nonneg _)

theorem flat_nonneg {k : ℕ} (x y : Fin k → ℝ) : 0 ≤ flat x y := Real.sqrt_nonneg _

theorem flat_self {k : ℕ} (x : Fin k → ℝ) : flat x x = 0 := by simp [flat]

theorem flat_comm {k : ℕ} (x y : Fin k → ℝ) : flat x y = flat y x := by
  unfold flat; congr 1; exact sum_congr rfl fun _ _ => by ring

theorem flat_triangle {k : ℕ} (x y z : Fin k → ℝ) : flat x z ≤ flat x y + flat y z := by
  have h0 := flat_nonneg x y
  have h1 := flat_nonneg y z
  have hc : ∑ a, (x a - y a) * (y a - z a) ≤ flat x y * flat y z := by
    refine le_of_sq_le_sq ?_ (mul_nonneg h0 h1) |> fun h => h
    rw [mul_pow, flat_sq, flat_sq]
    exact sum_mul_sq_le_sq_mul_sq _ _ _
  refine le_of_sq_le_sq ?_ (add_nonneg h0 h1)
  have : flat x z ^ 2 = flat x y ^ 2 + flat y z ^ 2 + 2 * ∑ a, (x a - y a) * (y a - z a) := by
    rw [flat_sq, flat_sq, flat_sq, mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ => by ring
  nlinarith

/-! ## 5. The canonical model is the exactly flat, three-number case -/

/-- The three clock-free numbers of a canonical block. -/
def coords (X : Herm2) : Fin 3 → ℝ := ![Herm2.c1 X, Herm2.c2 X, Herm2.c3 X]

theorem coords_surjective : Function.Surjective coords := fun y =>
  ⟨⟨y 2, -y 2, ⟨y 0, y 1⟩⟩, by
    ext a; fin_cases a <;> simp [coords, Herm2.c1, Herm2.c2, Herm2.c3]⟩

theorem coords_eq_iff (X Y : Herm2) : coords X = coords Y ↔ Herm2.ClockEquiv X Y := by
  rw [Herm2.clock_quotient_is_3D]
  constructor
  · intro h
    exact ⟨congrFun h 0, congrFun h 1, congrFun h 2⟩
  · rintro ⟨h1, h2, h3⟩; simp [coords, h1, h2, h3]

/-- The network given by one canonical state per node: every pair is linked, and the delay is the
one at which the difference of states becomes a pure flash. -/
def ofStates (X : N → Herm2) : Network N :=
  ⟨fun _ _ => True, fun i j => flat (coords (X i)) (coords (X j)) -
    (((X j).d00 + (X j).d11) / 2 - ((X i).d00 + (X i).d11) / 2)⟩

theorem ofStates_null (X : N → Herm2) (i j : N) :
    Herm2.det (Herm2.clockShift ((ofStates X).delay i j) (Herm2.sub (X j) (X i))) = 0 := by
  have h := flat_sq (coords (X i)) (coords (X j))
  simp only [Fin.sum_univ_three, coords, Herm2.c1, Herm2.c2, Herm2.c3, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons] at h
  simp only [ofStates, Herm2.det, Herm2.clockShift, Herm2.sub, Complex.normSq_apply,
    Complex.sub_re, Complex.sub_im, coords, Herm2.c1, Herm2.c2, Herm2.c3]
  linear_combination h

theorem ofStates_route {X : N → Herm2} {i j : N} {t : ℝ} (h : Route (ofStates X) i j t) :
    (ofStates X).delay i j ≤ t := by
  induction h with
  | refl i => simp [ofStates, flat_self]
  | @step i j k t _ _ ih =>
    have := flat_triangle (coords (X i)) (coords (X j)) (coords (X k))
    simp only [ofStates] at ih ⊢; linarith

theorem ofStates_causal (X : N → Herm2) : Causal (ofStates X) :=
  ⟨fun i j => ⟨_, Route.step (j := j) trivial (Route.refl j)⟩, fun i t h => by
    have := ofStates_route h; simpa [ofStates, flat_self] using this⟩

theorem ofStates_arrival (X : N → Herm2) (i j : N) :
    arrival (ofStates X) i j = (ofStates X).delay i j := by
  refine le_antisymm ?_ (le_csInf ((ofStates_causal X).connected i j) fun t ht => ofStates_route ht)
  have := arrival_le (ofStates_causal X) (Route.step (G := ofStates X) (i := i) (j := j) trivial (Route.refl j))
  simpa using this

/-- For canonical states the echo distance is the flat distance between the three clock-free
numbers. This recovers the distance in `Herm2.emergent_3D_radar_pythagorean`. -/
theorem ofStates_echo (X : N → Herm2) (i j : N) :
    echo (ofStates X) i j = flat (coords (X i)) (coords (X j)) := by
  have h : ∀ i j, (ofStates X).delay i j = flat (coords (X i)) (coords (X j)) -
    (((X j).d00 + (X j).d11) / 2 - ((X i).d00 + (X i).d11) / 2) := fun _ _ => rfl
  rw [echo, ofStates_arrival, ofStates_arrival, h, h, flat_comm (coords (X j)) (coords (X i))]
  ring

/-! ## 6. Curvature without coordinates -/

/-- Midpoint defect. `m` is halfway between `a` and `b`; compare the distance `p m` with what flat
geometry predicts from the other three. Negative means positive (sphere-like) curvature. -/
def defect (D : N → N → ℝ) (a b m p : N) : ℝ :=
  D p a ^ 2 / 2 + D p b ^ 2 / 2 - D a b ^ 2 / 4 - D p m ^ 2

/-- Any flat patch, of any dimension, has zero defect. -/
theorem flat_defect_zero {k : ℕ} (x : N → Fin k → ℝ) (D : N → N → ℝ)
    (hD : ∀ i j, D i j = flat (x i) (x j)) (a b m p : N)
    (h1 : D a m = D a b / 2) (h2 : D m b = D a b / 2) : defect D a b m p = 0 := by
  have e1 : ∑ c, (x m c - (x a c + x b c) / 2) ^ 2 = 0 := by
    have : ∑ c, (x m c - (x a c + x b c) / 2) ^ 2 =
        D a m ^ 2 / 2 + D m b ^ 2 / 2 - D a b ^ 2 / 4 := by
      rw [hD, hD, hD, flat_sq, flat_sq, flat_sq, sum_div, sum_div, sum_div, ← sum_add_distrib,
        ← sum_sub_distrib]
      exact sum_congr rfl fun _ _ => by ring
    rw [this, h1, h2]; ring
  have e2 : ∀ c, x m c = (x a c + x b c) / 2 := fun c => by
    have := (sum_eq_zero_iff_of_nonneg fun _ _ => sq_nonneg _).1 e1 c (mem_univ c)
    have := pow_eq_zero_iff (two_ne_zero) |>.1 this
    linarith
  simp only [defect, hD, flat_sq, sum_div]
  rw [← sum_add_distrib, ← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_eq_zero fun c _ => ?_
  rw [e2 c]; ring

/-- One canonical state per node gives a space with no curvature anywhere, when every pair is linked.
With only some pairs linked this can fail: `CurvedStates.closed_links_can_curve`. -/
theorem states_are_flat (X : N → Herm2) (a b m p : N)
    (h1 : echo (ofStates X) a m = echo (ofStates X) a b / 2)
    (h2 : echo (ofStates X) m b = echo (ofStates X) a b / 2) :
    defect (echo (ofStates X)) a b m p = 0 :=
  flat_defect_zero (fun i => coords (X i)) _ (ofStates_echo X) a b m p h1 h2

/-- Four nodes in a ring, with unit delay between neighbours. -/
def ring4 : Network (Fin 4) :=
  ⟨fun _ _ => True, ![![0, 1, 2, 1], ![1, 0, 1, 2], ![2, 1, 0, 1], ![1, 2, 1, 0]]⟩

theorem ring4_triangle (i j k : Fin 4) :
    ring4.delay i k ≤ ring4.delay i j + ring4.delay j k := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;> simp [ring4] <;> norm_num

theorem ring4_route {i j : Fin 4} {t : ℝ} (h : Route ring4 i j t) : ring4.delay i j ≤ t := by
  induction h with
  | refl i => fin_cases i <;> simp [ring4]
  | @step i j k t _ _ ih => linarith [ring4_triangle i j k]

theorem ring4_causal : Causal ring4 :=
  ⟨fun i j => ⟨_, Route.step (j := j) trivial (Route.refl j)⟩, fun i t h => by
    have := ring4_route h; fin_cases i <;> simpa [ring4] using this⟩

theorem ring4_echo (i j : Fin 4) : echo ring4 i j = ring4.delay i j := by
  have e : ∀ i j, arrival ring4 i j = ring4.delay i j := fun i j => by
    refine le_antisymm ?_ (le_csInf (ring4_causal.connected i j) fun t ht => ring4_route ht)
    simpa using arrival_le ring4_causal
      (Route.step (G := ring4) (i := i) (j := j) trivial (Route.refl j))
  rw [echo, e, e]
  fin_cases i <;> fin_cases j <;> simp [ring4]

/-- This is narrower than "curvature needs more than node states", because `ofStates` links every
pair. With only some pairs linked, differences of states can give the same distances.
This network satisfies all
the conditions on a network, and no choice of canonical states gives its distances. -/
theorem curved_not_states :
    Causal ring4 ∧ defect (echo ring4) 0 2 1 3 = -4 ∧
      ¬ ∃ X : Fin 4 → Herm2, ∀ i j, echo ring4 i j = echo (ofStates X) i j := by
  have hd : defect (echo ring4) 0 2 1 3 = -4 := by
    simp only [defect, ring4_echo]; simp [ring4]; norm_num
  refine ⟨ring4_causal, hd, ?_⟩
  rintro ⟨X, hX⟩
  have := flat_defect_zero (fun i => coords (X i)) (echo ring4)
    (fun i j => (hX i j).trans (ofStates_echo X i j)) 0 2 1 3
    (by simp only [ring4_echo]; simp [ring4]) (by simp only [ring4_echo]; simp [ring4])
  rw [hd] at this; norm_num at this

/-- Distances known to within `ε` give the defect to within `(9/4) ε (2R + ε)`. -/
theorem defect_stable (D D' : N → N → ℝ) (R ε : ℝ)
    (h0 : ∀ i j, 0 ≤ D i j) (h0' : ∀ i j, 0 ≤ D' i j)
    (a b m p : N) (hR : D p a ≤ R ∧ D p b ≤ R ∧ D a b ≤ R ∧ D p m ≤ R)
    (h : ∀ i j, |D i j - D' i j| ≤ ε) :
    |defect D a b m p - defect D' a b m p| ≤ 9 / 4 * (ε * (2 * R + ε)) := by
  have key : ∀ i j, D i j ≤ R → |D i j ^ 2 - D' i j ^ 2| ≤ ε * (2 * R + ε) := by
    intro i j hij
    have h1 := h i j
    have h2 := abs_le.1 h1
    rw [show D i j ^ 2 - D' i j ^ 2 = (D i j - D' i j) * (D i j + D' i j) by ring, abs_mul,
      abs_of_nonneg (add_nonneg (h0 i j) (h0' i j))]
    exact mul_le_mul h1 (by linarith) (add_nonneg (h0 i j) (h0' i j)) ((abs_nonneg _).trans h1)
  have k1 := abs_le.1 (key p a hR.1)
  have k2 := abs_le.1 (key p b hR.2.1)
  have k3 := abs_le.1 (key a b hR.2.2.1)
  have k4 := abs_le.1 (key p m hR.2.2.2)
  simp only [defect]
  rw [abs_le]; constructor <;> linarith [k1.1, k1.2, k2.1, k2.2, k3.1, k3.2, k4.1, k4.2]

/-! ## 7. Dimension at a scale -/

/-- Around node `o`, out to distance `r` and up to error `δ`, the network looks like a flat patch of
dimension `k`: distances agree, and the patch is filled with no gap larger than `δ`. -/
def IsChart (D : N → N → ℝ) (k : ℕ) (o : N) (r δ : ℝ) (f : N → Fin k → ℝ) : Prop :=
  (∀ i j, D o i ≤ r → D o j ≤ r → |D i j - flat (f i) (f j)| ≤ δ) ∧
  ∀ y, flat (f o) y ≤ r → ∃ i, D o i ≤ r ∧ flat (f i) y ≤ δ

/-- The network has dimension `k` at scale `r` with error `δ`. -/
def HasDim (D : N → N → ℝ) (k : ℕ) (r δ : ℝ) : Prop := ∀ o, ∃ f, IsChart D k o r δ f

/-- A three-dimensional chart is the same thing as one canonical state per nearby node. -/
theorem chart3_iff_states (D : N → N → ℝ) (o : N) (r δ : ℝ) :
    (∃ f, IsChart D 3 o r δ f) ↔
      ∃ X : N → Herm2, IsChart D 3 o r δ (fun i => coords (X i)) := by
  constructor
  · rintro ⟨f, hf⟩
    choose X hX using fun i => coords_surjective (f i)
    exact ⟨X, by simpa only [hX] using hf⟩
  · rintro ⟨X, hX⟩; exact ⟨_, hX⟩

/-- `k + 1` directions that are nearly equal in length and nearly perpendicular do not fit in
`k` dimensions. -/
theorem no_room {k : ℕ} (u : Fin (k + 1) → Fin k → ℝ) (R A B : ℝ) (hA : A ≤ R)
    (h1 : ∀ i, |∑ a, u i a ^ 2 - R| ≤ A)
    (h2 : ∀ i j, i ≠ j → |∑ a, u i a * u j a| ≤ B) :
    (((k : ℝ) + 1) * (R - A)) ^ 2 ≤
      k * (((k : ℝ) + 1) * ((R + A) ^ 2 + k * B ^ 2)) := by
  set S : Fin k → Fin k → ℝ := fun a b => ∑ i, u i a * u i b with hS
  have t1 : ∑ a, S a a = ∑ i, ∑ a, u i a ^ 2 := by
    rw [sum_comm]; exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
  have t2 : ((k : ℝ) + 1) * (R - A) ≤ ∑ a, S a a := by
    rw [t1]
    have : ∑ _i : Fin (k + 1), (R - A) ≤ ∑ i, ∑ a, u i a ^ 2 :=
      sum_le_sum fun i _ => by linarith [(abs_le.1 (h1 i)).1]
    simpa using this
  have t3 : (∑ a, S a a) ^ 2 ≤ k * ∑ a, S a a ^ 2 := by
    have := sum_mul_sq_le_sq_mul_sq univ (fun _ : Fin k => (1 : ℝ)) (fun a => S a a)
    simpa using this
  have t4 : ∑ a, S a a ^ 2 ≤ ∑ a, ∑ b, S a b ^ 2 :=
    sum_le_sum fun a _ => single_le_sum (f := fun b => S a b ^ 2) (fun _ _ => sq_nonneg _) (mem_univ a)
  have t5 : ∑ a, ∑ b, S a b ^ 2 = ∑ i, ∑ j, (∑ a, u i a * u j a) ^ 2 := by
    have l : ∑ a, ∑ b, S a b ^ 2 = ∑ a, ∑ b, ∑ i, ∑ j, u i a * u i b * (u j a * u j b) :=
      sum_congr rfl fun a _ => sum_congr rfl fun b _ => by rw [sq, sum_mul_sum]
    have r : ∑ i, ∑ j, (∑ a, u i a * u j a) ^ 2 =
        ∑ i, ∑ j, ∑ a, ∑ b, u i a * u i b * (u j a * u j b) :=
      sum_congr rfl fun i _ => sum_congr rfl fun j _ => by
        rw [sq, sum_mul_sum]
        exact sum_congr rfl fun a _ => sum_congr rfl fun b _ => by ring
    rw [l, r]
    calc _ = ∑ a, ∑ i, ∑ b, ∑ j, u i a * u i b * (u j a * u j b) :=
          sum_congr rfl fun a _ => sum_comm
      _ = ∑ i, ∑ a, ∑ b, ∑ j, u i a * u i b * (u j a * u j b) := sum_comm
      _ = ∑ i, ∑ a, ∑ j, ∑ b, u i a * u i b * (u j a * u j b) :=
          sum_congr rfl fun i _ => sum_congr rfl fun a _ => sum_comm
      _ = _ := sum_congr rfl fun i _ => sum_comm
  have t6 : ∀ i, ∑ j, (∑ a, u i a * u j a) ^ 2 ≤ (R + A) ^ 2 + k * B ^ 2 := by
    intro i
    rw [← add_sum_erase _ _ (mem_univ i)]
    have hii : (∑ a, u i a * u i a) ^ 2 ≤ (R + A) ^ 2 := by
      have e : ∑ a, u i a * u i a = ∑ a, u i a ^ 2 := sum_congr rfl fun _ _ => by ring
      have p : 0 ≤ ∑ a, u i a ^ 2 := sum_nonneg fun _ _ => sq_nonneg _
      rw [e]; exact pow_le_pow_left₀ p (by linarith [(abs_le.1 (h1 i)).2]) 2
    have hij : ∑ j ∈ univ.erase i, (∑ a, u i a * u j a) ^ 2 ≤ ∑ _j ∈ univ.erase i, B ^ 2 :=
      sum_le_sum fun j hj => by
        rw [← sq_abs]
        exact pow_le_pow_left₀ (abs_nonneg _) (h2 i j (ne_of_mem_erase hj).symm) 2
    have : ∑ _j ∈ univ.erase i, B ^ 2 = k * B ^ 2 := by simp [card_erase_of_mem]
    linarith
  have t7 : ∑ i, ∑ j, (∑ a, u i a * u j a) ^ 2 ≤ ((k : ℝ) + 1) * ((R + A) ^ 2 + k * B ^ 2) := by
    have := sum_le_sum fun i (_ : i ∈ (univ : Finset (Fin (k + 1)))) => t6 i
    simpa only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_add,
      Nat.cast_one] using this
  have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  calc _ ≤ (∑ a, S a a) ^ 2 :=
        pow_le_pow_left₀ (mul_nonneg (by linarith) (by linarith)) t2 2
    _ ≤ k * ∑ a, S a a ^ 2 := t3
    _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) hk

theorem A_le (k : ℕ) (r δ : ℝ) (hr : 0 < r) (hδ : 0 ≤ δ) (hsmall : 100 * ((k : ℝ) + 1) * δ ≤ r) :
    3 * δ * (2 * r + 3 * δ) ≤ r ^ 2 := by
  have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  have d1 : 100 * δ ≤ r := by nlinarith [mul_nonneg hk hδ]
  nlinarith [mul_nonneg hδ hr.le, mul_nonneg hδ hδ]

theorem clash_core (k R A B : ℝ) (hk : 0 ≤ k) (R0 : 0 < R) (A0 : 0 ≤ A) (B0 : 0 ≤ B)
    (hA : (k + 1) * A ≤ 7 / 100 * R) (hB : (k + 1) * B ≤ 13 / 100 * R)
    (main : (k + 1) * (R - A) ^ 2 ≤ k * ((R + A) ^ 2 + k * B ^ 2)) : False := by
  have z1 : k * A ≤ 7 / 100 * R := by linarith
  have z2 : A ≤ 7 / 100 * R := by linarith [mul_nonneg hk A0]
  have z3 : (k * B) ^ 2 ≤ (13 / 100 * R) ^ 2 :=
    pow_le_pow_left₀ (mul_nonneg hk B0) (by linarith) 2
  have z4 : k * A * R ≤ 7 / 100 * R * R := mul_le_mul_of_nonneg_right z1 R0.le
  have z5 : A * R ≤ 7 / 100 * R * R := mul_le_mul_of_nonneg_right z2 R0.le
  have z7 : 0 < R * R := mul_pos R0 R0
  have e1 : (k + 1) * (R - A) ^ 2 =
      k * R * R + R * R - 2 * (k * A * R) - 2 * (A * R) + k * A ^ 2 + A ^ 2 := by ring
  have e2 : k * ((R + A) ^ 2 + k * B ^ 2) =
      k * R * R + 2 * (k * A * R) + k * A ^ 2 + (k * B) ^ 2 := by ring
  have e3 : (13 / 100 * R) ^ 2 = 169 / 10000 * (R * R) := by ring
  rw [e1, e2] at main
  rw [e3] at z3
  linarith [sq_nonneg A]

theorem numbers_clash (k : ℕ) (r δ : ℝ) (hr : 0 < r) (hδ : 0 ≤ δ)
    (hsmall : 100 * ((k : ℝ) + 1) * δ ≤ r)
    (main : (((k : ℝ) + 1) * (r ^ 2 - 3 * δ * (2 * r + 3 * δ))) ^ 2 ≤
      k * (((k : ℝ) + 1) * ((r ^ 2 + 3 * δ * (2 * r + 3 * δ)) ^ 2 +
        k * (3 * δ * (2 * r + 3 * δ) + 2 * δ * (3 * r + 4 * δ)) ^ 2))) : False := by
  have hk : (0 : ℝ) ≤ k := Nat.cast_nonneg k
  have hm : (0 : ℝ) < (k : ℝ) + 1 := by linarith
  have d1 : 100 * δ ≤ r := by linarith [mul_nonneg hk hδ]
  have d2 : δ * r * 100 ≤ r * r := by linarith [mul_le_mul_of_nonneg_right d1 hr.le]
  have hm1 : ((k : ℝ) + 1) * δ ≤ r / 100 := by linarith
  refine clash_core k (r ^ 2) (3 * δ * (2 * r + 3 * δ))
    (3 * δ * (2 * r + 3 * δ) + 2 * δ * (3 * r + 4 * δ)) hk (by positivity) (by positivity)
    (by positivity) ?_ ?_ ?_
  · calc ((k : ℝ) + 1) * (3 * δ * (2 * r + 3 * δ))
        = (((k : ℝ) + 1) * δ) * (3 * (2 * r + 3 * δ)) := by ring
      _ ≤ (r / 100) * (3 * (2 * r + 3 * δ)) := mul_le_mul_of_nonneg_right hm1 (by positivity)
      _ = 6 / 100 * (r * r) + 9 / 10000 * (δ * r * 100) := by ring
      _ ≤ _ := by rw [sq]; linarith [mul_pos hr hr]
  · calc ((k : ℝ) + 1) * (3 * δ * (2 * r + 3 * δ) + 2 * δ * (3 * r + 4 * δ))
        = (((k : ℝ) + 1) * δ) * (12 * r + 17 * δ) := by ring
      _ ≤ (r / 100) * (12 * r + 17 * δ) := mul_le_mul_of_nonneg_right hm1 (by positivity)
      _ = 12 / 100 * (r * r) + 17 / 10000 * (δ * r * 100) := by ring
      _ ≤ _ := by rw [sq]; linarith [mul_pos hr hr]
  · refine le_of_mul_le_mul_left ?_ hm
    calc _ = (((k : ℝ) + 1) * (r ^ 2 - 3 * δ * (2 * r + 3 * δ))) ^ 2 := by ring
      _ ≤ _ := main
      _ = _ := by ring

/-- A patch cannot have dimension `k` and a larger dimension `K` at the same place and scale, once
the error is at most `r / (100 (k + 1))`. -/
theorem dim_not_lt (D : N → N → ℝ) (h00 : ∀ i, D i i = 0) {k K : ℕ} (hkK : k < K) (o : N)
    (r δ : ℝ) (hr : 0 < r) (hδ : 0 ≤ δ) (hsmall : 100 * ((k : ℝ) + 1) * δ ≤ r)
    (f : N → Fin K → ℝ) (hf : IsChart D K o r δ f)
    (g : N → Fin k → ℝ) (hg : IsChart D k o r δ g) : False := by
  have hoo : D o o ≤ r := by rw [h00]; exact hr.le
  let e : Fin (k + 1) → Fin K := Fin.castLE hkK
  have he : Function.Injective e := Fin.castLE_injective _
  let y : Fin (k + 1) → Fin K → ℝ := fun i a => f o a + if a = e i then r else 0
  have hy0 : ∀ i, flat (f o) (y i) = r := by
    intro i
    have : ∑ a, (f o a - y i a) ^ 2 = r ^ 2 := by
      rw [sum_eq_single (e i)]
      · simp [y]
      · intro b _ hb; simp [y, hb]
      · simp
    rw [flat, this, Real.sqrt_sq hr.le]
  have hyy : ∀ i j, i ≠ j → flat (y i) (y j) ^ 2 = 2 * r ^ 2 := by
    intro i j hij
    have hne : e i ≠ e j := fun h => hij (he h)
    rw [flat_sq]
    have : ∀ a, (y i a - y j a) ^ 2 =
        (if a = e i then r ^ 2 else 0) + (if a = e j then r ^ 2 else 0) := by
      intro a
      by_cases h1 : a = e i
      · have h2 : a ≠ e j := fun h => hne (h1.symm.trans h)
        simp [y, h1, hne]
      · by_cases h2 : a = e j
        · simp [y, h2, hne.symm]
        · simp [y, h1, h2]
    simp only [this, sum_add_distrib, sum_ite_eq', mem_univ, if_true]; ring
  choose n hn1 hn2 using fun i => hf.2 (y i) (hy0 i).le
  let u : Fin (k + 1) → Fin k → ℝ := fun i a => g (n i) a - g o a
  have q0 : ∀ i, |flat (g (n i)) (g o) - r| ≤ 3 * δ := by
    intro i
    have a1 := abs_le.1 (hg.1 (n i) o (hn1 i) hoo)
    have a2 := abs_le.1 (hf.1 (n i) o (hn1 i) hoo)
    have a3 := flat_triangle (f (n i)) (y i) (f o)
    have a4 := flat_triangle (y i) (f (n i)) (f o)
    rw [flat_comm (y i) (f o), hy0 i] at a3 a4
    rw [flat_comm (y i) (f (n i))] at a4
    have := hn2 i
    rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
  have q1 : ∀ i j, i ≠ j → |flat (g (n i)) (g (n j)) - flat (y i) (y j)| ≤ 4 * δ := by
    intro i j _
    have a1 := abs_le.1 (hg.1 (n i) (n j) (hn1 i) (hn1 j))
    have a2 := abs_le.1 (hf.1 (n i) (n j) (hn1 i) (hn1 j))
    have b1 := flat_triangle (f (n i)) (y i) (f (n j))
    have b2 := flat_triangle (y i) (y j) (f (n j))
    have b3 := flat_triangle (y i) (f (n i)) (y j)
    have b4 := flat_triangle (f (n i)) (f (n j)) (y j)
    rw [flat_comm (y j) (f (n j))] at b2
    rw [flat_comm (y i) (f (n i))] at b3
    have := hn2 i
    have := hn2 j
    rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
  have sqb : ∀ s t c M : ℝ, 0 ≤ t → t ≤ M → |s - t| ≤ c → |s ^ 2 - t ^ 2| ≤ c * (2 * M + c) := by
    intro s t c M ht hM h
    have h' := abs_le.1 h
    have hc := (abs_nonneg _).trans h
    rw [show s ^ 2 - t ^ 2 = (s - t) * (s + t) by ring, abs_mul]
    exact mul_le_mul h (by rw [abs_le]; constructor <;> linarith [h'.1, h'.2]) (abs_nonneg _) hc
  have hu : ∀ i, ∑ a, u i a ^ 2 = flat (g (n i)) (g o) ^ 2 := fun i => (flat_sq _ _).symm
  set A := 3 * δ * (2 * r + 3 * δ) with hAdef
  set B := A + 2 * δ * (3 * r + 4 * δ) with hBdef
  have G1 : ∀ i, |∑ a, u i a ^ 2 - r ^ 2| ≤ A := fun i => by
    rw [hu]; exact sqb _ _ _ _ hr.le le_rfl (q0 i)
  have G2 : ∀ i j, i ≠ j → |∑ a, u i a * u j a| ≤ B := by
    intro i j hij
    have e1 : ∑ a, u i a * u j a =
        (∑ a, u i a ^ 2 + ∑ a, u j a ^ 2 - flat (g (n i)) (g (n j)) ^ 2) / 2 := by
      rw [flat_sq, ← sum_add_distrib, ← sum_sub_distrib, sum_div]
      exact sum_congr rfl fun a _ => by simp only [u]; ring
    have hM : flat (y i) (y j) ≤ 3 / 2 * r := by
      refine le_of_sq_le_sq ?_ (by linarith)
      rw [hyy i j hij]; nlinarith [sq_nonneg r]
    have s1 := abs_le.1 (sqb _ _ _ _ (flat_nonneg _ _) hM (q1 i j hij))
    rw [hyy i j hij] at s1
    have s2 := abs_le.1 (G1 i)
    have s3 := abs_le.1 (G1 j)
    rw [e1, abs_le]
    constructor <;> linarith [s1.1, s1.2, s2.1, s2.2, s3.1, s3.2]
  exact numbers_clash k r δ hr hδ hsmall (no_room u (r ^ 2) A B (A_le k r δ hr hδ hsmall) G1 G2)

/-- Dimension at a given place and scale is unique when the error is small enough. -/
theorem dim_unique (D : N → N → ℝ) (h00 : ∀ i, D i i = 0) {k K : ℕ} (o : N)
    (r δ : ℝ) (hr : 0 < r) (hδ : 0 ≤ δ)
    (hk : 100 * ((k : ℝ) + 1) * δ ≤ r) (hK : 100 * ((K : ℝ) + 1) * δ ≤ r)
    (f : N → Fin K → ℝ) (hf : IsChart D K o r δ f)
    (g : N → Fin k → ℝ) (hg : IsChart D k o r δ g) : k = K := by
  rcases lt_trichotomy k K with h | h | h
  · exact (dim_not_lt D h00 h o r δ hr hδ hk f hf g hg).elim
  · exact h
  · exact (dim_not_lt D h00 h o r δ hr hδ hK g hg f hf).elim

/-! ## 8. The best-fit space and its uniqueness -/

/-- `M` fits the network to within `ε`: distances agree to `ε`, and every point of `M` has a node
within `ε`. -/
def Fits {M : Type*} [PseudoMetricSpace M] (D : N → N → ℝ) (f : N → M) (ε : ℝ) : Prop :=
  (∀ i j, |D i j - dist (f i) (f j)| ≤ ε) ∧ ∀ x, ∃ i, dist (f i) x ≤ ε

/-- Two spaces that fit the same network to within `ε` agree with each other to within `4 ε`. -/
theorem best_fit_unique {M M' : Type*} [PseudoMetricSpace M] [PseudoMetricSpace M']
    (D : N → N → ℝ) (f : N → M) (g : N → M') (ε : ℝ) (hf : Fits D f ε) (hg : Fits D g ε) :
    ∃ h : M → M', (∀ x y, |dist x y - dist (h x) (h y)| ≤ 4 * ε) ∧
      ∀ z, ∃ x, dist (h x) z ≤ 4 * ε := by
  choose n hn using hf.2
  refine ⟨fun x => g (n x), fun x y => ?_, fun z => ?_⟩
  · have a1 := abs_le.1 (hf.1 (n x) (n y))
    have a2 := abs_le.1 (hg.1 (n x) (n y))
    have b1 := dist_triangle4 x (f (n x)) (f (n y)) y
    have b2 := dist_triangle4 (f (n x)) x y (f (n y))
    rw [dist_comm x (f (n x))] at b1
    rw [dist_comm y (f (n y))] at b2
    have := hn x
    have := hn y
    rw [abs_le]; constructor <;> linarith [a1.1, a1.2, a2.1, a2.2]
  · obtain ⟨i, hi⟩ := hg.2 z
    refine ⟨f i, ?_⟩
    have a1 := abs_le.1 (hf.1 (n (f i)) i)
    have a2 := abs_le.1 (hg.1 (n (f i)) i)
    have := hn (f i)
    have := dist_triangle (g (n (f i))) (g i) z
    linarith [a1.1, a1.2, a2.1, a2.2]

end EmergentSpace

#print axioms EmergentSpace.echo_triangle
#print axioms EmergentSpace.order_determines_echo
#print axioms EmergentSpace.echo_reset
#print axioms EmergentSpace.echo_is_chained
#print axioms EmergentSpace.finite_space_discrete
#print axioms EmergentSpace.coords_eq_iff
#print axioms EmergentSpace.ofStates_null
#print axioms EmergentSpace.ofStates_echo
#print axioms EmergentSpace.states_are_flat
#print axioms EmergentSpace.curved_not_states
#print axioms EmergentSpace.defect_stable
#print axioms EmergentSpace.chart3_iff_states
#print axioms EmergentSpace.dim_unique
#print axioms EmergentSpace.best_fit_unique
