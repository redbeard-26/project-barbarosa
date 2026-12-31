# Network-first gravity tests (2026-12-31)

Scope: Q04 (gravity), with input from Q03. Base revision: `55dc2fd`; the tested source script is unchanged since `977ef23`. AI-assisted; no independent human review. Code, commands, seeds and output: [`experiments/network_gravity`](../../experiments/network_gravity/README.md). All lengths and couplings are toy units.

None of these tests derives general relativity (GR).

| ID | Question | Finding | Status |
|---|---|---|---|
| B-TEST-004-10 | Why does the chord delay miss GR's logarithm? | Simulation setup: long links, a wide averaging tube and an absorbing diagonal. With all three changed, R² is 0.9994 for the logarithm and 0.880 for a straight line | Toy-model result |
| B-TEST-004-11 | Does that match survive clustered points? | The same mass gives delays that differ between paths by up to 121% (standard deviation / mean) | Toy-model result |
| B-TEST-004-12 | Do link counts alone give 3D space and GR's 1/r? | No. 3D comes from the three-number states. Extra links change outside distances as about 1/r³ | Refuted for the rules tested |
| B-TEST-004-13 | Do small disturbances of a settled network leave a 1/r effect on distance? | No. They travel at a constant speed and leave a 1/r³ change | Refuted for the rule tested |
| B-TEST-004-14 | Do shared clock rates give GR's weak-field clock pattern? | Yes, but only if mass acts as a standing drain on clock rate. Sharing rates alone gives nothing | Toy-model result, conditional |

## Working premises

These are the project's current modelling choices, not results:

- Particles are the nodes. There is no separate background network.
- Space is the best-fit description of the network and should already contain curvature.
- As a simplification, particles are identical and mass is counted in links.
- Particles stay near equilibrium. Rearrangements are small perturbations moving through the network.

B-TEST-004-10 and 004-11 place points in flat 3D space first, so they describe the existing simulation rather than these premises. 004-12 to 004-14 also use three-number labels to decide which particles link, so they do not derive dimension.

## B-TEST-004-10: light-delay refinement

Five or fewer seeds, impact parameters 3.2 to 0.4. Links were shortened from 1.35 to 0.135 with neighbours per link length held fixed, so N rises to 1.87 million.

| Setup | Link | Seeds | R², GR log | R², line | Delay growth |
|---|---:|---:|---:|---:|---:|
| Source script, seed 42 | 1.35 | 1 | 0.848 | 0.994 | 2.72 |
| Source rules | 0.2 | 3 | 0.978 | 0.886 | 103 |
| No sink, source tube | 0.2 | 3 | 0.954 | 0.973 | 4.61 |
| No sink, uniform path average | 0.2 | 3 | 0.9994 | 0.880 | 6.36 |
| No sink, uniform path average | 0.135 | 1 | 0.9992 | 0.878 | 6.50 |
| Exact 1/r, same box and clock | none | n/a | 0.9988 | 0.872 | 6.60 |

- The pure logarithm grows 3.15 times. The proper target here is 6.60, because the script subtracts Alice's clock slowing and the box edge is held at zero.
- The tube exp(-slack/0.30) makes a line fit better even for an exact 1/r potential (0.970 against 0.957).
- The 80th-percentile diagonal screens the potential over about two link lengths. Shortening links alone therefore cuts off distant delays.
- The delay growth reaches 90% of GR's only beyond about three link lengths from the mass.
- The uniform average and loss-free interior are changes to the model and need their own justification. The factor of two still comes from the assumed adjugate rule.

The passive-probe shortcut used here reads 6.3% to 8.3% above the source's dense code on the seed-42 network.

## B-TEST-004-11: clustered points

Links 0.25, uniform path average, no sink, six paths per row. Clump density is the peak density one clump adds, relative to the average.

| Clustered fraction | Clump radius | Clump density | Mean R², log | Scatter between paths at b = 0.4 |
|---:|---:|---:|---:|---:|
| 0 | n/a | n/a | 0.999 | 3% |
| 0.5 | 0.3 | 2 | 0.989 | 14% |
| 0.8 | 0.3 | 3 | 0.975 | 28% |
| 0.5 | 1.2 | 2 | 0.968 | 76% |
| 0.8 | 1.2 | 3 | 0.937 | 121% |

