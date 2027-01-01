# Option D: twist carried by frame changes

2027-01-01. AI-run, no independent review. Proposal only: the [canonical Lean](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) is unchanged. Questions Q01, Q03, Q04; B-003 (#3) and B-006 (#9). Tests B-TEST-004-40 and 004-41. [Lean proposal](../../formal/proposals/2027-01-01/link_twist/README.md), [scripts](../../experiments/link_twist/README.md).

Option D is one of the ways a network can hold curvature that were listed in B-TEST-004-18: each link carries its own rotation or tilt. Option C is [states in internal dimensions](2027-01-01-option-c-internal-dimensions.md). Lean anchors: `Herm2.sub` (canonical), and `Link.frame`, `Link.carry` and `MassTwist.group_rule_is_energy` (proposals from [network twist](2026-12-31-network-first-twist.md)).

## Summary

- **D works for weak gravity around masses at rest, without a grid.** With twist = k x energy, and k set to GR's strength, random networks gave GR's curvature within 4% and its clock slowing within 1%. Clumped networks worked too.
- **One part of the start is still flat 3D.** The groups and the starting link lengths came from random points in flat 3D space. The solver then finds the curvature by changing the link lengths. So the test shows how mass curves a network that is already three-dimensional. It does not show where such a network comes from.
- **It works only after two changes.** The frame changes must sit between small groups of nodes, not on links between single nodes. The twist must also be counted times link length.
- **The rule gives all of GR if every observer may use it.** In a smooth 3+1 dimensional space, "twist = k x energy, as read by every moving clock" is Einstein's equation.
- **D supplies the main thing option C assumes.** Applied to C's circling numbers, the same rule gives v² = 2GM/r.
- **Nothing forces k to be nonzero.** D does not explain why gravity exists, or why space has three dimensions.
- **D is best seen as a law, not as a rival place to store curvature.** Once small groups close, the delays already fix the twist, as in option B.

## 1. How twist enters the echo delay

| Way | Result |
|---|---|
| Delay on one link, with a rotation on that link | Echo is unchanged (`rotation_hidden_from_echo`, with `Link.frame_keeps_det`) |
| Delay on one link, with a tilt on that link | The two ends read the flash differently, by a factor t² (`tilt_seen_by_echo`). This is a clock-rate difference. |
| Carry a node's state through the frame change, then subtract | Echoes change, but so do delays when all states shift together. The canonical `Herm2.sub` does not allow that. Rejected. |
| Require small groups of nodes to fit together without a gap | Twist and delays fix each other. **Used here.** |

**Three nodes cannot hold twist.** If the three sides of a triangle fit together as read from each corner, and the corners are not in a line, the leftover rotation is trivial (`closed_triangle_no_twist`, proved for rotations). So rotations on node-to-node links cannot give curvature when triangles close.

**Where twist can live.** Take groups of four linked nodes. Inside a group, each node has one canonical state and links are plain differences. Two groups that share three nodes are joined by a frame change. Going around a link, through all the groups that share it, can leave a rotation. That leftover is the twist, and it can be computed from the echo delays of the links.

## 2. The rule

For each node:

**half the sum, over its links, of (link length x leftover twist) = k x energy, with k = 8πG**

- **Link length is needed.** Without it, the gravity of equal masses varied by 10% to 33% from place to place in the same network. With it, by 1% or less.
- **For every moving clock.** The same rule, read by clocks moving in every direction, fixes all ten components and not only the energy one (`rule_for_every_clock`). In a smooth 3+1 dimensional space that is Einstein's equation. This is known: "Curvature equals energy density, and the equality must hold in all frames" ([source, section 7](https://arxiv.org/pdf/gr-qc/0401099)).
- **No separate light rule or least-twist rule is needed.** The earlier grid work used both.

## 3. Test without a grid (B-TEST-004-40)

**Setup.** Random nodes in groups of four. The solver is given which nodes form groups and the link lengths of a network with no twist. It solves for changes in link lengths and clock rates. It is not given node positions. Positions were used to create each starting network and to label the results. k is set to 8πG, and nothing is fitted.

The link equation used is the standard one for this kind of network (Regge calculus). It is the discrete form of the rule for moving clocks. That step is taken from the known theory and not proved here.

**One mass**, three random networks of each kind, about 6,000 nodes, 8 mass positions in each

| | GR | Even networks | Clumped networks |
|---|---|---|---|
| Curvature across, in GM/r³ | 2 | 1.98 to 1.99 | 1.96 to 2.03 |
| Curvature along | -1 | -1.00 to -1.02 | -0.97 to -1.01 |
| Clock slowing, in GM/r | 1 | 1.00 | 1.00 to 1.01 |
| Power of the clock fall-off | 1 | 1.00 to 1.02 | 0.94 to 1.03 |

- **Single readings scatter more than these averages.** The spread between mass positions was up to 0.08 in curvature.
- **Two masses at right angles** (12 networks): 0.92, 1.05, -1.97, each with an error of about 0.1. GR gives 1, 1, -2. Single networks scatter widely.
- **Clock slowing and the stretching of space came out equal.** This was not put in as a separate condition. In three small networks the rules fixed the twist and clock rates uniquely. The only freedom left was relabeling nodes.
- **Control, with no mass:** twist is zero to rounding error.
- **Control, equal spreading over links:** the power ranged from 0.74 to 1.27 on clumped networks. Counting length and angle is what makes clumping harmless.

**Least squared twist did not do this job.** With the node rule and no clock rates, it gave curvature across of 0.9 to 1.7 in three small networks, where GR gives 2. I did not find out whether the small size or the rule is the cause.

## 4. Do tilts work as rotations do?

They work in the balance equations, but not in every earlier result.

| | Rotations | Tilts |
|---|---|---|
| Seen in a single echo | No | Yes, as a clock-rate difference |
| Total around a mass at rest | k x energy | Half of that (`tilt_is_half_rotation`). The earlier grid fit gave 0.497. |
| In empty space | Totals zero | Each tilt is minus the rotation of the loop across it (`empty_space_tilt_rotation`) |
| Can rest at discrete values | Yes, shown earlier | No (`no_discrete_resting_tilt`) |
| Sign of squared twist | Negative | Positive (`twist_size_has_no_floor`) |

- **Least squared twist fails with tilts.** The frame-independent size has both signs, so it has no lowest value.
- **A simpler statement exists.** For empty space, the tilt and rotation parts of the leftover 2x2 matrix are tied by a factor of i. This is a known form of Einstein's equation ([Plebanski, sections 1.2 and 1.3](https://arxiv.org/pdf/0904.0423)). It fits the model's 2x2 complex matrices, and could be the way to state D in Lean.

## 5. Does anything force k to be nonzero?

No.

- The rule holds for any k, for every clock (`every_k_allowed`), as it did for grouping alone (`MassTwist.every_strength_allowed`).
- What the assumptions do give is that k is the same for all matter.
- **If mass is defined as twist, k is nonzero by definition.** The open question then changes: why does the mass measured by twist match the mass measured by clock ticks? The ratio sets a length, the Planck length. Nothing in the model gives its value.

## 6. What D does for option C

Option C assumes v² = 2GM/r. I put C's own formula into the node rule (B-TEST-004-41, computer algebra). The twist seen by the clock is (r v²)' / r², where the prime means change with r. So:

- where there is no energy, r v² is constant, which gives v² = (constant)/r
- the constant is 2GM when k = 8πG
- all other components are then zero as well

This removes C's assumption 4 and replaces it with D's rule. It still assumes one round, unchanging mass and C's light-speed phase.

## 7. Comparison

| | C | D |
|---|---|---|
| What is stored | One state per node, with at least two internal numbers | One state per node in each group, and a frame change between groups |
| Curvature around one mass | Exact | Weak field in simulation. Exact only through the smooth-space argument. |
| Two masses | Right, if the circles do not interfere | Right within about 0.1, with no interference |
| Clock slowing | Exact | Within 1%, weak field |
| Strength and shape of gravity | v² = 2GM/r is assumed | The shape follows from the rule. k is free. |
| Clumped networks | Fails so far with equal spreading | Works |
| Fits the canonical link | Yes | Only inside a group |
| Three dimensions | Assumed | Assumed, through groups of four |

**Assumptions D adds**

1. Nodes come in groups of four that share triangles. This is what puts in three dimensions.
2. Each group closes with no gap.
3. Groups are joined by rotations and tilts.
4. Twist is counted times link length.
5. Twist = k x energy, for every moving clock. This includes the earlier grouping assumptions.

**Free numbers:** one, k. Link lengths and frame changes describe the state of the network. They are not constants.

## 8. Where it fails or is untested

- **Three dimensions are put in** by the groups of four. The model's rules do not yet say which nodes form groups.
- **Far links.** A direct link between distant nodes belongs to no group, so it would not see the Sun. Option C's lensing test (B-TEST-004-22) suggests an answer: add the light of every path, with a phase on each link. That has not been tried with D.
- **Strong fields, moving masses, spin, gravitational waves and light bending** were not simulated.
- **A constant background energy** is allowed by the rule and not explained.
- **Twist as mass inside a particle** is not connected to this yet. Here energy makes twist. Nothing shows that a particle's energy is twist.

## 9. What would change in the canonical Lean

`Herm2` and `Herm2.sub` can stay as they are inside a group. Two things would be added: a state for each node *in each group*, and a `Link` frame change between groups. This is a smaller change than giving every node-to-node link its own frame. It is a proposal and needs the model owner's decision.

[TwistGravity.lean](../../formal/proposals/2027-01-01/link_twist/TwistGravity.lean) has 15 theorems. All compile under Lean 4.15.0 with no `sorry` and only the three standard axioms ([receipt](../../formal/proposals/2027-01-01/link_twist/receipts/check-output.txt)). It was compiled against a subset of Mathlib, not in a full package build. Lean does not yet contain the definition of leftover twist around a shared link, or a proof that the discrete link equation follows from the rule for moving clocks.

## Next step

Combine D's rule with C's states: keep C's node states, drop v² = 2GM/r, and let the node rule set v². **Pass:** v² within 5% of 2GM/r, and curvatures within 10% of 2 : -1 : -1, on even and clumped networks. **Fail:** no circling pattern satisfies the rule at two or more masses.

## To reproduce

Python 3 with numpy, scipy and sympy. Run from [experiments/link_twist](../../experiments/link_twist/README.md), which also has the saved output.

    python3 run_gridless.py 6000 even 1       # also clumped, and seeds 2, 3
    python3 run_solutions.py 420 0            # seeds 0, 1, 2
    python3 run_two.py 0                      # also 3, 6, 9
    python3 check_rule_on_circles.py

The method for networks of this kind is Regge calculus ([review](https://arxiv.org/pdf/1812.06193)). D's gravity here is that known method, reached from twist = k x energy. The agreement with GR is therefore expected, and is not a new prediction.
