import EmergentSpace

/-!
# Option B: each link carries its own delay

Proposal. The canonical file is unchanged.

* Part 1: two echoes per link, and when they come from one clock rate per node.
* Part 2: inside one tetrahedron, link delays are the same thing as canonical node states.
* Part 3: two stretches of the links that create no curvature, written with flat labels.
* Part 4: the weak form of the rule "rate x length x gap angle is balanced", and what follows from it.

Assumptions of part 4, not proved here: the response `M` of the gap angles to the lengths is
symmetric, and flat relabellings do not change the gap angles. Both are checked numerically in
`experiments/link_delay`.
-/

open Finset Matrix

namespace LinkDelay

/-! ## 1. Two echoes per link -/

section Rates
variable {V : Type*}

/-- `e i j` is the round trip between `i` and `j`, read on the clock of `i`. The echoes have
common clock rates when `e i j = N i * s i j` with the same `s` from both ends. -/
def HasRates (e : V → V → ℝ) : Prop :=
  ∃ N : V → ℝ, ∃ s : V → V → ℝ, (∀ i, 0 < N i) ∧ (∀ i j, s i j = s j i) ∧ ∀ i j, e i j = N i * s i j

/-- The two readings agree around every triangle. -/
def TrianglesClose (e : V → V → ℝ) : Prop :=
  ∀ i j k, e i j * e j k * e k i = e j i * e k j * e i k

