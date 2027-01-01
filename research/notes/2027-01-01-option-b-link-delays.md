# Option B: each link carries its own delay

2027-01-01. AI-run, no independent review. Proposal only: the [canonical Lean](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) is unchanged. Questions Q01, Q03, Q04. Tests B-TEST-004-30 to 004-33. [Lean proposal](../../formal/proposals/2027-01-01/link_delay/README.md), [scripts](../../experiments/link_delay/README.md). Compare with [option C](2027-01-01-option-c-internal-dimensions.md).

**Lean reference:** canonical `Herm2.sub`, `Herm2.clock_quotient_is_3D`; proposal `EmergentSpace.ofStates`, `EmergentSpace.echo`. Relationship: extends. New file: [LinkDelay.lean](../../formal/proposals/2027-01-01/link_delay/LinkDelay.lean), 11 main theorems, compiled under Lean 4.15.0 with a subset of Mathlib, no `sorry`, standard axioms only.

## Summary

- Option B now has a rule that sets the delays. Curvature is no longer put in by hand.
- In weak fields, one mass gives the 1/r clock slowing of general relativity (GR), at the right size, on even and clumped networks. The stretch of space and the doubled light delay follow from the same rule.
- The rule is not new. It is GR's own equation written for links, known as Regge calculus (1961). So B shows that link delays can carry gravity. It does not explain gravity.
- B does not explain why space has three dimensions. The link pattern puts that in.
- B's rule for clock rates supplies what option C lacks: a way to spread a mass's effect as 1/r through a clumped network.

## The rule

Each link has two numbers: the round trip read on the clock at either end. If they agree around every triangle, they split into one length per link and one clock rate per node (`rates_iff_triangles`).

Linked nodes form tetrahedra that share faces. Six lengths fix the angles of a tetrahedron. Around each link, the angles of its tetrahedra should add up to 360 degrees. The shortfall is the **gap angle**. It is the twist left after going around that link.

> Add up (clock rate × length × gap angle) over all links, and subtract 8πG × (mass × clock rate) over all nodes. Small changes in any length or any clock rate must leave this total unchanged.

Changing a clock rate gives one equation per node, and changing a length gives one per link (`balanced_iff`). The node equation reads:

**8πG × mass of a node = sum over its links of half the length × the twist around the link** (`mass_is_twist`).

This is a form of the working idea "mass = twist", for the twist around links in the network. An earlier [grid test](2026-12-31-twist-gravity-grid.md) assumed that a particle fixes the twist around it. Here that is one of the rule's equations.

## What follows in weak fields

