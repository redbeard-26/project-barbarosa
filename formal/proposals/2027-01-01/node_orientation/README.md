# Node orientations: Lean proposal (not canonical)

This file evaluates a change to the link of the [canonical formulation](../../../repaired/2026-12-31/EmergentSpacetime.lean) and does not change it. The [note](../../../../research/notes/2027-01-01-option-e-node-orientation.md) recommends against the change. Questions: Q01, Q03, Q04.

[NodeOrientation.lean](NodeOrientation.lean) imports [LinkObject](../network_twist/LinkObject.lean).

| Theorem | What it says |
|---|---|
| `step_canonical`, `no_extra_dimensions` | With equal orientations, or with no extra dimensions, the link is a plain difference |
| `shift_free_iff`, `shift_free_is_canonical` | A link ignores every common shift of states exactly when its turn does nothing |
| `size_bound` | A delay is never shorter than the difference of the two states' sizes |
| `private_axes` | Changing a node's private axes is harmless |
| `turn_keeps_clock` | A turn without tilt leaves the clock part of a link alone |
| `same_way_no_turn` | Nodes tilted the same way, by any amounts, have no turn between them |
| `circle_is_turn`, `circle_turns_close` | Option C's circling is a turn of the internal part, and its turns cancel around a triangle |
| `pairing_reciprocal`, `tilt_runs_clock`, `tilt_clock_pos_iff` | Comparing by the pairing of halves allows tilts. A tilt along the state runs a clock exactly when the state is not zero and the tilt is not trivial |

`shift_change` is a helper for the shift theorems.

No `sorry`. Axioms used: `propext`, `Classical.choice`, `Quot.sound`. Output: [receipts/check-output.txt](receipts/check-output.txt). Compiled under Lean 4.15.0 with a subset of Mathlib v4.15.0, against the canonical file with its import line narrowed, not in a full package build. No independent review of whether the statements say what is intended.

`size_bound` is stated for any length-preserving turn of a normed space. That a 2x2 turn is one on the three canonical numbers is not proved here.
