# Project Barbarosa — Unified Link Duality Proposal (2027-01-01)

**Status:** `DRAFT` — Pure Lean 4 core proposal compiled under Lean 4.15.0, no independent review. No canonical files (`AxiomFirewall.lean`, `EmergentSpace.lean`, `LinkObject.lean`, Modules 9–26), PR #16, or Q01–Q21 PRs (#18–#26) are modified.

## Corrections (2027-01-01)

- `scalar_clock_is_timelike` did not compile as first merged. A one-line change fixes it, and all 14 theorems now compile under Lean 4.15.0 ([receipt](../../formal/proposals/2027-01-01/internal_dimensions/receipts/check-output.txt)).
- The first curvature witness had sides 3 and diagonals 4. Those distances fit in flat three-dimensional space (`LinkDuality.sides3_diagonals4_flat`). It is replaced by the distances of `EmergentSpace.ring4`, with a measure that is zero in flat space.
- Links that close around a loop can still give curved-type distances when only some pairs are linked (`CurvedStates.near_links_allow_defect`). Statements below are corrected.
- In the lattice test the potential's effect on clocks and delays is an input. The ratio is read from the potential, not from echoes, and the clock slope is 1 by construction.
- A version without named nodes is in [LinkDuality.lean](../../formal/proposals/2027-01-01/internal_dimensions/LinkDuality.lean).

## Overview

Module 27 (`formal/proposals/2027-01-01/Module27_UnifiedLinkDualityProposal.lean`) explores a unified link-only representation that replaces separate primitive `Node` and `Link` records with a single `UnifiedLink` structure backed by exact integer 2×2 Hermitian algebra (`Herm2Int`) and an antisymmetric relational phase:

- **Self-links** (`src = dst`, `timelike` with `det > 0, trace > 0`, `phase = 0`): worldline proper-time clock steps.
- **Cross-particle links** (`src ≠ dst`, `null` with `det = 0, trace ≥ 0`, antisymmetric `phase`): lightcone interactions carrying relational `U(1)` phase.

## Lean 4 Proposal Structure (Pure Core, Zero `sorry` / `admit` / Custom `axiom`)

1. **Part 27A — Unified `Herm2Int` Link Algebra & Causal Classification:** Defines `Herm2Int`, `CausalClass` (`timelike`, `null`, `spacelike`, `pastOrDeg`), and `UnifiedLink`, proving `scalar_clock_is_timelike`, `nullLink345_is_null`, `phase_parity_antisymmetric_self_zero`, and `clock_duration_symmetric_double`.
2. **Part 27B — Worldline Concatenation (Module 17 / Q02):** Defines `WorldlineChain` and proves strict proper-time monotonicity (`worldline_chain_strict_mono`) and exclusion of closed timelike self-loops (`no_closed_timelike_self_loop`).
3. **Part 27C — Echo Gauge Invariance vs. 3-Link Holonomy (Modules 9/20 / Q13):** Proves round-trip echoes cancel antisymmetric single-link `U(1)` phase (`echo_blind_to_single_link_phase`), open-link phase shifts under private vertex zero-points (`open_link_phase_shifts`), and closed 3-link triangle holonomy is gauge invariant (`triangle_holonomy_gauge_invariant`) with non-vanishing witness `triangleHolonomy 2 3 (-4) = 1`.
4. **Part 27D — Node-Link Duality vs. Curvature Defect:** Proves that links formed as vertex state differences automatically satisfy zero `triangleDefect` (`state_differences_have_zero_defect`), exact closure uniquely determines the third link (`exact_closure_eliminates_third_link`), and global clock shifts cancel on link differences (`link_diff_shift_invariant`).
5. **Part 27E — Unified Witness:** Exhibits a link-only graph witness (`unified_witness_clock_slowing_and_curvature`) simultaneously carrying distinct timelike self-link clock rates (`8 < 10`) and a non-zero `midpointDefect4 1 1 2 2 = -16`.

**Axiom-Firewall audit:** Verified zero `sorry`, `admit`, or custom `axiom` declarations outside comments. Standard `#print axioms` checks are appended for kernel inspection.

## Companion Python Bridge Test (`experiments/unified_link_duality_test.py`)

Executed with `python3 experiments/unified_link_duality_test.py` (all assertions passed):

- **Lean bridge randomized trials (`n = 500`, seed `2027010127`):** `500/500` passed across `timelike_scalar_ok`, `echo_blind_to_u1_ok`, `triangle_holonomy_gauge_ok`, `exact_closure_zero_defect_ok`, `watch_shift_invariant_ok`, and `worldline_strict_mono_ok`; `null_345_ok = true`, `witness_clock_slowing_ok = true`, `witness_ring4_defect = -16`.
- **Weak-field lattice network (`11^3 = 1331`, `mu2 = 0.002`, `eps = 0.05`):**
  - `phi_at_r_2_3_4`: `{2: 0.398467, 3: 0.383900, 4: 0.377847}`
  - `tidal_triple_normalized`: `[-2.198249, 1.000000, 1.000000]` (vs. continuum harmonic `(-2, +1, +1)`)
  - `across_over_along_ratio`: `-0.454908` (vs. continuum `-0.5`)
  - `clock_slowing_slope`: `1.000000`
  - `quad_echo_defect_vs_flat`: `-2.951685e-08`
  - `max_echo_watch_shift_drift`: `2.645661e-12` (`< 1e-10`)
  - `triangle_holonomy_raw`: `0.7`, `triangle_holonomy_shift_drift`: `2.910339e-12` (`< 1e-9`)

### Parameter Counts (Real Free Parameters)

| Graph | V | E | Option B Delays | Option B + Rates | Unified Free `Herm2` | Exact-Closed `Herm2` | Null DOF (`3E`) | Gauge-Inv `U(1)` Holonomies |
| --- | -: | -: | -: | -: | -: | -: | -: | -: |
| 3-link triangle | 3 | 3 | 3 | 6 | 12 | 8 | 9 | 1 |
| 4-point diamond (`K4`) | 4 | 6 | 6 | 10 | 24 | 12 | 18 | 3 |
| 4-link ring (`C4`) | 4 | 4 | 4 | 8 | 16 | 12 | 12 | 1 |

## Provenance Note

The Drive placeholder Doc `Project Barbarosa — Unified Link Duality Proposal (2027-01-01)` (`1rxjig6ImrRAr05TYOiyqyXZmSv_wxJTvnmfYiAOzHo8`) was empty (UTF-8 BOM only, 3 bytes) when fetched; this note was compiled directly from the Drive Lean 4 proposal (`Module27_UnifiedLinkDualityProposal.lean`) and live execution of `unified_link_duality_test.py`.

## Honest Caveat

The weak-field `across_over_along_ratio` (`-0.4549`) matches `-0.5` only qualitatively due to lattice discretization and screening (`mu2 = 0.002` on an `11^3` grid). Exact `Herm2` closure (`d12 + d23 + d31 = 0`) leaves no twist around a loop. It does not by itself rule out curvature.
