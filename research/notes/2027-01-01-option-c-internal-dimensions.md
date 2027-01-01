# Option C: one state per node, more internal dimensions, only near nodes linked

2027-01-01. AI-run, no independent review. Proposal only: the [canonical Lean](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) is unchanged. Questions Q01, Q02, Q04. Tests B-TEST-004-18 to 004-22. [Lean proposals](../../formal/proposals/2027-01-01/internal_dimensions/README.md), [scripts](../../experiments/internal_dimensions/README.md).

## Summary

- A network can hold curved space with nothing stored on its links. Each node has one state, a link is the difference of two states, and only near nodes are linked.
- The canonical octonion block already has the room: one clock number, the three canonical numbers, and six internal numbers.
- The canonical Lean already makes those six numbers circle as a node's clock runs (`Oct.clock_shift_decomposition`).
- If the circling speed is v, and the phase of the circle moves from node to node at the speed of light, echoes and clocks around one mass match general relativity (GR) exactly when v² = 2GM/r.
- Adding the light of every path, with a phase on each link, gives two images of a star behind the mass, at the times and directions GR predicts. Bending is not put in. The images' brightness is not right yet.
- Not derived: why a mass makes v² = 2GM/r, and why the phase moves at the speed of light.

## One kind of link

[Module 27](2027-01-01-unified-link-duality-proposal.md) proposes that everything is a link. A particle is a chain of links to itself, one for each tick of its clock. Light between particles is a link whose determinant is zero. Option C fits this, because one formula, `InternalCircle.step`, covers both:

| Link | Parts of the step | Determinant |
|---|---|---|
| A particle's link to itself | Clock and internal circling only | (1 − v²) T², above zero while v is below the speed of light (`LinkDuality.tick_is_timelike`) |
| Light between particles | Clock, circling and the difference in the canonical numbers | Zero (`InternalCircle.radial_echo`, `sideways_echo`) |

When the circling reaches the speed of light, a particle's link to itself becomes a light link (`LinkDuality.tick_at_light_speed`).

**Nodes and links as two descriptions of one thing.** Module 27 still names the particles that each link joins. [LinkDuality.lean](../../formal/proposals/2027-01-01/internal_dimensions/LinkDuality.lean) shows that the names are not needed. Here a node is one tick of one particle, with its canonical 2x2 matrix, and a flash is a pair of two-number columns.

- **Two nodes fix one flash.** Two nodes share a flash exactly when the determinant of their difference is zero (`share_flash_iff`). If the nodes are different, there is only one such flash, up to a factor (`shared_flash_unique`).
- **Two flashes fix one node.** Two different flashes that can meet belong to exactly one node (`two_flashes_fix_node`).
- **Not every pair of flashes can meet.** There is a condition on the pair, `CanMeet`, and flashes of the same node always satisfy it (`node_flashes_can_meet`).

So the model can start from flashes and a rule for which ones meet, and nodes follow. "Which nodes link" becomes "which flashes meet". The geometry is that of twistor theory.

**Gap.** This is proved for the canonical matrix with complex entries, which has no internal numbers. Option C needs at least two more. Whether the same statements hold with them is open.

## Why this option

[B-TEST-004-18](../../experiments/internal_dimensions/README.md) compared ways a network can hold curvature, reading everything from echoes.

| Option | Result |
|---|---|
| A. One state per node with the three canonical numbers, many nearby nodes | Always flat |
| B. Each link has its own delay | Works, with two numbers per link and a rule needed to make them consistent |
| C. One state per node with more internal dimensions, only near nodes linked | Works, with nothing on links |

A twist stored on each link was not tested. It changes echoes only if delays are made to depend on it.

C also fits premises already set for the model: internal and spatial dimensions are not different in kind, 3D is a large-scale description, and limiting which particles link is most of the model.

## Definition

| Piece | Meaning | Lean |
|---|---|---|
| State | Octonion block of a node: 1 clock number, 3 canonical numbers, 6 internal numbers | `OctHerm2`, `CurvedStates.oct_block_one_plus_nine` |
| Link | Difference of two states, only between near nodes | `Herm2.sub`, `CurvedStates.nearStates` |
| Delay | The clock difference that makes the determinant of the link zero | `OctHerm2.det` |
| Distance | Half the earliest round trip | `EmergentSpace.echo` |
| Space | The three labels that best fit the echoes in a region | [emergent space](2027-01-01-emergent-space-definition.md) |

"Near" means that two states are similar. It does not mean near in a space that already exists. If every pair were linked, the space built from the echoes would be the flat block and not the curved space inside it. `CurvedStates.near_links_allow_defect` proves the basic point on four nodes: plain state differences give curved-type distances once only near pairs are linked.

## First version: a sheet that does not move

Give each node one extra number, its height. Nodes then lie on a sheet, and the sheet's slope makes space curved. This is the usual picture of a dented surface. It fails in three ways.

