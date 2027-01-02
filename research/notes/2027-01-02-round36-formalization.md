# Project Barbarosa — Round 36 Formalization Note (2027-01-02)

- **Branch:** `sync/round36-module42-schwarzschild-horizon-2027-01-02`
- **Base `main` HEAD:** `3289b30ceeeaeb8182be493958afa74100060af9` (PR #60, Module 41)
- **Target Questions:** Q04/Q06 (Strong-Field Gravity, Horizons & Signature Flip), Q03 (Causal Light-Cone Tilt)
- **Status:** `PARTIAL` — pure Lean 4 core draft passes static Axiom Firewall grep check and exact 500-trial Python bridge test; live Lean 4 kernel check pending at https://live.lean-lang.org/.

## Drive-to-GitHub Reconciliation
- Checked Google Drive `Physics` recent files: **zero new external Drive `Physics` files** appeared since Round 35.
- Checked `main` HEAD (`3289b30c`) and open PRs (`[]`): zero overlap or conflict with canonical definitions, upstream proofs, or Modules 1–41.

## Module 42 Summary (`ProjectBarbarosa.Module42`)
Pure Lean 4 core (zero Mathlib, zero `sorry`, zero `admit`, zero custom `axiom` declarations):

- `horizon_lapse_zero` — `lapseNum rs rs = 0` (`omega`).
- `exterior_lapse_pos` & `interior_lapse_neg` — strict sign flip of `(r - r_s)` across the event horizon (`omega`).
- `redshift_strict_mono` — cross-multiplied strict monotonicity `(r1 - rs) * r2 < (r2 - rs) * r1` for `0 < rs` and `r1 < r2`.
- `escape_subluminal_exterior`, `escape_superluminal_interior` — exact horizon escape-velocity ratio checks.
- `characteristic_radii_strict_order` & `isco_eq_twice_photon_sphere` — exact scaled ordering `0 < 2*rs < 3*rs < 6*rs` (horizon < photon sphere < ISCO) and `r_isco = 2 * r_ph` (`omega`).

## Verification
- **Static Axiom Firewall (`grep -nE "\b(sorry|admit|axiom)\b"`):** Clean (only comment line 14 matched).
- **Python Bridge Test (`experiments/module42_lean_bridge_test.py`):** `PASS` (500/500 random trials).
- **Live Lean 4 Kernel Check:** Pending at https://live.lean-lang.org/ (no local `lean` binary in sandbox VM).

## Independent verification follow-up

See [independent audit](2027-01-02-round35-round36-independent-audit.md) for pinned Lean receipts, the repaired Module41, and exact controls. The above draft status is historical; modules remain noncanonical.
