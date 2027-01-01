# States in internal dimensions: Lean proposals (not canonical)

These files extend the [canonical formulation](../../../repaired/2026-12-31/EmergentSpacetime.lean) and do not change it. Background: [note](../../../../research/notes/2027-01-01-option-c-internal-dimensions.md). Questions: Q01, Q02, Q04.

| File | Content |
|---|---|
| [CurvedStates.lean](CurvedStates.lean) | Plain differences of canonical states can give curved-type distances when only near pairs are linked. The octonion block is one clock number and nine others. Imports `EmergentSpace` and `NetworkTwist`. |
| [InternalCircle.lean](InternalCircle.lean) | What a clock shift does to the six internal numbers, the circle a running clock makes, and the clock rate and echoes it gives. One static extra dimension cannot hold two masses. Imports `EmergentSpace` and `CurvedStates`. |
| [LinkDuality.lean](LinkDuality.lean) | Two nodes that touch share one flash, and two flashes that can meet fix one node. A particle's tick and light between particles as one kind of step. Sides 3 and diagonals 4 are flat. Imports `EmergentSpace` and `InternalCircle`. |
| [PathPhase.lean](PathPhase.lean) | A rule for adding paths: a flash turns by clock rate times delay. A path counts through its total delay, one path hides the turn, and half a turn apart cancels. Imports `EmergentSpace`. |
| [GapClues.lean](GapClues.lean) | A flash takes a clock time equal to the distance, so a copied angle moves at light speed. Circling does not delay it. A steadily moving mass. The pull out and back has one sign. Imports `InternalCircle`. |

No `sorry`. Axioms used: `propext`, `Classical.choice`, `Quot.sound`. Output: [receipts/check-output.txt](receipts/check-output.txt), which also covers the corrected [Module 27](../Module27_UnifiedLinkDualityProposal.lean). Compiled under Lean 4.15.0 with a subset of Mathlib v4.15.0, not in a full package build. No independent review of whether the statements say what is intended.

`InternalCircle.step` is an assumption about how neighbouring states differ. The theorems say what follows from it. They do not say that a mass produces it. `LinkDuality` covers the canonical complex block only, not the internal numbers.
