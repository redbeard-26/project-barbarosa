# Link delays: Lean proposal (not canonical)

[LinkDelay.lean](LinkDelay.lean) extends the [canonical formulation](../../../repaired/2026-12-31/EmergentSpacetime.lean) and does not change it. It imports [EmergentSpace](../emergent_space/EmergentSpace.lean). Background: [note](../../../../research/notes/2027-01-01-option-b-link-delays.md). Questions: Q01, Q03, Q04.

| Part | Content |
|---|---|
| Two echoes per link | They come from one clock rate per node exactly when they agree around every triangle. The rates are then fixed up to one factor. All pairs are linked in these two theorems. |
| One tetrahedron | Six link delays that close up are the echoes of four canonical states. |
| Stretches with no curvature | A stretch that is a straight-line function of the labels, and the exact version with inverse distances. |
| The rule in weak fields | Clock rates fix the change in length, light delay is doubled, mass is a sum of length times twist, and a straight-line rate needs no mass. |

**Assumed, not proved:** the response of gap angles to lengths is a symmetric matrix (`NearFlat.symm`), flat relabelling and overall scaling leave gap angles alone (`Labels.flat`, and `hc` in the last theorem), and the rule itself (`NearFlat.Balanced`). `NearFlat` does not build the matrix from tetrahedra. The first two are checked numerically in [B-TEST-004-30](../../../../experiments/link_delay/README.md).

No `sorry`. Axioms used: `propext`, `Classical.choice`, `Quot.sound`. Output: [receipts/check-output.txt](receipts/check-output.txt). Compiled under Lean 4.15.0 with a subset of Mathlib v4.15.0, not in a full package build. No independent review of whether the statements say what is intended.