1. **The simplest rule gives the wrong shape.** If linked neighbours pull equally on each node's height, the height falls as 1/r. The curvatures are then in the ratio 2 : -4 : -4, and echoes read 1.99 : -4.47 : -4.17 (B-TEST-004-20). GR needs 2 : -1 : -1. In weak fields GR needs the height to grow as the square root of r.
2. **Two masses do not fit.** Two equal masses seen at right angles need curvatures 1, 1, -2. No sheet with one extra dimension has them (`InternalCircle.two_masses_need_more`).
3. **Clocks do not slow.** A height that does not change with time affects space only.

## Second version: the internal numbers circle

### What the canonical Lean already says

Shifting a node's clock by δ leaves the three canonical numbers alone and turns the six internal numbers by 2δ. So as a clock runs, an internal number of size ρ goes around a circle (`InternalCircle.clock_runs_a_circle`).

The canonical model then averages over clock origins, which removes the six numbers. That looked like a conflict with option C. It is less of one than it seemed:

- The average removes the internal numbers from the **state**, but the average of their squared **size** is unchanged (`average_keeps_size`).
- If both ends of a link shift their clocks together, the distance between them does not change (`common_shift_keeps_distance`).
- If only one end is averaged, closeness is lost (`private_origins_lose_closeness`).

So option C needs one added condition: **linked nodes share a clock origin**, up to the phase described next. The average would then apply to a linked group as a whole, not to each node separately. This is a change in how the canonical average is used, and it needs a decision.

### The rule

Let the internal part of a node's state be a point on a circle:

- its speed is v, set by the surrounding mass
- its angle is ω × (t + r), so the phase moves toward the mass at the speed of light

For a small step with clock difference T, distance R away from the mass and S sideways, the canonical determinant is (`step_det`)

    T² − R² − S² − v² (T + R)²

The angle and the rate ω drop out. What follows is exact:

| Reading | Result | With v² = 2GM/r | Lean |
|---|---|---|---|
| Node's own clock | slowed by √(1 − v²) | GR's clock slowing | `own_clock` |
| Echo toward or away from the mass, own clock | longer by 1/√(1 − v²) | GR's radial distance | `radial_echo` |
| Echo sideways, own clock | unchanged | GR's sideways distance | `sideways_echo` |

Together these are the clock rates and distances around a single non-rotating mass in GR (the Schwarzschild solution).

One number, v, sets both clock slowing and the stretching of space. In GR the two are tied together, and this rule ties them because the phase moves at the speed of light. If it moved at speed u instead, a hand calculation gives a stretch 1/u² times as large, so the GR parameter γ would be 1/u². The Cassini measurement, |γ − 1| below about 2.3 × 10⁻⁵ as quoted in [Q04](../questions/Q04.md), would then hold u to the speed of light within about one part in 100,000.

### How it reads in the model's terms

- **Mass and twist.** The internal part behaves like light going around a tube, where the tube is a circle in internal dimensions. This is close to the idea that mass is a link going around a tube. Here the circling belongs to the nodes around a mass. How it relates to the mass's own twist is open.
- **Clock speed.** The faster the internal circling, the slower the clock. At v = 1 the clock stops, as for light. Around a single mass that happens at r = 2GM, the horizon.
- **Size.** The circle's radius is v/ω. With a fast rate the circle is tiny, yet its effect does not shrink, because only v matters.
- **Count of numbers.** One circle uses two of the six internal numbers, so one clock number and five others are in use. That is also the count of the quaternion block.

## Tests

The circling speed was put in by hand. All readings use echoes and clocks only.

**Row of linked nodes, one mass, GM = 0.01** (B-TEST-004-19). ω × link length says how far the circle turns along one link.

| ω × link length | Extra delay compared with GR |
|---|---|
| 0.01 | 1.000 |
| 0.1 | 0.997 |
| 1 | 0.700 |
| 10 | 0.003 |

Delays of short links add up to a curved space. Delays of long links fit a flat one. So "only near nodes linked" has a definite meaning here: the circle must turn by less than about a tenth of a radian along a link.

**Curvature of a region from echoes**, in units of GM/r³, three sets of random nodes (B-TEST-004-20)

| | GR | Read from echoes |
|---|---|---|
| One mass, across | 2 | 1.99 to 2.04 |
| One mass, along | -1, -1 | -0.98 to -1.05 |
| Two masses at right angles | 1, 1, -2 | 0.97 to 1.01, and -2.06 to -2.09 |

The region test takes the limit of short links. For two masses it also assumes that their circles do not interfere.

**Several masses in the same internal plane.** Each mass adds its own circle. What matters is the square of the total speed, so circles can interfere.

