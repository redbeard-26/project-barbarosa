# Project Barbarosa — Emergent Metric Scaling Sweep Results (2027-01-01)

**Script:** `experiments/emergent_metric_scaling_sweep.py`  
**Baseline Patched Suite:** `experiments/emergent_metric_bathtub_test.py`  
**Patches Preserved:**
1. Observer-locality fix: `n_hat = -bloch_direction_batch(d_in_ev)`
2. Grassmannian projector fix: `(N, M, M)` contraction `np.einsum("ima,ina->imn", u_cur, u_cur.conj())`
3. Stationary-phase `chord_link_dressing_matrix` evaluated in row chunks (`chunk_size=32`, verified max diff `5.55e-17` vs. full `(N, N, N)` formula)

**Compute / Subsampling Caps (Explicitly Logged):**
- `ell_grid = [0.55, 0.85, 1.25, 1.75, 2.35, 3.20, 4.40, 5.80]`
- `max_pairs_cap = 45,000` (deterministic upper-triangle subsampling whenever total window pairs exceed 45,000)
- `max_gram_events_cap = 360` (deterministic event subset for Lorentzian Gram `eigvalsh` whenever subsampled or `n_events > 360`)
- Baseline benchmark at `N = 220`: `16.2s` wall clock (original script), `13.6s–16.4s` (sweep script). Total sweep across 17 runs completed cleanly with exit code 0.

---

## 1. Plain-Language Takeaway & Honest Verdict

- **Overall Verdict: `PARTIAL` (U-shape confirmed under stronger defect dressing, absent under baseline weak dressing; Gate 4 Einstein ratio NOT yet confirmed).**
- **Did the U-shape show up?**
  - Under the **baseline weak dressing (`max_eps = 0.21`)**, **0 / 11** runs across `N = 220, 350, 500, 700` formed a U-shape (`Xi(ell)` monotonically decreases all the way to `ell = 5.80` as more clocks are averaged).
  - Under **moderate-strong defect dressing (`N = 350, max_eps = 0.45, theta_def = 0.72, pin_strength = 2.5`)**, the **quiet exterior stayed flat/monotonically decreasing** (`right_rise = +0.0000`, `U=False` on 2/2 seeds) while the **near-mass window bent upward** after `ell = 2.35` (`mean 0.1937 -> 0.2054`, `U=True` on seed `20270102` with `rise = +0.0204`).
  - Under **strong defect dressing (`max_eps = 0.65, theta_def = 0.90, pin_strength = 3.5`)**, **4 / 4** runs (`N = 350, 500`) formed a clear U-shape (`right_rise = +0.0292` to `+0.0741`, interior minimum at `ell = 1.25–2.35`).
- **Did far-away space stay flat?**
  - At **meso scale (`ell = 1.65`)**, yes: quiet exterior stays dead-flat Minkowski (`g_00 = +0.9968` to `+0.9999`, `-1/3 Tr(g_ab) = +0.9975` to `+1.0006`) and off-diagonal noise shrinks cleanly as `N` grows (`max|g_0a|: 0.0008 -> 0.0004 -> 0.0003 -> 0.0002`).
  - At **large `ell` (`>= 4.40`)**, the fixed-diameter `GUE_2` cloud (`scale = 2.15`) encloses **all `N` clocks including the off-center defect cluster**, so at `max_eps = 0.65` the exterior curve also bends upward (`rise = +0.0523` to `+0.0741`). To isolate a truly asymptotic flat exterior at large `ell`, future sweeps must grow the cloud diameter with `N` (spatial extent scaling) rather than only increasing density inside a fixed ball.

---

## 2. Gate 1 & Gate 2 Scaling Summary (Baseline `max_eps = 0.21`)

| `N` | Seeds | Avg Time/Run | G1 Condensed Rank-(1,3) Gram % | G1 Soup Gram % | G2 Dial Drift (`±50,000`) | G2 Absorber Shift |
|---:|---:|---:|---:|---:|---:|---:|
| 220 | 3 | 14.9 s | 99.88% | 92.08% | `1.81e-12` | `0.0007` (10 absorbers) |
| 350 | 3 | 22.2 s | 99.69% | 84.47% | `6.38e-13` | `0.0005` (16 absorbers) |
| 500 | 3 | 33.0 s | 99.76% | 87.50% | — | — |
| 700 | 2 | 52.0 s | 99.78% | 86.82% | — | — |

