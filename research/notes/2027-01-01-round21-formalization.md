# Round 21 Formalization — Module 28: Bathtub AM-GM Minimum, Saturation Floor & Gate 4 Shift-Sign Boundary

- **Date:** 2027-01-01 (Round 21, first round using the connected GitHub MCP Server directly)
- **Target Questions:** Q01 (3D Flat-Patch Meso Window), Q02 (Window Saturation / Variance Floor), Q04 (Gate 4 GR Temporal/Spatial Shift Ratio `+1`)
- **Lean 4 Proposal:** `formal/proposals/2027-01-01/Module28_ManifoldWindowBathtubAndWLSBoundsCore.lean`
- **Python Bridge Test:** `experiments/module28_lean_bridge_test.py` (500/500 PASS)
- **Verdict (Axiom Firewall):** **PARTIAL** — pure Lean 4 core draft (zero `sorry`, zero `admit`, zero custom axioms; grep-audited) and 500-trial bridge tests pass; live Lean 4 kernel check remains pending at `https://live.lean-lang.org/`. Canonical Lean definitions and upstream counterexamples (`3043435` Q17 charged-mass, `a37ceb4` Q20 signed-vs-physical mass, `4437252` Q18 signed-triality) are untouched.

## Drive-to-GitHub Reconciliation & External File Disposition

- **Live Repo Baseline:** `main` HEAD `a96e92d013a56b9097aab17cf892605ac426af8c` (PR #15 merged Round 20 + bathtub suite). Note: `formal/proposals/2027-01-01/Module27_UnifiedLinkDualityProposal.lean` already exists on `main`, so this round advances to **Module 28**.
- **External Drive `Physics` Uploads Evaluated (NOT blindly imported):**
  - `emergent_metric_scaling_sweep.py` and `Project Barbarosa — Emergent Metric Scaling Sweep Results (2027-01-01)` — **ALREADY STAGED** on open **PR #16** (`experiments/scaling-sweep-2027-01-01`). Left untouched / unmerged on PR #16 for user review to avoid duplicating or auto-merging unreviewed work.
  - All other recent Drive files are our own Round 20 updates.

## Module 28 Theorems (`ProjectBarbarosa.Module28`, Zero Mathlib)

- **Part 28A (Q01 — Exact AM-GM Bathtub Minimum):**
  - `bathtub_amgm_bound`: `4 * micro * macro <= (micro + macro)^2`
  - `bathtub_amgm_eq_iff`: equality holds iff `micro = macro` (interior minimum `ell_*`)
  - `zero_macro_monotone_decreasing`: `macro = 0` forces strictly monotone decrease (explaining baseline `max_eps = 0.21` curves)
  - `macro_rise_iff_curvature_beats_variance`: `micro1 + macro1 < micro2 + macro2 iff micro1 - micro2 < macro2 - macro1`
- **Part 28B (Q02 — Fixed-Cloud Saturation Floor):**
  - `saturation_freezes_variance_floor`: once `m1 = m2 = N`, the statistical variance floor freezes identically.
- **Part 28C (Q04 — Gate 4 Temporal/Spatial Shift-Sign Boundary):**
  - `gr_shift_ratio_one_iff_equal`: `dg00 = dgSpat iff dg00 - dgSpat = 0`
  - `opposite_sign_shifts_falsify_gr`: opposite-sign shifts yield `dg00 * dgSpat < 0`, strictly falsifying the GR `+1` ratio
  - `scaling_sweep_shift_witness`: concrete integer witness `(152, -213)` scaled by `10000`

## Bridge Verification Results (`experiments/module28_lean_bridge_test.py`)

- 500/500 randomized trials PASS.
- Scaling sweep Gate 3 rises confirmed: `strong_high N=350 Ext` (`+0.0674`), `strong_high N=500 Ext` (`+0.0645`).
- Recorded opposite-sign Gate 4 ratios verified negative: **6/6** (`-1.40, -1.70, -0.26, -0.82, -2.30, -0.39`), honestly preserving the unconfirmed Einstein temporal/spatial ratio.

## Open Gaps

- Live Lean 4 kernel check for Module 28 (and unverified prior modules) at `https://live.lean-lang.org/`.
- Growing GUE_2 cloud diameter with `N` (spatial-extent scaling) so large `ell` stays inside the quiet exterior without swallowing the defect cluster.
- Diagnosing why WLS `g_00` overshoots `1.0` near the defect in Gate 4.

**Subsequent independent audit:** [Round21–22 verification and controls](2027-01-01-round21-round22-independent-audit.md). Original kernel fails; repaired standalone copy passes. AM-GM equality is not generally the window minimum.