| Result | Status |
|---|---|
| Inside one tetrahedron, link delays are the same as four canonical node states. Curvature sits only in how tetrahedra fit together. | Proved, `tetra_is_canonical` |
| A link shrinks or stretches by exactly the amount set by the clock rates at its ends, up to relabelling. No number is free to adjust the ratio (GR's γ = 1). | Proved from the rule, `rate_fixes_length` |
| The light delay is twice what clock slowing alone gives, as in GR. | Proved from the rule, `light_time_is_doubled` |
| A clock rate that changes in a straight line needs no mass, on any network, even or clumped. | Proved from the rule, `straight_line_rate_needs_no_mass` |
| The clock slowing around one mass is GM/r. | Toy-model result, B-TEST-004-30 |

The proofs from the rule use two properties of the gap angles that are not yet proved in Lean: their response to length changes is symmetric, and flat relabelling does not change them. Both hold in the runs to within a few parts in 10 billion.

## Simulation: one mass (B-TEST-004-30)

Mass at one node, clocks compared with the outer edge, nothing fitted. The flat starting labels choose the links and the starting lengths.

| Network | Nodes | Size of slowing / GR | Scatter about 1/r | Curvature across (GR 2) | Curvature along (GR -1) | Scatter with equal spreading |
|---|---|---|---|---|---|---|
| Even | 1,400 | 0.99 to 1.00 | 4% to 6% | 1.73 to 2.19 | -0.92 to -1.13 | 20% to 22% |
| Even | 5,000 | 1.00 | 3% | 1.93 to 2.10 | -0.96 to -1.00 | 13% to 17% |
| Even | 14,000 | 1.00 | 1.5% | 1.93 | -1.04 | 8% |
| Clumped | 1,400 | 0.93 to 1.02 | 6% to 10% | 1.96 to 2.22 | -0.87 to -1.00 | 22% to 29% |
| Clumped | 5,000 | 0.97 to 1.00 | 3% to 5% | 1.92 to 2.05 | -0.93 to -1.03 | 13% to 17% |
| Clumped | 14,000 | 0.98 | 2% to 4% | 1.92 to 2.02 | -0.98 to -1.07 | 11% to 14% |

Three seeds for the two smaller sizes, one (even) or two (clumped) for the largest. Curvature is in units of GM/r³, averaged over the shell from 0.2 to 0.6 of the radius. In narrower shells it scatters more.

- **Why clumping stops being a problem.** "Equal spreading" passes a mass's effect equally along every link, as earlier tests did. It counts links. The rule here weights each link by the lengths around it, so a dense clump does not count extra.
- **Not tied to one link pattern (B-TEST-004-31).** With 25% of the tetrahedra rearranged, the size stayed at 1.00 and the scatter at 2.6%.
- **Several masses.** In weak fields effects add, so two masses need nothing extra. This follows from the equations and was not run separately.

## Beyond weak fields

- **Second order in the field (B-TEST-004-32).** In empty space around a mass, GR's second-order term is 0.5. The runs gave 0.11 with 300 nodes, 0.37 and 0.56 with 1,200, and 0.43 with 2,900. Less regular networks gave 0.29 to 0.37 at 1,400 to 2,800 nodes, and no usable value at 370. This moves toward GR but does not confirm it.
- **The full equations did not settle (B-TEST-004-33).** Solving for all lengths at once failed beyond first order. Moving a node without changing the space is a free choice only when the space is flat. With curvature that freedom is only approximate, a [known property](https://ar5iv.labs.arxiv.org/html/0905.1670) of Regge calculus. The mismatch fell from 5% to 0.5% of the second-order terms between 300 and 2,900 nodes.

## Where it fails or stays open

1. **The rule is imported.** The total is chosen because it gives GR. Nothing in the model yet says why links should obey it.
2. **Three dimensions are put in.** The links must form tetrahedra that share faces. The same rule works for patterns of other dimensions, so it cannot pick three.
3. **The runs started from flat labels.** Points in flat space chose which nodes link and the starting lengths, and then the rule set the changes. The project's premise is that space should be built from the network alone, so this test does not meet it. The rule itself uses only links, lengths and clock rates.
4. **Extra links have no rule.** A link outside the pattern of tetrahedra has a delay that nothing fixes. Each one needs its own condition.
5. **The network does not settle into it by reducing anything.** Lengths sit at a balance point that is a minimum in some directions and a maximum in others (100 one way, 479 the other, in a 186-node network, B-TEST-004-33). "Near equilibrium" needs another meaning here.
6. **Empty regions still need nodes.** These nodes had no mass. If every particle has mass, the network as a whole is not static, as in GR's cosmology.
7. **Not covered:** moving and spinning masses, gravitational waves, horizons. These need separate delays each way and links between clock ticks.

## Assumptions and free numbers

| | Option B | Option C |
|---|---|---|
| Stored | Two numbers per link; one length per link and one rate per node once clocks agree | One state per node, at least two internal numbers in use |
| Free constants | One: G | One: G, plus a circling rate that drops out |
| Link pattern | Tetrahedra that share faces | Only near nodes linked, or every path added with a phase |
| Clock slowing and stretch of space | Both follow from one rule | Both follow from one speed, if the phase moves at the speed of light |
| 1/r around a mass | Follows from the rule, clumped too | Assumed (v² = 2GM/r) |
| Several masses | Add up in weak fields | Need phases that keep changing |
| Strong field, one mass | Not confirmed | Exact |
| Why three dimensions | Not explained | Not explained |
| Change to canonical Lean | Large: the delay becomes basic | Smaller: links stay differences of states |

Assumptions of B: (1) two echoes per link; (2) they agree around triangles; (3) links form tetrahedra that share faces; (4) the rule above; (5) mass enters as mass × clock rate; (6) in the proofs, the two gap-angle properties.

## What would change in the canonical Lean

`Herm2.sub` defines a link as the difference of two node states. Option B keeps that inside each tetrahedron and drops it for the network as a whole. The canonical file would need a link delay as basic data, the pattern of tetrahedra, and the rule. None of this is adopted.

## Recommendation

Keep C as the main line and use B's rate equation (`rate_equation`) inside it. C's circling speed satisfies v² = 2 × the clock slowing in weak fields, so the equation that gives 1/r here can set v². That would test C's largest assumption. It leaves open why the network obeys the equation.

## What would count against this

- Clock slowing that does not approach GM/r as nodes are added, on clumped networks as well as even ones.
- A second-order term that stops short of 0.5 as nodes are added.
- A network that fits the model's other rules but has no pattern of tetrahedra that share faces.

## Related work

- [Glickenstein](https://ar5iv.arxiv.org/html/0906.1560) defines node curvature as a sum over links of a length times the gap angle, and studies how it changes under this kind of stretch.
- [Bahr and Dittrich](https://ar5iv.labs.arxiv.org/html/0905.1670) show that curved solutions of Regge calculus lack the exact freedom to move nodes.
- In this repo, open [PR 26](https://github.com/redbeard-26/project-barbarosa/pull/26) treats when clock offsets close around loops, and open [PR 28](https://github.com/redbeard-26/project-barbarosa/pull/28) treats second-order clock slowing. Neither is used here.