---

## 3. Gate 3 — Mean `Xi(ell)` Curves (Quiet Exterior vs. Near-Mass Defect)

### Baseline (`max_eps = 0.21`, `theta_def = 0.52`, `pin_strength = 1.75`)

| `ell` | `N=220` Ext / Mass | `N=350` Ext / Mass | `N=500` Ext / Mass | `N=700` Ext / Mass |
|---:|---:|---:|---:|---:|
| 0.55 | 1.0000 / 1.0000 | 0.4066 / 0.8412 | 0.3937 / 0.7838 | 0.4037 / 0.7228 |
| 0.85 | 0.2600 / 0.5176 | 0.2957 / 0.3100 | 0.2905 / 0.3161 | 0.2969 / 0.3352 |
| 1.25 | 0.2271 / 0.3542 | 0.2317 / 0.2605 | 0.2249 / 0.2617 | 0.2279 / 0.2586 |
| 1.75 | 0.2029 / 0.2685 | 0.1959 / 0.2180 | 0.1955 / 0.2138 | 0.1907 / 0.2089 |
| 2.35 | 0.1848 / 0.2073 | 0.1806 / 0.1945 | 0.1769 / 0.1867 | 0.1733 / 0.1870 |
| 3.20 | 0.1813 / 0.1892 | 0.1728 / 0.1768 | 0.1694 / 0.1703 | 0.1639 / 0.1686 |
| 4.40 | 0.1807 / 0.1821 | 0.1707 / 0.1702 | 0.1634 / 0.1636 | 0.1607 / 0.1601 |
| 5.80 | 0.1770 / 0.1785 | 0.1660 / 0.1657 | 0.1595 / 0.1590 | 0.1552 / 0.1555 |

All 11 baseline runs have `ell_min = 5.80` (`right_rise = +0.0000`, `U = False`). Increasing `N` lowers the asymptotic floor smoothly from `0.1770` (`N=220`) to `0.1552` (`N=700`) without creating an upward macro tail.

### Stronger-Mass Defect Comparison (`max_eps = 0.45` and `0.65`)

| Config | `ell=0.55` | `0.85` | `1.25` | `1.75` | `2.35` | `3.20` | `4.40` | `5.80` | `U-Shape` (seeds) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `strong_mod N=350` Ext | 0.4192 | 0.2810 | 0.2252 | 0.2030 | 0.2046 | 0.2056 | 0.2084 | 0.1990 | 0/2 (`False`) |
| `strong_mod N=350` Mass | 0.7146 | 0.3835 | 0.2897 | 0.2158 | **0.1937** | 0.2064 | 0.2084 | 0.2054 | 1/2 (`+0.0031, +0.0204`) |
| `strong_high N=350` Ext | 0.3741 | 0.2868 | 0.2341 | **0.2324** | 0.2717 | 0.2948 | 0.2998 | 0.2948 | 2/2 (`+0.0523, +0.0741`) |
| `strong_high N=350` Mass | 0.7623 | 0.3323 | 0.2806 | **0.2606** | 0.2681 | 0.2918 | 0.2992 | 0.3013 | 2/2 (`+0.0292, +0.0602`) |
| `strong_high N=500` Ext | 0.3898 | 0.2737 | **0.2149** | 0.2408 | 0.2677 | 0.2747 | 0.2742 | 0.2794 | 2/2 (`+0.0624, +0.0667`) |
| `strong_high N=500` Mass | 0.3733 | 0.2793 | **0.2335** | 0.2443 | 0.2750 | 0.2684 | 0.2724 | 0.2778 | 2/2 (`+0.0376, +0.0700`) |

---

## 4. Gate 4 — Effective Metric Tensor (`ell = 1.65`)

