# Option E: curvature from node orientations

2027-01-01. AI-run, no independent review. Proposal only: the [canonical Lean](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) is unchanged. Questions Q01, Q03, Q04. Tests B-TEST-004-50 to 004-52. [Lean proposal](../../formal/proposals/2027-01-01/node_orientation/README.md), [scripts](../../experiments/node_orientation/README.md).

**Status:** the curvature readings are toy-model results. The Lean statements are proved under their stated premises. The recommendation is negative: this option should not change the model.

**Model relationship:** evaluates a proposed replacement for `Herm2.sub`. The idea comes from the [merged metric test](../../experiments/emergent_metric_bathtub_test.py), where each node carries a frame in six complex internal dimensions. Letters follow the [option C note](2027-01-01-option-c-internal-dimensions.md): A is one canonical state per node, B is a delay stored on each link, C is states in more internal dimensions. D here means a twist stored on each link.

## Result

Option E can hold the curved space around a mass, with nothing stored on links. It does not explain that space. Three things count against it:

1. **It needs a special origin.** This cannot be removed without removing the effect of the orientations.
2. **Orientations alone do not slow clocks at rest.** They must also tilt, which is a further addition.
3. **No rule tested makes a mass produce the right pattern.** The simplest one, lining up around a mass tilted one way, provably gives no twist at all.

Option C's circling has the same form as option E, but the turn acts on internal numbers instead of the three canonical ones. That avoids problem 1 and gets clock slowing. I recommend keeping C and dropping E as a separate option.

## Definition

| Piece | Meaning |
|---|---|
| State | The canonical 2x2 block of a node: a clock number and three others |
| Orientation | Two perpendicular directions in M complex internal dimensions. M = 4 was enough for every case here |
| Turn of a link, Q | The rotation that best matches the two nodes' orientations |
| Link | Receiver's state minus the sender's state after the turn (`step`) |

With equal orientations this is the canonical link (`step_canonical`). With no extra dimensions (M = 2) it is a plain difference in common axes, which is option A (`no_extra_dimensions`).

## What it can hold (B-TEST-004-50)

Curvatures were read from short-link delays only. The orientation of a node at distance l from the mass is tilted into two extra dimensions, in a pattern that follows the direction from the mass. The tilt was chosen by hand so that cos(2 x tilt) = R/l, where R is the radius given by the area of a sphere.

| Case | Expected | Read |
|---|---|---|
| Constant curvature, three distances | 1, 1, 1 | 0.9999 to 1.0000 |
| Around a mass, GM = 0.01, units GM/R^3 | 2, -1, -1 | 1.994 to 1.999, and -0.998 to -0.999 |

**Cross-check with the region-and-loop readout used for options A to C** (unit curvature, 390 nodes, 8 sets; 1 is exact). This readout itself reads low here, so option E is compared with exact distances between the same nodes.

| Triangle side | Exact distances | Option E |
|---|---|---|
| 0.3 | 0.91 (0.83 to 1.04) | 0.89 (0.81 to 1.02) |
| 0.6 | 0.95 (0.88 to 1.05) | 0.92 (0.84 to 0.99) |

Option E misses the 10% mark used in B-TEST-004-18 at side 0.3 and stays within it on average at side 0.6. Most of the shortfall is the readout's. About 3 to 4% is E's own, because its long links are not exact distances (off by up to 0.7% and 3.7%). At much weaker curvature the readings scatter more (0.64 to 1.12, average 0.90). When delays were relayed through short links only, 390 nodes were too few: exact distances failed in the same way.

By a hand calculation, any curved 3D space can be held this way in a small enough region, given enough internal dimensions. There is one condition: the size of each state must equal the distance to one chosen origin.

## Problem 1: the special origin (B-TEST-004-51)

- A link ignores a common shift of all states exactly when its turn does nothing (`shift_free_iff`). It is then the canonical difference (`shift_free_is_canonical`). So the shift problem and the curvature are the same effect.
- A delay is never shorter than the difference between the sizes of the two states, whatever the turn is (`size_bound`). The origin therefore acts as a real centre.
- The effect is large. Here the orientations around the mass are unchanged, and all states are shifted along the line to the mass. GR is 2, -1, -1.

| Shift, in units where the reading is taken at 3 | Curvatures read |
|---|---|
| -10 | 16.74, 1.34, 1.34 |
| -1 | 3.52, -0.76, -0.76 |
| 0 | 1.99, -1.00, -1.00 |
| 1 | 0.46, -1.23, -1.23 |
| 10 | -13.89, -3.38, -3.38 |

The same orientations give the right space only if the origin of the states is at the mass. Two equal masses in different places would need different orientation patterns.

**Ways out**

| Change | What it becomes |
|---|---|
| Carry the origin along each link | A shift stored on the link, which is option B or D |
| Take differences in a larger state, and let orientation be the directions a node's neighbours span | Option C. Delays ignore shifts, and orientation turn matches the curvature to 1.003, 1.001 and 1.000 for triangle sides 0.6, 0.3 and 0.1 |
| Accept an origin | A preferred centre, which conflicts with the canonical Lean and with what is observed |

With turns acting on the three canonical numbers, the turn around a loop of nodes and the turn read from echoes need not agree. The link is not built from the turn alone. The mismatch between the two is the turn acting on the state itself, so it grows with distance from the origin.

## Problem 2: clocks

