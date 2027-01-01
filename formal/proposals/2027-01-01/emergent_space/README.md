# Emergent space and metric: Lean proposals (not canonical)

These files extend the [canonical formulation](../../../repaired/2026-12-31/EmergentSpacetime.lean) and do not change it. Background: [note](../../../../research/notes/2027-01-01-emergent-space-definition.md). Questions: Q01, Q03, Q04.

| File | Theorems | Content |
|---|---|---|
| [EmergentSpace.lean](EmergentSpace.lean) | 45 | Causal order, echo distance, topology, dimension at a scale, flatness of canonical states, uniqueness of the fitted space |
| [EchoMetric.lean](EchoMetric.lean) | 14 | One metric per region, fitted to flashes and clock ticks that need not agree |

The counts include supporting lemmas.

**Conditions on a network, stated as the hypothesis `EmergentSpace.Causal` and not as axioms:** signals connect all nodes, and none returns before it left.

**Choice in the definition:** the weights in `EchoMetric.misfit`. The theorems hold for any positive weights.

**Open decision:** `EmergentSpace.curved_not_states` shows that some curved networks match no choice of one state per node with every pair linked. It does not cover networks in which only some pairs are linked: a unit square of states with only its four sides linked has the same echo distances as `ring4`. So this theorem alone does not show that curvature needs more general links. It bears on the [network twist](../network_twist/README.md) proposal to make a link its own object. Nothing is adopted here.

## Check

Both files compile under Lean 4.15.0 with no `sorry`. The axioms used are at most `propext`, `Classical.choice` and `Quot.sound`. Output: [receipts/check-output.txt](receipts/check-output.txt). They were compiled against the canonical file with a subset of Mathlib v4.15.0, not in a full package build. No independent agent has reviewed whether the statements say what is intended.

To reproduce, place these files beside the canonical `EmergentSpacetime.lean` in a Lake package pinned to Mathlib v4.15.0 and compile each. Neither file imports the other.