| Config | Quiet Exterior `g_00` / `-1/3 Tr(g_ab)` / `max|g_0a|` | Near-Mass `g_00` / `-1/3 Tr(g_ab)` / `max|g_0a|` | Temp/Spatial Ratio (`Mass`) |
|---|---|---|---|
| Baseline `N=220` (mean, k=3) | `+0.9968` / `+0.9975` / `0.0008` | `+0.8880` / `+0.9463` / `0.0332` | Noisy (single-seed outlier `g_00=+0.6810`) |
| Baseline `N=350` (mean, k=3) | `+0.9999` / `+1.0006` / `0.0004` | `+1.0061` / `+1.0058` / `0.0043` | Noisy (`g_00 > 1`) |
| Baseline `N=500` (mean, k=3) | `+0.9997` / `+0.9997` / `0.0003` | `+1.0021` / `+1.0019` / `0.0034` | Noisy (`g_00 > 1`) |
| Baseline `N=700` (mean, k=2) | `+0.9984` / `+0.9985` / `0.0002` | `+1.0005` / `+0.9999` / `0.0030` | Noisy (`g_00 ~ 1`) |
| `strong_mod N=350` (s1, s2) | `+1.0035/+1.0058`, `+1.0077/+1.0104` | `+1.0152/+1.0213`, `+1.0144/+1.0245` | `-1.40`, `-1.70` |
| `strong_high N=350` (s1, s2) | `+0.9821/+0.9866`, `+1.0025/+1.0063` | `+0.9839/+0.9958`, `+1.0303/+1.0248` | `-0.26`, `-0.82` |
| `strong_high N=500` (s1, s2) | `+0.9936/+0.9986`, `+0.9881/+0.9924` | `+1.0087/+1.0201`, `+1.0142/+1.0056` | `-2.30`, `-0.39` |

---

## 5. Canonical Lean / proposal linkage and Axiom Firewall Mapping

| Canonical anchor or proposal | Questions | What Is Algebraically Proved | What This Numerical Sweep Shows / Leaves Open |
|---|---|---|---|
| **Module 1** (`Oct.clock_origin_superselection`) | Q01, Q02 | 4-wire `H_2(C)` clock-origin superselection and shift invariance | **Consistent:** Gate 2 watch-zero shift drift is `1.81e-12` (`N=220`) and `6.38e-13` (`N=350`) under `±50,000` offsets. |
| **Module 6** (`positivity_boundary_pins_GR`) | Q04 | Positivity implies λ ≤ 1/2; γ = 1 requires the separate no-scalar-trace premise | **OPEN / NOT CONFIRMED numerically:** Gate 4 `g_00` and `-1/3 Tr(g_ab)` perturbations do not yet converge to Einstein's `+1.0` ratio; `g_00` frequently overshoots `1.0` near the defect. |
| **Proposed Module 15A** (`naive_identity_null_invariant`, `dress_null_det_formula`) | Q04 | Conditional determinant identities for conformal and adjugate dressing; do not establish propagation dynamics | **Partially consistent:** Boosting `max_eps` from `0.21 -> 0.45 -> 0.65` turns flat `Xi(ell)` curves into genuine U-shapes with `right_rise` up to `+0.0741`, consistent with a larger imposed defect contribution in this finite cloud, not a derivation of curvature. |
| **Proposed Module 17** (`spatial_dim_eq_three`, `two_way_radar_shift_invariant`, `triangle_violation_forbids_flat_patch`) | Q01, Q02 | Conditional dimension arithmetic and radar-shift identities; triangle violation is an obstruction to any metric, not an identification of curvature | **Consistent:** Condensed `C^12` patches maintain `99.69%–99.88%` Rank-(1,3) Gram capture across `N = 220..700` (vs. `84.47%–92.08%` Haar soup), while stronger imposed dressing changes the fit residual (`Xi` rise); this does not identify physical curvature. |

**Next Recommended Experiment:** Grow the `GUE_2` box/cloud diameter with `N` (instead of packing higher density into a fixed `scale = 2.15` ball) so `ell = 4.4–5.8` stays strictly inside the quiet exterior without swallowing the defect cluster, and diagnose why WLS `g_00` overshoots `1.0` near the defect (potential chart-centering / clutter-bias sign check).

Independent review: these are source-run results under the stated numerical model. No full independent rerun is claimed. The canonical Lean reference is `formal/repaired/2026-12-31/EmergentSpacetime.lean` (baseline `5b30901eb49c58393bc27b7bc5fce63c0a0ddafa`); Modules 15/17 remain unverified proposals. The shared clock and dimensional inputs are not derived by the sweep.
