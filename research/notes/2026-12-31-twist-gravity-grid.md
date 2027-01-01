# Mass as twist on a grid: comparison with weak-field GR (31 December 2026)

## Linkage record

- **Questions and tests:** Q01, Q03, Q04, Q12, Q20; B-003 (#3) and B-006 (#9); B-TEST-004-16 (mass as total leftover twist), B-TEST-004-17 (twist carried by 2x2 matrix links).
- **Lean anchor:** [repaired formulation](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) (unchanged by this work). Declarations are named in the text.
- **Model status:** outside-model proposal and toy evidence. Nothing here amends the canonical model.
- **Review:** AI-run. No independent agent or human has reviewed it.
- **Nearest Lean statements:** `positivity_boundary_pins_GR` (the case lambda = 1/2) and `Herm2.emergent_3D_radar_pythagorean` (flat patch). The Lean has no twisted links, so these simulations assume something the canonical model does not contain.
- **Failure criterion:** curvature falling other than as 1/r^3 with a 2 : -1 pattern, or light bending that does not approach GR as the grid is refined.

These tests place links on a near-flat 3D grid. They check the large-scale picture after 3D space exists and say nothing about where 3D comes from.

# Part 1. Rotations only (B-TEST-004-16)

## Setup

- Point particles with no interior, well separated, at rest.
- A near-flat cubic network, 64³ cells. Each link carries a small rotation (three numbers). Small twists only, so rotations add.
- Leftover twist: the rotation that remains around a closed loop of links.
- Mass: a particle fixes the total leftover twist at its position, summed over the three perpendicular loop planes.
- Settling: all links adjust to the smallest total squared leftover twist.

No distance law and no direction pattern is put in.

## Result

| Quantity outside one particle | Network | GR (static, weak field) |
|---|---|---|
| Fall-off of curvature with distance r | r^-2.996 | r^-3 |
| Curvature along the line, relative to across it | -0.50 at r = 4 to -0.53 at r = 11 | -0.5 |
| Size, for the particle's total twist, no fitting | 0.95 to 1.01 of GR | 1 |
| Two particles | Curvatures add (difference about 1e-12) | Add in weak field |

- Control: a particle twisted about one axis only gives a direction-dependent, magnet-like field, not gravity. The total over all three planes is what works.
- Values are averages over all directions. The cubic grid causes a spread of 7% to 24% between directions, smaller farther out. The drift of the ratio at large r is consistent with the periodic box.
- The grid spreads a particle's twist into adjacent cells. The size comparison uses the total within 3.5 cells.

## Why it works

For matter at rest, one of Einstein's equations says the total spatial curvature at a point is set by the energy density there: (sum of the three sectional curvatures) = 8πGρ. "Mass = total leftover twist" is that equation in network form. With twist that settles as smoothly as possible, the total vanishes in empty space, and the 1/r³ fall-off and 2 : -1 pattern follow. This is known physics recovered from the rule, not a new prediction.

## Limits

- The network is a 3D cubic grid near flat. Neither dimension nor the grid is derived.
- "Mass = total twist" and "least squared twist" are chosen rules.
- Only space is curved here. Clock slowing, ordinary attraction and light delay were not computed.
- Static, weak field only. Least squared twist is not GR's own rule, and moving or strong sources could differ.

Run `python3 grid_twist.py 64` (about 20 s).

# Part 2. 2x2 matrix links with rotation and tilt (B-TEST-004-17)

Run `python3 grid_matrix_links.py 96` (about 5 s).

## One object for every part

| Part | 2×2 matrix | Already in the repo |
|---|---|---|
| Light link | ψψ†, determinant 0 | Yes, Q03 |
| Particle | Sum of light links, P. Mass² = det P | Links yes; this reading is new here |
| Displacement along a link | Hermitian Δ, distance from its determinant | Yes, Q03 and Q04 |
| Twist of a link in space | Rotation U: turns one particle's view into its neighbour's | New. The repo allows each particle its own frame but does not use it |
| Tilt of a particle's link to its own next tick | Hermitian T = exp(a·σ/2) | New |
| Leftover twist | Ordered product of the link matrices around a loop | New |

A link is therefore twisted (it holds U or T) and carries twist (a light link crossing it becomes Uψ or Tψ, and the products give the twist of any longer path).

## Clock speed

For a group of light links with total P: clock speed = √det P / (½ tr P), spatial speed = |traceless part| / (½ tr P). Their squares always add to 1.

| Winding angle around the tube | Clock speed | Spatial speed |
|---:|---:|---:|
| 0° (straight photon) | 0 | 1 |
| 30° | 0.500 | 0.866 |
| 60° | 0.866 | 0.500 |
| 90° (circling in place) | 1 | 0 |

This is the statement that a photon has only spatial speed and no clock speed. It is exact algebra and agrees with special relativity.

## Gravity test

Rules:

1. A particle's P sets the total leftover twist at its position. At rest P = m·I, the same in every direction.
2. Links settle to the least squared leftover twist.
3. Light rule: in empty space, a light link in any direction gets no net focusing from the loops around it.

| Check | Result | GR |
|---|---|---|
| Tilt total relative to rotation total, fitted from the light rule | 0.497 | 0.5 |
| Focusing left over in empty space (5 to 16 cells) | 2.2% of the rotation part alone (6.2% on 48³) | 0 |
| Clock tilt around the mass | r^-1.98, size 0.96 to 1.01 | r^-2 (clock slowing as 1/r) |
| Light bending from rotation alone, b = 4 to 16 | 0.544 to 0.517 | 0.5 |
| Light bending from tilt alone | 0.499 | 0.5 |
| Light bending, both | 1.039 to 1.016 | 1 |

Bending was found by multiplying the 2×2 matrices along the path and applying the product to ψ. GR's value was computed for the same periodic box.

Rotation and tilt bend light equally because, to first order, they act identically on ψ. The factor of two, which the repo puts in through its adjugate rule, comes here from the light rule.

Displacements: with twisted links, displacements add up around a loop only after each is turned into a common view. Letting the displacements adjust absorbs all but 10.8% of the mismatch beyond 4 cells, 5.7% beyond 8 and 4.1% beyond 12. The decline is consistent with a grid effect, but this was not shown to vanish.

## Limits

- The light rule is essentially GR's empty-space equation (R_kk = 0 for every light direction k). It is natural for 2×2 light links, but it is an input. The result is consistency with weak-field GR, not a derivation.
- "P sets the leftover twist" is assumed. How a closed loop of light links produces it was not modelled.
- Near-flat 3D cubic grid, one particle at rest, weak twist. Strong gravity, motion and waves were not tested.
- Rotation and tilt orientation conventions were set so that positive mass focuses light in both. The light rule is consistent with that choice.
