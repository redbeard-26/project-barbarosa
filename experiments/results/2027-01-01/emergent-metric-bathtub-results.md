# Emergent Metric Bathtub Suite Results (2027-01-01)

- **Script:** `experiments/emergent_metric_bathtub_test.py` (fixed seed `20270101`, re-verified locally)
- **Questions:** Q01 (3D flat-patch geometry), Q02 (watch-zero gauge invariance & causal arrow), Q04 (metric dressing / lensing boundary)
- **Overall Verdict:** **PARTIAL** — Gates 1, 2, and 4 pass cleanly after fixing a Grassmannian projector einsum shape bug and applying an 8-line observer-locality patch (`-d_in_ev` instead of `d_out_ev`). **Gate 3 does NOT produce a bathtub minimum with a macro curvature rise** — `Xi(ell)` decreases monotonically from `0.2510` (`ell = 0.85`) to `0.1771` (`ell = 5.80`) because all 220 clocks saturate the box by `ell = 4.40`.

## 1. Fixes Applied Relative to Unpatched Baseline

1. **Grassmannian projector einsum fix (`relax_grassmannian_patch`):** Replaced `"ima,imb->imab"` (shape `220x6x2x2`) with the `M x M` projector `"ima,ina->imn"`, `"ij,jmn->imn"`, and `"imn,ink->imk"`.
2. **Dead slack line audit (`chord_link_dressing_matrix`):** Removed an overwritten line that computed `mu[i,j] + mu[j,k] - mu[i,k]`, keeping the verified `mu[i,k] + mu[j,k] - mu[i,j]` form.
3. **8-line observer-locality patch (`evaluate_window_metric`):** Captured `tau_a_recv, d_in_ev = solve_forward_null_batch(...)` and read the Bloch arrival direction strictly inside Observer A's own detector via `n_hat = -bloch_direction_batch(d_in_ev)` rather than `bloch_direction_batch(d_out_ev)`.

## 2. Gate-by-Gate Summary (Unpatched `d_out` vs. Patched `-d_in`)

| Metric | Unpatched (`d_out`) | Patched (`-d_in`) | Outcome |
| --- | --- | --- | --- |
| Gate 1 (`ell = 1.80`) Uncondensed Haar `C^12` Soup `Xi` | 0.9905 | 0.9846 | Both ~0.99 (failed flat-patch fit) |
| Gate 1 (`ell = 1.80`) Condensed Local-Rank-4 `Xi` | 0.9518 | 0.2000 | 4.76x lower breakdown (PASS) |
| Gate 1 (`ell = 1.80`) Rank-(1,3) Gram capture (Soup vs. Condensed) | 86.86% vs. 99.87% | 86.86% vs. 99.87% | Unchanged (chart-independent) |
| Gate 2 `max |Delta g_munu|` under `+/-50,000` watch shift | 1.24e-11 | 1.87e-12 | 6.6x tighter gauge invariance (PASS) |
| Gate 2 `max |Delta g_munu|` from 10 `+i*Gamma` absorbers | 0.0031 | 0.0005 | 6.2x tighter outlier rejection (PASS) |
| Gate 4 (`ell = 1.65`) Quiet Exterior `g_00` | +0.0939 | +0.9997 | Minkowski limit recovered (PASS) |
| Gate 4 (`ell = 1.65`) Quiet Exterior `-1/3 Tr(g_ab)` | +0.0932 | +0.9999 | Minkowski limit recovered (PASS) |
| Gate 4 (`ell = 1.65`) Quiet Exterior `max|g_0a|` | 0.0036 | 0.0004 | 9.0x lower cross-term noise (PASS) |
| Gate 4 (`ell = 1.65`) Near-Mass Defect `g_00` | +0.1099 | +0.9815 | Time-dilation dip `-0.0182` |
| Gate 4 (`ell = 1.65`) Near-Mass Defect `-1/3 Tr(g_ab)` | +0.0420 | +1.0036 | Spatial shift `+0.0037` |
| Gate 4 (`ell = 1.65`) Near-Mass Defect `max|g_0a|` | 0.0135 | 0.0218 | 54.5x above exterior cross-term |

## 3. Gate 3 — Scale-Dependent Breakdown Curve `Xi(ell)` (Negative Result)

| Window `ell` | Clocks `m` | Unpatched `Xi(ell)` | Patched `Xi(ell)` | Rank-(1,3) Gram % | Label in Script |
| --- | --- | --- | --- | --- | --- |
| 0.55 | 3 | 1.0000 | 1.0000 | 0.00% | Micro (<4D span) |
| 0.85 | 19 | 0.8622 | 0.2510 | 99.73% | Micro grain fuzz |
| 1.25 | 58 | 0.9254 | 0.2270 | 99.65% | Meso manifold valley |
| 1.75 | 108 | 0.9488 | 0.2026 | 99.89% | Meso manifold valley |
| 2.35 | 172 | 0.9532 | 0.1900 | 99.77% | Meso manifold valley |
| 3.20 | 214 | 0.9599 | 0.1814 | 99.72% | Macro curvature rise |
| 4.40 | 220 | 0.9607 | 0.1814 | 99.79% | Macro curvature rise |
| 5.80 | 220 | 0.9508 | 0.1771 | 99.86% | Macro curvature rise |

**Honest negative:** No macro curvature rise occurs in the patched run. After leaving the underdetermined micro regime (`m = 3` at `ell = 0.55`), `Xi(ell)` decreases monotonically to `0.1771` (`ell = 5.80`), with a brief plateau at `0.1814` across `ell = 3.20–4.40`. All 220 nodes are already enclosed by `ell = 4.40`, and WLS variance reduction as `m` grows outweighs the mild dressing amplitude (`max_eps = 0.21`, `theta_def = 0.52`).

## 4. Axiom Firewall Caveats & Open Weak Points

- **Canonical linkage (unchanged):** Conceptually maps to canonical Module 1 (`Oct.clock_origin_superselection`), Module 6 (`positivity_boundary_pins_GR`), and proposal Modules 15 Part 15A (`adjugate_trace_reversal_breaks_null`, `dress_null_det_formula`) and 17 (`shiftClock_interval_invariant`, `spatial_dim_eq_three`, `triangle_violation_forbids_flat_patch`). Canonical Lean files are unchanged.
- **Not derived / not tested:** Local rank-4 patch condensation is modeled numerically rather than derived from Axioms 1–3 in Lean 4. This benchmark does **not** test or confirm the Cassini PPN `gamma = 1` boundary (`lambda = 1/2`) or dark-matter lensing/superposition.
- **Near-mass noise:** Near-mass `g_00` dips `-1.82%` while `-1/3 Tr(g_ab)` shifts only `+0.37%` with `max|g_0a| = 0.0218`, too noisy to separate GR's `gamma = 1` from scalar-tensor alternatives without higher resolution and cleaner angular sampling.
- **Proposed next step:** Increase `N` and defect curvature gradient (avoiding saturation at `m = 220`) to test whether a genuine macro breakdown rise emerges in Gate 3.