For fixed-length links the local conductance scales as density squared, so the effective strength of gravity varies with crowding. The clumps' own gravity is left out.

## B-TEST-004-12: link counts alone

281,494 identical particles, 30 equal links on average, three seeds. Mass is a neighbourhood in which every pair is linked.

- Random links, and links that favour well-linked particles, reach nearly every particle in about four steps, so no finite dimension appears. Links between particles with nearby states give a dimension of 2.9 to 3.0, inherited from the three-number labels.
- With distance as the fewest links, pairs beside the mass see no change. Paths through it are 2.1 to 2.7 links shorter, whereas GR makes light take longer.
- With distance from all indirect paths, the change falls as r^-2.8 to r^-3.1. If the mass gives up half its outside links, it falls as r^-3.2 to r^-3.3. GR gives 1/r.

## B-TEST-004-13: disturbances of a settled network

157,219 particles, three seeds. Links start at rest and act as springs, particles have equal inertia, and a cluster gains extra links that pull its members together.

- The disturbance travels at constant speed (arrival time against distance is linear, R² 0.999).
- The lasting change in relative distance falls as r^-3.0 to r^-3.1, because internal pulls cancel at a distance.
- Each particle keeps one 2×2 state, so the settled distances still embed exactly in flat 3D space. This mechanism cannot produce curvature.
- A steady push on the cluster's clocks shifts clock readings as 1/r. That is a fixed offset, which the project's echo rule cancels. It is not a rate change.

## B-TEST-004-14: shared clock rates

65,910 particles in a ball of radius 12, three seeds. Particles in an outer shell are held at rate 1. Let N be a particle's clock rate.

| Rule | Settled result |
|---|---|
| Each clock moves to the average rate of its linked neighbours; the cluster has extra links | Every rate stays equal. No gravity |
| Same, and the cluster starts 10% slow | The slowness spreads out and disappears: about 1e-6 is left after 3,000 steps |
| The cluster is held 10% slow from outside | 1/r pattern, but its strength per particle falls about threefold as the cluster grows from radius 1 to 2. Strength follows size, not mass |
| Each extra link drains its particle's rate by a fixed fraction (1e-4) | 1/r pattern, R² 0.9989 to 0.9997. Strength per link is constant to about 1%, whatever the link count or cluster size |
| Every link drains, not only extra ones | The mass's effect is cut off at a range set by the drain. Drains of 1e-3, 1e-2 and 1e-1 give ranges of about 8, 2.9 and 0.95 link lengths. Rates also fall everywhere, even far from the mass |

**Relation to GR (established).** For a static spacetime, GR requires D²N = 4πG(ρ + 3p)N, where N is the rate of a static clock (the lapse) and D² is the spatial Laplacian. Outside matter this is D²N = 0, the continuum form of "each clock rate is the average of its neighbours'". The drain rule has the same form as the equation with matter, on flat space. The averaging rule and the drain are inputs here. The result shows consistency with GR, not a derivation.

**Light.** If crossing a link takes a fixed number of local ticks, the delay past the mass follows the logarithm (R² 0.998 to 0.9996, against 0.94 to 0.95 for a line). Its size is 0.50 to 0.53 of GR's, for the mass measured from the clock pattern. Half is expected when only clocks are affected and space stays flat. The other half needs spatial curvature.

**Fit to the continuum.** The measured strength is 10% to 14% above the mean-field estimate, which ignores randomness in the links.

**Failure criterion.** The mechanism fails if the model cannot supply a drain that is proportional to mass, persistent, and negligible for the ordinary links of space.

## Open

1. A reason within the model for links to drain clock rate, and for only the excess to count. Extra links relative to equilibrium is one possible reading, not derived.
2. Spatial curvature. One fixed 2×2 state per particle always gives flat space, so distances must come from something else, such as echo times.
3. Sensitivity to crowding. The clock-rate rule uses the same fixed-length links as 004-11 and was not tested with clustered particles.
4. How fast changes in clock rate travel. Simple averaging spreads them like heat, not at a constant speed.
5. A network whose links are not chosen with three-number labels.