/-- Clock rates exist exactly when the readings agree around every triangle of linked nodes. -/
theorem rates_iff_triangles [Nonempty V] (e : V → V → ℝ) (he : ∀ i j, 0 < e i j) :
    HasRates e ↔ TrianglesClose e := by
  constructor
  · rintro ⟨N, s, _, hs, h⟩ i j k
    simp only [h]
    rw [hs j i, hs k j, hs i k]; ring
  · intro h
    obtain ⟨o⟩ := ‹Nonempty V›
    have hN : ∀ i, 0 < e i o / e o i := fun i => div_pos (he _ _) (he _ _)
    refine ⟨fun i => e i o / e o i, fun i j => e i j / (e i o / e o i), hN, fun i j => ?_,
      fun i j => ?_⟩
    · have a := (he i o).ne'
      have b := (he o i).ne'
      have c := (he j o).ne'
      have d := (he o j).ne'
      have := h i j o
      field_simp
      linear_combination this
    · exact (mul_div_cancel₀ _ (hN i).ne').symm

/-- The rates are fixed up to one common factor. -/
theorem rates_unique {N N' : V → ℝ} {s s' : V → V → ℝ} (hN : ∀ i, 0 < N i) (hN' : ∀ i, 0 < N' i)
    (hs : ∀ i j, s i j = s j i) (hs' : ∀ i j, s' i j = s' j i) (pos : ∀ i j, 0 < s i j)
    (h : ∀ i j, N i * s i j = N' i * s' i j) (i j : V) : N i / N' i = N j / N' j := by
  have a := h i j
  have b := h j i
  rw [hs j i, hs' j i] at b
  have p := (pos i j).ne'
  have ni := (hN' i).ne'
  have nj := (hN' j).ne'
  have mj := (hN j).ne'
  rw [div_eq_div_iff ni nj]
  have : s i j * (N i * N' j - N j * N' i) = 0 := by linear_combination N' j * a - N' i * b
  rcases mul_eq_zero.1 this with h0 | h0
  · exact absurd h0 p
  · linarith

end Rates

/-! ## 2. One tetrahedron of link delays = four canonical states -/

/-- Any six lengths that can close into a tetrahedron are the echoes of four canonical states.
`a b c d e f` are the coordinates of the corners; the hypotheses say that the six numbers `D`
close up. So option B keeps the canonical state inside each tetrahedron. -/
theorem tetra_is_canonical (D : Fin 4 → Fin 4 → ℝ) (h0 : ∀ i, D i i = 0)
    (hs : ∀ i j, D i j = D j i) (hp : ∀ i j, 0 ≤ D i j) (a b c d e f : ℝ)
    (h01 : D 0 1 ^ 2 = a ^ 2) (h02 : D 0 2 ^ 2 = b ^ 2 + c ^ 2)
    (h12 : D 1 2 ^ 2 = (a - b) ^ 2 + c ^ 2) (h03 : D 0 3 ^ 2 = d ^ 2 + e ^ 2 + f ^ 2)
    (h13 : D 1 3 ^ 2 = (a - d) ^ 2 + e ^ 2 + f ^ 2)
    (h23 : D 2 3 ^ 2 = (b - d) ^ 2 + (c - e) ^ 2 + f ^ 2) :
    ∃ X : Fin 4 → Herm2, ∀ i j, EmergentSpace.echo (EmergentSpace.ofStates X) i j = D i j := by
  let x : Fin 4 → Fin 3 → ℝ := ![![0, 0, 0], ![a, 0, 0], ![b, c, 0], ![d, e, f]]
  choose X hX using fun i => EmergentSpace.coords_surjective (x i)
  refine ⟨X, fun i j => ?_⟩
  rw [EmergentSpace.ofStates_echo, hX, hX]
  have key : ∀ i j, i < j → EmergentSpace.flat (x i) (x j) = D i j := by
    intro i j hij
    refine (pow_left_inj₀ (EmergentSpace.flat_nonneg _ _) (hp i j) two_ne_zero).1 ?_
    rw [EmergentSpace.flat_sq, Fin.sum_univ_three]
    fin_cases i <;> fin_cases j <;> simp [x] at hij ⊢
    · rw [h01]
    · rw [h02]
    · rw [h03]
    · rw [h12]
    · rw [h13]
    · rw [h23]
  rcases lt_trichotomy i j with h | h | h
  · exact key i j h
  · subst h; rw [EmergentSpace.flat_self, h0]
  · rw [EmergentSpace.flat_comm, hs, key j i h]

/-! ## 3. Stretches that create no curvature -/

abbrev R3 := Fin 3 → ℝ

/-- Move each node by `2 (b·x) x - |x|² b`. -/
def bend (b x : R3) : R3 := fun i => 2 * (b ⬝ᵥ x) * x i - (x ⬝ᵥ x) * b i

/-- If the stretch of each link is the sum of a straight-line function at its two ends, then to
first order it is only a flat relabelling. This holds for every pair of nodes, so it holds for
every network, even or clumped. -/
theorem straight_line_stretch_is_flat (b x y : R3) :
    (x - y) ⬝ᵥ (bend b x - bend b y) = (b ⬝ᵥ x + b ⬝ᵥ y) * ((x - y) ⬝ᵥ (x - y)) := by
  simp only [dotProduct, bend, Fin.sum_univ_three, Pi.sub_apply]
  ring

/-- Exact version: stretching each link by `1/(|x| |y|)` gives a flat space again. -/
theorem inverse_distance_stretch_is_flat (x y : R3) (hx : x ⬝ᵥ x ≠ 0) (hy : y ⬝ᵥ y ≠ 0) :
    ((x ⬝ᵥ x)⁻¹ • x - (y ⬝ᵥ y)⁻¹ • y) ⬝ᵥ ((x ⬝ᵥ x)⁻¹ • x - (y ⬝ᵥ y)⁻¹ • y) =
      ((x - y) ⬝ᵥ (x - y)) / ((x ⬝ᵥ x) * (y ⬝ᵥ y)) := by
  simp only [sub_dotProduct, dotProduct_sub, smul_dotProduct, dotProduct_smul, smul_eq_mul]
  rw [dotProduct_comm y x]
  generalize x ⬝ᵥ x = p at *
  generalize y ⬝ᵥ y = q at *
  generalize x ⬝ᵥ y = r
  field_simp
  ring

/-! ## 4. The weak form of the rule -/

section Rule
variable {V L : Type*} [Fintype V] [Fintype L]

/-- A network close to flat. `len` are the flat lengths, `src tgt` the ends of a link, and
`M l k` is the change of the gap angle around link `l` per change of the length of link `k`. -/
structure NearFlat (V L : Type*) [Fintype V] [Fintype L] where
  src : L → V
  tgt : L → V
  len : L → ℝ
  M : Matrix L L ℝ
  symm : Mᵀ = M

variable (G : NearFlat V L)

/-- Link length times the mean of a node quantity at its ends. -/
noncomputable def NearFlat.spread (ν : V → ℝ) : L → ℝ := fun l => G.len l * ((ν (G.src l) + ν (G.tgt l)) / 2)

/-- Gap angles made by length changes `δ`. -/
def NearFlat.gap (δ : L → ℝ) : L → ℝ := G.M *ᵥ δ

/-- Second-order part of: sum over links of rate x length x gap angle, minus the sum over nodes
of `μ` x rate, where `μ` is `8 π G` x mass. `δ` are length changes and `ν` are rate changes. -/
noncomputable def NearFlat.total (μ : V → ℝ) (δ : L → ℝ) (ν : V → ℝ) : ℝ :=
  (δ ⬝ᵥ G.gap δ) / 2 + G.spread ν ⬝ᵥ G.gap δ - μ ⬝ᵥ ν

/-- The rule: no small change of any length or any rate changes the total to first order. -/
def NearFlat.Balanced (μ : V → ℝ) (δ : L → ℝ) (ν : V → ℝ) : Prop :=
  ∀ δ' ν', ∃ C : ℝ, ∀ t : ℝ, |G.total μ (δ + t • δ') (ν + t • ν') - G.total μ δ ν| ≤ C * t ^ 2

theorem NearFlat.spread_add (ν ν' : V → ℝ) (t : ℝ) :
    G.spread (ν + t • ν') = G.spread ν + t • G.spread ν' := by
  ext l; simp [NearFlat.spread]; ring

theorem NearFlat.gap_symm (x y : L → ℝ) : x ⬝ᵥ G.gap y = y ⬝ᵥ G.gap x := by
  unfold NearFlat.gap
  rw [dotProduct_mulVec, ← mulVec_transpose, G.symm, dotProduct_comm]

theorem NearFlat.total_expand (μ : V → ℝ) (δ δ' : L → ℝ) (ν ν' : V → ℝ) (t : ℝ) :
    G.total μ (δ + t • δ') (ν + t • ν') = G.total μ δ ν
      + t * (δ' ⬝ᵥ G.gap (δ + G.spread ν) + (G.spread ν' ⬝ᵥ G.gap δ - μ ⬝ᵥ ν'))
      + t ^ 2 * ((δ' ⬝ᵥ G.gap δ') / 2 + G.spread ν' ⬝ᵥ G.gap δ') := by
  have e : ∀ x y : L → ℝ, G.gap (x + y) = G.gap x + G.gap y := fun x y => mulVec_add _ _ _
  have s : ∀ (c : ℝ) (x : L → ℝ), G.gap (c • x) = c • G.gap x := fun c x => mulVec_smul _ _ _
  simp only [NearFlat.total, G.spread_add, e, s, add_dotProduct, dotProduct_add, smul_dotProduct,
    dotProduct_smul, smul_eq_mul]
  rw [G.gap_symm δ δ', G.gap_symm (G.spread ν) δ']
  ring

theorem first_order_zero {a Q C : ℝ} (h : ∀ t : ℝ, |t * a + t ^ 2 * Q| ≤ C * t ^ 2) : a = 0 := by
  by_contra ha
  have hC : 0 ≤ C := by
    have := (abs_nonneg _).trans (h 1); linarith
  have hk : 0 < C + |Q| + 1 := by positivity
  have hp : 0 < |a| := abs_pos.2 ha
  set t := |a| / (C + |Q| + 1) with ht
  have t0 : 0 < t := div_pos hp hk
  have e : t * (C + |Q| + 1) = |a| := div_mul_cancel₀ _ hk.ne'
  have h1 := h t
  have h2 : |t * a| ≤ |t * a + t ^ 2 * Q| + |t ^ 2 * Q| := by
    have := abs_sub (t * a + t ^ 2 * Q) (t ^ 2 * Q)
    rwa [add_sub_cancel_right] at this
  rw [abs_mul, abs_mul, abs_of_pos t0, abs_of_pos (pow_pos t0 2)] at h2
  have h3 : t * |a| = t ^ 2 * (C + |Q| + 1) := by rw [← e]; ring
  nlinarith [pow_pos t0 2]

/-- The rule gives one equation per link and one per node. -/
theorem balanced_iff (μ : V → ℝ) (δ : L → ℝ) (ν : V → ℝ) :
    G.Balanced μ δ ν ↔ G.gap (δ + G.spread ν) = 0 ∧ ∀ ν', G.spread ν' ⬝ᵥ G.gap δ = μ ⬝ᵥ ν' := by
  constructor
  · intro h
    have z : ∀ δ' ν', δ' ⬝ᵥ G.gap (δ + G.spread ν) + (G.spread ν' ⬝ᵥ G.gap δ - μ ⬝ᵥ ν') = 0 := by
      intro δ' ν'
      obtain ⟨C, hC⟩ := h δ' ν'
      refine first_order_zero (Q := (δ' ⬝ᵥ G.gap δ') / 2 + G.spread ν' ⬝ᵥ G.gap δ') (C := C)
        fun t => ?_
      have := hC t
      rw [G.total_expand] at this
      convert this using 2
      ring
    have s0 : G.spread 0 = 0 := by ext l; simp [NearFlat.spread]
    refine ⟨?_, fun ν' => ?_⟩
    · have := z (G.gap (δ + G.spread ν)) 0
      rw [s0] at this
      simpa using this
    · have := z 0 ν'
      rw [zero_dotProduct, zero_add] at this
      linarith
  · rintro ⟨h1, h2⟩ δ' ν'
    refine ⟨|(δ' ⬝ᵥ G.gap δ') / 2 + G.spread ν' ⬝ᵥ G.gap δ'|, fun t => le_of_eq ?_⟩
    rw [G.total_expand, h1, h2 ν', dotProduct_zero, sub_self, add_zero, mul_zero, add_zero,
      add_sub_cancel_left, abs_mul, abs_of_nonneg (sq_nonneg t), mul_comm]

/-- **Clock slowing fixes the stretch of space.** Under the rule, every link's length change is
minus (length x mean rate change), up to a change `φ` that makes no gap angle. No extra number
is available to adjust the ratio. -/
theorem rate_fixes_length {μ : V → ℝ} {δ : L → ℝ} {ν : V → ℝ} (h : G.Balanced μ δ ν) :
    ∃ φ, G.gap φ = 0 ∧ δ = φ - G.spread ν :=
  ⟨δ + G.spread ν, ((balanced_iff G μ δ ν).1 h).1, by simp⟩

/-- **Light delay is twice what clock slowing alone gives.** To first order the light time of a
link on a far clock changes by `δ - spread ν`, which is `-2 spread ν` up to a flat change. -/
theorem light_time_is_doubled {μ : V → ℝ} {δ : L → ℝ} {ν : V → ℝ} (h : G.Balanced μ δ ν) :
    ∃ φ, G.gap φ = 0 ∧ δ - G.spread ν = φ - (2 : ℝ) • G.spread ν := by
  obtain ⟨φ, h0, h1⟩ := rate_fixes_length G h
  exact ⟨φ, h0, by rw [h1, two_smul]; abel⟩

/-- **Mass is twist.** At every node, `8 π G` x mass is the sum over its links of half the length
times the gap angle around the link. -/
theorem mass_is_twist [DecidableEq V] {μ : V → ℝ} {δ : L → ℝ} {ν : V → ℝ}
    (h : G.Balanced μ δ ν) (i : V) :
    μ i = ∑ l, G.len l * (((if G.src l = i then 1 else 0) + (if G.tgt l = i then 1 else 0)) / 2)
      * G.gap δ l := by
  have := ((balanced_iff G μ δ ν).1 h).2 (fun j => if j = i then 1 else 0)
  simpa [dotProduct, NearFlat.spread] using this.symm

/-- The equation for the clock rates alone. Its weights come from the lengths, not from a count
of links. -/
theorem rate_equation {μ : V → ℝ} {δ : L → ℝ} {ν : V → ℝ} (h : G.Balanced μ δ ν) (ν' : V → ℝ) :
    G.spread ν' ⬝ᵥ G.gap (G.spread ν) = -(μ ⬝ᵥ ν') := by
  obtain ⟨h1, h2⟩ := (balanced_iff G μ δ ν).1 h
  have e : G.gap δ + G.gap (G.spread ν) = 0 := by rw [← h1]; exact (mulVec_add _ _ _).symm
  rw [eq_neg_of_add_eq_zero_right e, dotProduct_neg, h2]

/-- Flat labels for the nodes: the lengths are the distances between labels, and moving labels
changes no gap angle. -/
structure Labels (x : V → R3) : Prop where
  len_sq : ∀ l, G.len l ^ 2 = (x (G.src l) - x (G.tgt l)) ⬝ᵥ (x (G.src l) - x (G.tgt l))
  pos : ∀ l, 0 < G.len l
  flat : ∀ v : V → R3, G.gap (fun l =>
    ((x (G.src l) - x (G.tgt l)) ⬝ᵥ (v (G.src l) - v (G.tgt l))) / G.len l) = 0

/-- **Clumping does not disturb a straight-line field.** On any network with flat labels, rates
that change in a straight line need no mass and make no gap angle. -/
theorem straight_line_rate_needs_no_mass (x : V → R3) (hx : Labels G x) (b : R3) (c : ℝ)
    (hc : G.gap G.len = 0) : G.gap (G.spread fun i => b ⬝ᵥ x i + c) = 0 := by
  have e : G.spread (fun i => b ⬝ᵥ x i + c) =
      (1/2 : ℝ) • (fun l => ((x (G.src l) - x (G.tgt l)) ⬝ᵥ
        (bend b (x (G.src l)) - bend b (x (G.tgt l)))) / G.len l) + c • G.len := by
    ext l
    have p := (hx.pos l).ne'
    simp only [NearFlat.spread, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    rw [straight_line_stretch_is_flat, ← hx.len_sq]
    field_simp
    ring
  have h1 := hx.flat (fun i => bend b (x i))
  unfold NearFlat.gap at *
  rw [e, mulVec_add, mulVec_smul, mulVec_smul, h1, hc]
  simp

end Rule
end LinkDelay

#print axioms LinkDelay.rates_iff_triangles
#print axioms LinkDelay.rates_unique
#print axioms LinkDelay.tetra_is_canonical
#print axioms LinkDelay.straight_line_stretch_is_flat
#print axioms LinkDelay.inverse_distance_stretch_is_flat
#print axioms LinkDelay.balanced_iff
#print axioms LinkDelay.rate_fixes_length
#print axioms LinkDelay.light_time_is_doubled
#print axioms LinkDelay.mass_is_twist
#print axioms LinkDelay.rate_equation
#print axioms LinkDelay.straight_line_rate_needs_no_mass
