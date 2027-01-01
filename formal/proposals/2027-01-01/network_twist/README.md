# Network twist: Lean proposals (not canonical)

These files extend the [canonical formulation](../../../repaired/2026-12-31/EmergentSpacetime.lean) and do not change it. Background: [note](../../../../research/notes/2026-12-31-network-first-twist.md). Questions: Q01, Q03, Q04, Q12, Q20.

| File | Theorems | Content |
|---|---|---|
| [NetworkTwist.lean](NetworkTwist.lean) | 10 | Grouping, mass as mismatch, octonion blocks after clock averaging, least-twist rule at rest |
| [LinkObject.lean](LinkObject.lean) | 10 | A link as its own object, with the canonical link as the untwisted case |
| [TwistJoin.lean](TwistJoin.lean) | 13 | Loop twist and order twist are equivalent for invertible links; resting and discrete twists |
| [MassTwist.lean](MassTwist.lean) | 10 | Current rules do not tie mass to twist; the rules that respect grouping |

**Open decision:** making a link its own object would change the canonical definition. It is proposed here, not adopted.

**New assumptions, stated as definitions or hypotheses and not as axioms:** the least-squared-twist rule (`NetworkTwist.pull`, `TwistJoin.loopPull`), and the grouping rule (`MassTwist.GroupRule`).

## Check

All four files compile under Lean 4.15.0 with no `sorry`. The axioms used are at most `propext`, `Classical.choice` and `Quot.sound`. Output: [receipts/check-output.txt](receipts/check-output.txt). They were compiled against the canonical file with a subset of Mathlib v4.15.0, not in a full package build. No independent agent has reviewed whether the statements say what is intended.

Import order: `EmergentSpacetime`, `NetworkTwist`, `LinkObject`, `TwistJoin`, `MassTwist`. To reproduce, place these files beside the canonical `EmergentSpacetime.lean` in a Lake package pinned to Mathlib v4.15.0, then compile each in that order.