| Four equal particles | Extra delay, compared with one particle |
|---|---|
| Needed | 4 |
| Same phase | 16.1 |
| Random phases, same rate | 3.8 on average, spread 2.8 between arrangements |
| Rates differing by about 10%, averaged over 40 echoes | 3.6 to 4.0 in three sets |

So mass adds up correctly only if the circles' relative phases keep changing. Slightly different rates do this, on average over time.

## Adding every path: the lensing test

Mike proposed that a disturbance takes all paths, direct and relayed, and that the total is what arrives, so bending around a star could be a result of adding paths. B-TEST-004-22 tests this. Nothing in the program says that light bends.

**Rule.** Along a link, both numbers of a flash turn by the source's clock rate times the link's delay. The receiver adds the flashes of all paths and then forms the canonical matrix. [PathPhase.lean](../../formal/proposals/2027-01-01/internal_dimensions/PathPhase.lean) states this turn and proves three things. A path counts only through its total delay. A single path hides the turn. Two paths half a turn apart cancel completely. It also proves that adding the received matrices instead of the flashes can never cancel, so the sum has to be taken over the two-component flashes.

**Setup.** Nodes fill a flat slice of labels in 200 to 600 columns with 366 to 1000 nodes each. A star is at (-1, 0.3), a telescope at (1, 0), and a mass with GM = 0.01125 at the origin behind an opaque body of radius 0.05 or 0.08. The nodes circle with v² = 2GM/r, put in by hand. The sweep of frequencies at the telescope gives arrival times, and the change along the telescope gives directions.

| | GR | Nearby links only | Every link, relay strength 3 | Every link, relay strength 1 |
|---|---|---|---|---|
| First image, time | 2.110 | 2.108 to 2.110 | 2.108 | 2.104 |
| First image, direction | -0.252 | -0.248 to -0.252 | -0.248 | -0.244 |
| Second image, time | 2.212 | 2.208 to 2.210 | 2.208 | 2.204 |
| Second image, direction | +0.121 | +0.116 to +0.124 | +0.120 | +0.112 |
| Time between images | 0.102 | 0.098 to 0.102 | 0.100 | 0.100 |

Without the mass there is one image, in the straight direction. With half the mass the images move to 2.066 and 2.140, where GR gives 2.068 and 2.140, and directions are within 9%. If the circles turn far along each link, there is no lensing. If the phase follows only the clock and does not move at light speed, the bending is too weak and no clear second image appears in the right place.

**Which links count.** In the last two columns every node is linked to every later column and straight to the star, and no link is excluded. Relay strength is how strongly a column passes light on, compared with light that goes past it.

| Relay strength per column | Images |
|---|---|
| 3 or 1 | two, as in GR |
| 0.5 or 0.3 | one, bent 12 to 19% less than GR |
| 0.1 or 0.01 | one, straight from the star, as if the mass were not there |

This table is for 200 columns. The limit on strength depends on the number of columns:

| Strength, columns | First image: time, direction | Second image: time, direction |
|---|---|---|
| 1, 100 columns | 2.100, -0.236 | not found |
| 1, 200 columns | 2.104, -0.244 | 2.204, +0.112 |
| 1, 400 columns | 2.108, -0.248 | 2.208, +0.120 |
| 0.3, 200 columns | 2.100, -0.232 | not found |
| 0.3, 400 columns | 2.104, -0.240 | 2.202, +0.112 |
| GR | 2.110, -0.252 | 2.212, +0.121 |

The results move toward GR as columns are added, and weaker relays work with more columns. More nodes within each column (550 instead of 366) change nothing. At 0.3 and 100 columns there is no clean result. These numbers are not yet shown to be converged, and very weak relays (0.1 or less) have not been run with more than 200 columns.

So the rule "only near nodes link" can be replaced by "every path counts", if relays are strong enough for the number of nodes. Long links do not have to be forbidden. This trades one assumption for another, because nothing yet fixes the relay strength.

**What did not work.**

- Brightness (substantially improved with thresholded singular-value normalization, see [gap clues](2027-01-01-gap-clues.md)). GR gives the second image 0.56 of the first one's strength. The test gives 0.84 to 0.99 with a link strength set by how the delay changes sideways, and the value grows with the number of columns. With a plain link strength, the second image fades as columns are added and is missing at 600. So the images' times and directions hold at all three resolutions with a link strength that loses no light, and their brightness does not.
- Extra signals. Weak signals of 0.1 to 0.34 of the main one appear near the edge of the opaque body. One of 0.16 is there without the mass too, which is above the 0.1 mark set before the run. Their number and strength change with the body's radius. With a body of radius 0.025 they are as strong as the images.
- Relays that only turn the phase, which would add no new strength to choose. The first version of the program gave no clean signal for these, with or without the mass.