- A turn never changes the clock part of a link (`turn_keeps_clock`). With orientations that do not change in time, a node at rest keeps full clock speed. In GR terms, slow objects would not fall, and light would bend by half the right amount.
- **Orientations that turn as the clock runs** do slow clocks, because the state is carried around a circle. If the states point away from the mass in every direction, this slowing must vanish in at least one direction, because a sphere has no everywhere-nonzero direction field along its surface. One mass could not slow clocks equally all around.
- **Orientations that tilt**, as in a change of speed, work better. The tilt alone runs the clock of a node at rest, provided its state is not zero and there is a tilt (`tilt_runs_clock`, `tilt_clock_pos_iff`): a state of size l tilting at rate N/l gives clock speed N. This needs orientations compared through the pairing of halves, `ψ0 φ1 − ψ1 φ0`, and not the usual overlap. The turns in the two directions are then exact inverses after scaling (`pairing_reciprocal`).
- With tilts, clock speed and the stretching of space are two separate patterns. Nothing in E ties them together. Option C ties them with one number, v.

Not shown: an explicit set of node orientations that gives the tilts around a mass.

## Problem 3: what the mass does (B-TEST-004-52)

**The lining-up rule.** Neighbouring orientations pull into line, and a mass holds its own orientation tilted.

- **If all mass nodes tilt the same way, there is no turn at all**, whatever the falloff (`same_way_no_turn`). This is how the [merged metric test](../../experiments/emergent_metric_bathtub_test.py) holds its mass, so once its orientations have settled, the flat result is exact. It adds a small random jitter afterwards, which gives small random twists. In the network runs the twist was 0.
- **If the tilt follows the direction from the mass, there is twist**, but it falls too fast. On evenly spread nodes the tilt should fall as 1/r^2.

| Network, 4 seeds, about 3000 nodes | Fitted power of the tilt, same way | By direction |
|---|---|---|
| Even | 0.65 to 1.05 | 1.45 to 1.80 |
| Clumped | 0.95 to 1.65 | 1.75 to 2.30 |

These fits are noisy. That does not decide the outcome, because none of these powers gives the GR pattern:

| Tilt falls as | Curvature falls as (GR: 3) | Pattern (GR: 2, -1, -1) |
|---|---|---|
| r^-0.5 | Steeper than 5 | Close to zero, under 1% of GR size at r = 3 |
| r^-1 | 4 | -1, 1, 1, the wrong sign |
| r^-2 | 6 | -1, 2, 2, the wrong sign |

**A rule on the square of the tilt**, as option C needs for v^2, also fails. If 1 - cos(2 x tilt) falls as 1/r, the space is nearly flat (0.5% of GR size at r = 3). The pattern that works falls roughly as ln(r)/r and refers to the distance from the origin. I found no local rule that gives it.

## Relation to option C

C and E are the same formula applied to different parts of the state.

- In C, the internal part of a link is the sender's internal number turned by the phase difference and then subtracted (`circle_is_turn`). That is E's rule, with the phase as the orientation.
- C's turns always cancel around a triangle (`circle_turns_close`), and they leave the three canonical numbers alone. So a shift of those three changes nothing.
- E's turns act on the three canonical numbers and do not cancel. That is the source of its special origin.

So orientation is useful in two ways inside C: as the phase of the circling, and as the name for the directions a node's neighbours span.

## Comparison

| | C | E, turns only | E with tilts |
|---|---|---|---|
| Stored on links | Nothing | Nothing | Nothing |
| Space around a mass | Yes | Yes, only with the origin at the mass | Yes, same condition |
| Clock slowing | Yes | No for fixed orientations | Yes, by a second free pattern |
| Clocks and space tied together | Yes, by v and the light-speed phase | No | No |
| Free patterns around a mass | One: v^2 = 2GM/r | One: the tilt | Two |
| Common shift of states changes delays | No | Yes | Yes |
| Rule from mass | Assumed: v^2 must fall as 1/r, not yet derived | None found | None found |
| Light bending | Two images at GR's times and directions, by adding paths (B-TEST-004-22) | Not tested | Not tested |
| Two masses | Tested in weak fields | Not tested; needs one shared origin | Not tested |

**Added assumptions in E**

1. Each node has an orientation in at least four complex internal dimensions. The canonical block does not contain it.
2. Delays use the turned state.
3. States have a special origin.
4. Only near nodes link, as in C.
5. The mass holds its orientation tilted in a pattern that follows direction.
6. For clocks: tilts are allowed, and orientations are compared by the pairing of halves.

**Free numbers:** the number of internal dimensions, the place of the origin (three numbers), the size of the core that the mass holds, and the strength of its tilt. Tilts add a rate pattern.

## Effect on the canonical Lean

`Herm2.sub` would be replaced by `NodeOrientation.step`, and each node would gain an orientation. Changing a node's private axes stays harmless (`private_axes`). Shifting all states would no longer be harmless. I do not recommend this change.

`NodeOrientation.lean` has 14 theorems. It compiles with no `sorry` and only the three standard axioms. It builds on [LinkObject.lean](../../formal/proposals/2027-01-01/network_twist/LinkObject.lean) and the canonical file.

## Limits

- The GR pattern was put in by hand to see whether E can hold it.
- The accurate curvature readings take the limit of short links. Relayed echoes on a real network were not resolved.
- The network runs use the small-tilt form of the lining-up rule.
- Three rules were tried. That does not rule out every rule.
- The statements about any curved space, the sphere direction argument and the slowing by tilt rate N/l as a full solution are hand arguments, not Lean proofs.

## What would change the conclusion

- A local rule, with no reference to the origin of the states, that gives the curvature pattern 2 : -1 : -1 falling as 1/r^3 around a mass.
- An observation or a model premise that singles out one origin for states.

## Next step

Put the effort into option C's open gaps: why v^2 = 2GM/r, and a rule for the strength of a link. The one piece worth trying from E is the pairing of halves as the way to compare two nodes, since it allows tilts and is already the mismatch formula in `Herm2.det_add_pureLink`.
