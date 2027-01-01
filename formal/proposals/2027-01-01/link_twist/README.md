# Twist carried by frame changes: Lean proposal (not canonical)

This file extends the [canonical formulation](../../../repaired/2026-12-31/EmergentSpacetime.lean) and does not change it. Background: [note](../../../../research/notes/2027-01-01-option-d-link-twist.md). Questions: Q01, Q03, Q04.

[TwistGravity.lean](TwistGravity.lean), 15 theorems. Imports `LinkObject` from [network twist](../network_twist/README.md).

| Part | Main statements |
|---|---|
| One link | A rotation cannot be seen in a single echo (`rotation_hidden_from_echo`). A tilt can (`tilt_seen_by_echo`). |
| Triangles | A triangle of rotations that closes from every corner holds no twist (`closed_triangle_no_twist`). |
| Rule for every clock | If twist = k x energy for every moving clock, all ten components agree (`rule_for_every_clock`). Any k is allowed (`every_k_allowed`). |
| Tilts | Total tilt is half the total rotation at rest (`tilt_is_half_rotation`). In empty space each tilt is minus the rotation (`empty_space_tilt_rotation`). Tilts have no discrete resting values (`no_discrete_resting_tilt`). Squared twist has both signs (`twist_size_has_no_floor`). |

No `sorry`. Axioms used: at most `propext`, `Classical.choice`, `Quot.sound`. Output: [receipts/check-output.txt](receipts/check-output.txt). Compiled under Lean 4.15.0 with a subset of Mathlib v4.15.0, not in a full package build. No independent review of whether the statements say what is intended.

**Assumed in hypotheses, not proved:** the rule itself, and the form of its space part in `tilt_is_half_rotation` and `empty_space_tilt_rotation`.

**Missing:** a definition of leftover twist around a link shared by several groups, and a proof that the link equation used in the simulation follows from the rule for every clock.

To reproduce, put `LinkObject.lean` and this file beside the canonical `EmergentSpacetime.lean` in a Lake package pinned to Mathlib v4.15.0. Compile `EmergentSpacetime`, `LinkObject`, then `TwistGravity`.