**Limits.** The slowing near the mass is put in, so this does not explain why mass has that effect. It shows that the slowing is enough and that bending need not be added. That a sum over paths gives lensing is known physics ([review](https://arxiv.org/pdf/1606.00458)). New here is that the model's own delays give it. Paths only go forward, nodes are arranged in columns by label, and there are two label directions, not three. The every-link runs cover 100 to 400 columns and are still changing with size.

## What has to be assumed

1. The state includes at least two of the six internal numbers.
2. Linked nodes share a clock origin, up to the phase.
3. The phase moves at the speed of light.
4. v² = 2GM/r around a mass.
5. Links are short compared with the distance over which the circle turns, or every link counts and relays are strong enough for the number of nodes.
6. Circles from different masses do not stay in step.

The rate ω is a new quantity, but no result depends on its value as long as 5 holds.

## Open problems

- **Why v² = 2GM/r.** This is the main gap. An ordinary wave spreading from a source has an amplitude that falls as 1/r, so v² would fall as 1/r². That is wrong. The quantity that must spread evenly through the network is v² itself. A spreading rule on links with no loss gives roughly 1/r for evenly spread nodes. It fails so far for clumped nodes, and the rule in the merged [metric test](../../experiments/results/2027-01-01/emergent-metric-bathtub-results.md) loses strength at poorly linked nodes.
- **Why only near nodes link.** This is assumed in the definition above. The lensing test shows that it can be replaced by strong relays. A link comes before space, so a link is neither flat nor curved. It has one delay, set by the two states at its ends. Flat or curved describes the space that best fits many delays. If very different states link directly, their delays leave out almost all of the circling, and the space that best fits them is close to flat. These delays are also shorter than the relayed ones, and distance uses the earliest echo, so a few such links would hide the curvature. The hard case is light from a star that is delayed by the Sun. A direct link between star and telescope depends only on their two states, so nothing in it responds to the Sun. Either the light is relayed through other nodes, or the delay rule must involve more than the two ends.
- **How strong a relay is.** With every path added, lensing appears only if relays are strong enough, and the strength needed falls as nodes are added (see the lensing test). An earlier test with one row of nodes and no cancellation (B-TEST-004-21) found the same trend: 99% of the GR-size delay at strength 1, 7% at 0.01. Nothing in the canonical Lean fixes this strength. The brightness of images depends on the same missing rule. Distance would have to be defined by the total arrival and not by the earliest echo, which changes `EmergentSpace.echo`.
- **Why three labels.** Largely answered by the canonical clock averaging, see [gap clues](2027-01-01-gap-clues.md). Option C allows nine directions. Nothing in this note explains why nodes spread out along three and circle in the others.
- **Full GR.** The one-mass case is exact. The two-mass case is tested only in weak fields. Moving masses, spinning masses and gravitational waves are not covered. The step above has a form known in GR as Kerr-Schild, for which the equations become linear in v² when there is a single suitable light direction ([source](https://ar5iv.arxiv.org/html/gr-qc/0203101)). That suggests a spreading rule on v² is the right kind of rule for one mass. It is not a proof for many.
- **Direction of the phase.** Outward, if nodes copy the phase of the flashes they receive, see [gap clues](2027-01-01-gap-clues.md). Inward and outward phases give the same echoes. What picks one is open.
- **Enough room in general.** For smooth enough (analytic) spacetimes, ten flat dimensions are enough locally, by a theorem cited in [this review](https://ar5iv.arxiv.org/html/1311.6203). The octonion block has ten. The theorem does not say that the model's rules reach every such spacetime.

## Next steps

1. Run a spreading rule for v² on even and clumped networks, with v² feeding the circles, and read the curvature from echoes. Pass: v² within 5% of 1/r, and curvatures within 10% of 2 : -1 : -1. Fail: clumping keeps changing the power.
2. Look for a reason for the phase rule. A candidate is that the internal part of every link must itself be light-like.
3. State the shared clock origin as a Lean definition on linked groups, and check it against `Oct.clock_origin_superselection`.
4. Extend `LinkDuality.two_flashes_fix_node` to a block with internal numbers. The quaternion block has enough for one circle.
5. Done for nearby links ([gap clues](2027-01-01-gap-clues.md)): a rule for the strength of a link, so that each node passes on exactly what it receives. Pass: the second image has 0.56 of the first one's strength, at every resolution.
6. Connect the circling to the mass's own twist in [network-first twist](2026-12-31-network-first-twist.md).

Step 1 decides most, because it tests the assumption that carries the gravity.

## Correction to earlier text

`EmergentSpace.curved_not_states` compares a network with states in which every pair is linked. Earlier text read it as showing that curvature needs link delays that are not differences of node states. That holds only when every pair is linked. `CurvedStates.closed_links_can_curve` gives links that close around every loop and distances that are still curved. The [emergent space note](2027-01-01-emergent-space-definition.md), its Lean comment, README and the research map are corrected with this note.
