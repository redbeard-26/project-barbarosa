import EmergentSpace
import NetworkTwist

/-! Proposal, 2027-01-01. Outside the canonical model. Q01, Q03, Q04.
Delays that are differences of node states give flat space when every pair is linked. If only some
pairs are linked, the same kind of delay can give distances that no fully linked states give. -/

noncomputable section

namespace CurvedStates

open EmergentSpace

/-- Delays are differences of node states, but only the pairs in `L` are linked. -/
def nearStates {N : Type*} (L : N → N → Prop) (X : N → Herm2) : Network N :=
  ⟨L, (ofStates X).delay⟩

/-- Four canonical states at the corners of a unit square. -/
def corner : Fin 4 → Herm2 := ![⟨0, 0, 0⟩, ⟨0, 0, ⟨1, 0⟩⟩, ⟨0, 0, ⟨1, 1⟩⟩, ⟨0, 0, ⟨0, 1⟩⟩]

/-- Only neighbouring corners are linked. -/
def side (i j : Fin 4) : Prop := ring4.delay i j = 1

def square : Network (Fin 4) := nearStates side corner

theorem square_delay {i j : Fin 4} (h : side i j) : square.delay i j = 1 := by
  fin_cases i <;> fin_cases j <;>
    simp [side, ring4] at h <;>
    simp [square, nearStates, ofStates, corner, flat, coords, Herm2.c1, Herm2.c2, Herm2.c3,
      Fin.sum_univ_three]

theorem square_route {i j : Fin 4} {t : ℝ} (h : Route square i j t) : ring4.delay i j ≤ t := by
  induction h with
  | refl i => fin_cases i <;> simp [ring4]
  | @step i j k t hl _ ih =>
    have e : square.delay i j = ring4.delay i j := (square_delay hl).trans (Eq.symm hl)
    rw [e]; linarith [ring4_triangle i j k]

theorem square_reaches (i j : Fin 4) : Route square i j (ring4.delay i j) := by
  have s : ∀ {a b : Fin 4}, side a b → Route square a b 1 := fun {a b} h => by
    have := Route.step (G := square) h (Route.refl b)
    rwa [square_delay h, add_zero] at this
  have two : ∀ {a b c : Fin 4}, side a b → side b c → Route square a c 2 := fun h h' => by
    have := (s h).trans (s h'); norm_num at this; exact this
  have S : ∀ a b : Fin 4, ring4.delay a b = 1 → side a b := fun _ _ h => h
  fin_cases i <;> fin_cases j
  · simpa [ring4] using Route.refl (G := square) 0
  · simpa [ring4] using s (S 0 1 (by simp [ring4]))
  · simpa [ring4] using two (S 0 1 (by simp [ring4])) (S 1 2 (by simp [ring4]))
  · simpa [ring4] using s (S 0 3 (by simp [ring4]))
  · simpa [ring4] using s (S 1 0 (by simp [ring4]))
  · simpa [ring4] using Route.refl (G := square) 1
  · simpa [ring4] using s (S 1 2 (by simp [ring4]))
  · simpa [ring4] using two (S 1 2 (by simp [ring4])) (S 2 3 (by simp [ring4]))
  · simpa [ring4] using two (S 2 1 (by simp [ring4])) (S 1 0 (by simp [ring4]))
  · simpa [ring4] using s (S 2 1 (by simp [ring4]))
  · simpa [ring4] using Route.refl (G := square) 2
  · simpa [ring4] using s (S 2 3 (by simp [ring4]))
  · simpa [ring4] using s (S 3 0 (by simp [ring4]))
  · simpa [ring4] using two (S 3 0 (by simp [ring4])) (S 0 1 (by simp [ring4]))
  · simpa [ring4] using s (S 3 2 (by simp [ring4]))
  · simpa [ring4] using Route.refl (G := square) 3

theorem square_causal : Causal square :=
  ⟨fun i j => ⟨_, square_reaches i j⟩, fun i t h => by
    have := square_route h; fin_cases i <;> simpa [ring4] using this⟩

theorem square_echo (i j : Fin 4) : echo square i j = echo ring4 i j := by
  have e : ∀ i j, arrival square i j = ring4.delay i j := fun i j =>
    le_antisymm (arrival_le square_causal (square_reaches i j))
      (le_csInf (square_causal.connected i j) fun t ht => square_route ht)
  rw [ring4_echo, echo, e, e]
  fin_cases i <;> fin_cases j <;> simp [ring4]

/-- Canonical states whose delays are plain differences, with only near pairs linked, can have
nonzero defect, and then no fully linked canonical states give the same distances. -/
theorem near_links_allow_defect :
    Causal square ∧ defect (echo square) 0 2 1 3 = -4 ∧
      ¬ ∃ X : Fin 4 → Herm2, ∀ i j, echo square i j = echo (ofStates X) i j := by
  have h : echo square = echo ring4 := by funext i j; exact square_echo i j
  rw [h]
  exact ⟨square_causal, curved_not_states.2⟩

/-- Curvature does not need links that fail to close. Around every triangle of these four states the
canonical links add to zero, and the distances are still curved. -/
theorem closed_links_can_curve :
    (∀ i j k : Fin 4, Herm2.add (Herm2.add (Herm2.sub (corner j) (corner i))
      (Herm2.sub (corner k) (corner j))) (Herm2.sub (corner i) (corner k)) = ⟨0, 0, 0⟩) ∧
      defect (echo square) 0 2 1 3 = -4 :=
  ⟨fun i j k => by ext1 <;> simp [Herm2.add, Herm2.sub], near_links_allow_defect.2.1⟩

/-- The octonion block is one clock number and nine space numbers. -/
theorem oct_block_one_plus_nine (X : OctHerm2) :
    OctHerm2.det X = ((X.d00 + X.d11) / 2) ^ 2 -
      (((X.d00 - X.d11) / 2) ^ 2 + X.d01.projCJ.normSq + X.d01.perpCJ.normSq) := by
  simp only [OctHerm2.det, Oct.projCJ, Oct.perpCJ, Oct.normSq, Quat.normSq]; ring

end CurvedStates

#print axioms CurvedStates.near_links_allow_defect
#print axioms CurvedStates.closed_links_can_curve
#print axioms CurvedStates.oct_block_one_plus_nine
