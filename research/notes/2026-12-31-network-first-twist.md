# Network-first model with twisted links, and its Lean proposals (31 December 2026)

## Linkage record

- **Questions and tests:** Q01, Q03, Q04, Q12, Q20; B-003 (#3) and B-006 (#9); B-TEST-003-17 (spread of internal dimensions), B-TEST-003-18 (settling, circulating and resting twist).
- **Lean anchor:** [repaired formulation](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) (unchanged by this work). Declarations are named in the text.
- **Model status:** outside-model proposal and toy evidence. Nothing here amends the canonical model.
- **Review:** AI-run. No independent agent or human has reviewed it.
- **Proposed Lean:** [four files, 43 theorems](../../formal/proposals/2027-01-01/network_twist/README.md).
- **Scripts:** [experiments/network_twist](../../experiments/network_twist/README.md).

**Main points**

1. In the canonical Lean a link is the difference of two node states, so loops always close and no twist can be left over. Twist needs links that are their own objects. Whether to change the canonical definition is undecided.
2. Links alone do not pick out three directions in these small tests.
3. The current rules do not make mass produce twist. If a group acts as one matrix and twists add, the only possible rule is twist = k x energy. Neither k nor the fact that k is not zero is derived.
4. Nothing here predicts a particle mass.

## The model

- **Nodes:** N groups.
- **Links:** nodes i and j are joined by one 2x2 Hermitian matrix with entries from a division algebra. Its independent numbers are the internal dimensions: 3 for the reals, 4 for complex, 6 for quaternions, 10 for octonions. One of these can act as the clock direction, which leaves 2, 3, 5 or 9.
- **Array form:** for each internal dimension a, collect the links into an N x N matrix A_a. Entry (i, j) is the link between i and j. Entry (i, i) is the node's own state.
- **Twist:** the mismatch between going along a then b and going along b then a, which is A_a A_b - A_b A_a.
- **Rule:** the network stays near the least total squared twist.
- **Groups:** a group is a block of the arrays. A block of blocks is again a block, so groups within groups need no extra rule.
- **Distance:** two groups are far apart when their diagonal entries differ a lot. Space is that pattern.

**What is assumed:** the rule, the choice of algebra, and the number of nodes. There is no adjustable strength, because changing it only rescales the units. The tests of circulating twist also assume one shared clock.

This is a known type of model, the Yang-Mills matrix model (IKKT and BFSS). It was reached here from the network-first premises: no background space, any number of internal dimensions, and mass as twist.

## Results

**1. Three directions do not emerge from links alone.** With 6 internal dimensions, the largest direction's share of the spread was 45%, 29% and 21% for 4, 8 and 16 nodes. Equal sharing would be 17%, so it is heading toward no preferred directions. With 9 dimensions and 16 nodes, shares ranged from 15% to 8%. The values are sorted, so some spread is expected from chance.

**2. Adding two-component halves did not give a clear signal at our size.** The halves (the psi in light = psi psi-dagger) carry a phase. In published work this phase selects three directions. In our runs with 3, 4 and 5 nodes, including the phase changed the spread by less than the error.

**3. Twist left alone disappears.** This holds for small twists only; see "Joining the two definitions" below. From random starts, twist fell to zero within rounding error. For these arrays this is also exact (`NetworkTwist.no_resting_twist`).

**4. Twist lasts if it circulates.** Exact solutions exist in which twist keeps turning through internal dimensions. The two-node version stayed intact after a 1% nudge. Three-node versions kept their twist but changed shape.

**5. Mass is tied to circulation.** Energy = c x (circulation)^(4/3), with c fixed by the arrangement:

| Nodes | Twist directions | Internal dimensions used | c |
|---|---|---|---|
| 2 | 2 | 4 | 0.750 |
| 2 | 3 | 6 | 0.826 |
| 3 | 2 | 4 | 0.473 |
| 3 | 3 | 6 | 0.520 |
| 4 | 3 | 6 | 0.383 |

Classically, any circulation is allowed, so any mass is. If circulation comes in steps, as spin does, masses would come in steps too. The table is not a match to real particle masses, and nothing in it selects the electron.

## Known results for the same math

- **Links alone cannot make separate particles.** The jitter of the links between two groups costs more energy the farther apart they are, so they are always pulled together. The allowed energies are discrete. With halves included, that cost cancels, and groups can separate. Source: Taylor's review, https://arxiv.org/pdf/hep-th/0101126
- **The matching of links and halves behind that cancellation works in total dimensions 3, 4, 6 and 10, because of the four division algebras.** Source: Baez and Huerta, https://arxiv.org/abs/0909.0551
- **Six dimensions reduce to three** in an approximate calculation, driven by the phase of the halves: https://arxiv.org/pdf/1007.0883. Simulations support three for ten dimensions, using a modified version of the model: https://arxiv.org/abs/2002.07410
- **With a clock direction, three of nine directions expand** in recent simulations with up to 128 nodes: https://arxiv.org/pdf/2604.19836. These add extra mass terms, and the authors cannot say whether this outcome dominates. An earlier three-direction result was judged an artifact of its approximation: https://arxiv.org/abs/1904.05914
- **Separated groups attract each other as in weak gravity** at leading order (Taylor's review). That calculation is in the full higher-dimensional setting, not after reduction to three.

## Limits

- Our networks have at most 16 nodes, or 5 with halves. They cannot show large-scale space.
- We did not measure dimension at each scale. Links alone do not let groups separate, so there is no large scale to measure.
- Letting halves cancel the links' jitter is supersymmetry. Its usual form predicts partner particles that have not been seen. Whether that applies here is open.

# Match to the Lean

The new statements compile under Lean 4.15.0 with no `sorry` and at most Lean's three standard axioms ([receipt](../../formal/proposals/2027-01-01/network_twist/receipts/check-output.txt)). They were checked with a subset of Mathlib, not a full package build.

| Part of our model | Lean counterpart | Relationship | New statement |
|---|---|---|---|
| A node or link as a 2x2 matrix | `Herm2`, `Herm2.sub` | Matches | |
| Light = one pure link, determinant zero | `Herm2.pureLink`, `Herm2.det_pureLink` | Matches | |
| Private clock, three remaining numbers | `Herm2.clockShift`, `Herm2.clock_quotient_is_3D` | Matches | |
| Changing a node's frame has no effect | `Herm2.basis_free_null_incidence` | Matches | |
| Groups made of groups | None | Extends | `Herm2.add`, `Herm2.add_assoc'` |
| Mass = mismatch between halves | None | Extends | `Herm2.det_add_pureLink`, `Herm2.pair_null_iff` |
| Clock speed and spatial speed share one budget | None | Extends | `Herm2.clock_budget` |
| More internal dimensions at small scale, 3D at large scale | `Oct.clock_origin_superselection` | Matches the idea, but it is not joined to `Herm2` | `OctHerm2`, `OctHerm2.det_visible`, `OctHerm2.null_visible_eq_perp` |
| Links that carry twist | None | **Conflicts** | `Herm2.sub_loop_closes` |
| Links settle to least squared twist | None | Extends, as a new assumption | `NetworkTwist.pull` |
| Resting twist disappears | None | Extends | `NetworkTwist.no_resting_twist` |
| Circulating twist can be held | None | Extends | `NetworkTwist.circulating_pair_balance` |
| Two-component halves with a phase | `Herm2.pureLink` has the halves | No dynamics or exchange rule | Not drafted |

## The main conflict

In the Lean, a link is the difference between two node states. Differences around any closed loop add to zero, so the canonical model cannot hold twist. For mass and curvature to be twist, a link must be its own object and not only a difference. That is a change to the model, so it needs a decision before it goes into the canonical file.

## Where the Lean already answers one of our questions

Our simulations looked for a link rule that picks out three directions, and links alone did not. The Lean gets three another way. Averaging over an unobservable clock origin removes six of the eight octonion directions (`Oct.clock_origin_superselection`). The two that remain, plus the difference of the two diagonal entries, give three.

This suggests a reason for 3D at large scale: distant groups do not share a clock origin, so the other directions average out. Close groups might share one and keep more directions. The averaging is a premise in the Lean. No rule yet explains why it happens or at what distance.

A second link: `Oct.clock_shift_decomposition` says those six directions rotate at twice the clock shift, while the other two stay fixed. Our simulations found that twist lasts only if it circulates. The six rotating directions are a natural place for that circulation. This is a suggestion, not a result.

## Earlier results

| Result | Lean counterpart | Status |
|---|---|---|
| Light delay and settled-network tests (B-TEST-004-10 to 14) | `positivity_boundary_pins_GR`, `Herm2.emergent_3D_radar_pythagorean` | Numerical evidence only. The Lean radar theorem covers a flat patch and has no curvature or response to mass. |
| [Twist simulations on a 3D grid](2026-12-31-twist-gravity-grid.md) (tilt 0.497 of rotation, bending 1.02 to 1.04 of GR) | `positivity_boundary_pins_GR` (the case lambda = 1/2) | Agrees numerically. They assume twisted links, which the Lean lacks. |
| [Grouping and nested mass](2026-12-31-nested-groups.md) | None | Covered by the new statements above |
| Charge by color type | None (Q18 gap) | Depends on the repo's particle construction, not on the Lean |
| Energy = c x circulation^(4/3) | None (Q20 gap) | Numerical. Needs a definition of motion first. |

## The proposal: a link as its own object (`LinkObject.lean`)

A link carries a frame change and a shift. The current definition is the case with no frame change.

| Statement | What it shows |
|---|---|
| `Link.comp_assoc`, `Link.carry_comp` | Links chain together consistently |
| `Link.ofStates_carry` | The canonical link still takes one node's state to the other's |
| `Link.canonical_loop_closes` | Canonical links leave no twist around a triangle |
| `Link.frame_keeps_det` | A determinant-one frame change keeps mass, and light stays light |
| `Link.loop_trace_frame_free` | The trace of the leftover twist does not depend on private frames |
| `Link.twisted_triangle_exists` | A loop with leftover twist is possible |
| `Link.twisted_not_canonical` | No choice of node states reproduces such a loop |

**Cost:** each link gains up to six independent numbers (three rotations and three tilts, when the determinant is one). Choices of private frames remove some of these. They describe the state of the network and are not constants of nature, but a rule has to determine them.

## Joining the two definitions (`TwistJoin.lean`, 13 theorems, compiled)

`LinkObject` uses what is left after going around a loop. `NetworkTwist` uses the difference between two orders of internal dimensions.

| Statement | What it shows |
|---|---|
| `loop_sub_one`, `loop_trivial_iff` | Loop leftover minus "nothing" equals the order twist carried back to the start, exactly. One is zero when the other is. |
| `same_squared_size` | For links that preserve length, both have the same squared size, so the least-twist rule is the same rule |
| `small_link_twist` | For links close to trivial, the order twist is the square of the step size times the twist of the `NetworkTwist` arrays |
| `array_twist`, `array_twist_zero_iff_links` | In a network of nodes, the order twist at a node is the difference between the two routes around a square of links |
| `canonical_no_twist` | The canonical links have no twist under either definition |
| `uniform_twist_rests`, `resting_twist_exists` | With full rotations, a twist can rest with no pull on it |
| `uniform_twist_quantized` | In a finite network, a uniform twist can take only certain values: the twist factor to the power of the array size is 1 |

**Correction:** `no_resting_twist` is true for the arrays it describes, which are the small-twist limit. It does not hold for full rotations. The earlier statement that twist at rest always disappears was too broad.

**Assumptions of the join:** two steps along different internal dimensions reach the same node in either order. Squared size, rest and stability are shown only for links that rotate. Links that tilt (which the clock and gravity results need) do not preserve length and are not covered.

### Is resting twist stable? (numerical, `resting_twist.py`)

- Array sizes 2, 3 and 4: a 2% nudge makes the twist unwind to zero.
- Sizes 5 to 8: the smallest twist returns to its value after a nudge, with 2, 3 or 4 internal dimensions.
- Twice the smallest twist survived at size 9. At sizes 7 and 8 it was unstable and fell to the smallest twist or to zero, depending on the random nudge.
- The pattern matches a simple rule: stable when the twist angle is below 90 degrees (360 x step / size).
- Large nudges (0.3 and above at sizes 5, 6 and 8) unwind the twist. It is held in place but is not the lowest state.

Similar twisted states are known in lattice gauge theory. These values are not matched to any real particle.

## Does mass set the twist? (`MassTwist.lean`, 10 theorems, compiled)

**The current rules do not say so.**

| Statement | What it shows |
|---|---|
| `any_frame_fits` | Any two states can be joined by a link with any rotation or tilt |
| `any_masses_allow_no_twist` | Every set of masses allows a network with zero twist |
| `pair_order_twist`, `rest_pair_no_order_twist` | The order twist between two light links is tied to their mass, but it is zero for a massive pair at rest, so it cannot be the source |
| `rest_block_leftover_is_rotation` | If a loop must return a massive block at rest to itself without a shift, the leftover is a pure rotation. This limits the kind of twist, not the amount. |

**The rule is almost fixed by grouping.**

| Statement | What it shows |
|---|---|
| `mass_only_rule_is_zero` | A rule based only on mass squared cannot respect grouping unless it gives zero twist |
| `group_rule_is_energy` | Any rule that respects grouping is one constant times the group's energy |
| `rest_energy_is_mass` | At rest, that energy is the mass |
| `every_strength_allowed` | Any constant of zero or more works, so the strength is not fixed |

**The missing rule:** twist around a group = k x energy of the group, with k > 0.

**What it assumes**
1. The twist around a group depends only on the group's single matrix. (Working premise: a group can be treated as one matrix.)
2. Twists of separate parts add. (Reasonable for small twists of well-separated groups. Not true in general, since rotations do not simply add.)
3. For a light link, only energy matters, not direction.
4. A light link never makes negative twist.
5. k is not zero. This is the one that puts gravity in, and nothing implies it yet.

k is the strength of gravity. If it is the same for everything, it may only set the units.

This has the same form as the energy equation of general relativity, where energy sets the total curvature. Our earlier simulations used it for masses at rest, so they are consistent with it. The rule was found by assuming 1 to 4, not by assuming general relativity.

## Next formal steps

1. Look for a reason that k is not zero. One candidate is private clocks: if each node's clock rate can be chosen freely, the total may have to balance twist against energy at every node.
2. Extend the join to links that tilt.
3. State when clock-origin averaging applies between two groups, so that 3D depends on scale by definition.
