# Project Barbarosa — Round 34 Formalization Note (2027-01-02)

- **Branch:** `sync/round34-module40-cpt-discrete-symmetries-2027-01-02`
- **Base `main` HEAD:** `b5f99d87bbd7dc7382f486f69da993fd3bb011c5` (Bell and Euler verified; common Gram & boundary controls)
- **Target Questions:** Q03 (Minkowski Signature & Lorentz Group Components), Q12/Q18 (Discrete Orientation & Symmetry), Q21 (Discrete CPT Structure)
- **Status:** `PARTIAL` — pure Lean 4 core draft passes static Axiom Firewall grep check and exact Python bridge test; live Lean 4 kernel check pending at https://live.lean-lang.org/.

## Drive-to-GitHub Reconciliation
- Checked Google Drive `Physics` recent files: **zero new external Drive `Physics` files** appeared since Round 33.
- Draft PR #58 (`emergent_metric_bathtub_v2.py` evaluation, overlapping `experiments/emergent_metric_bathtub_test.py`) remains open and unmerged for user review — untouched by this PR.
- Zero overlap or conflict with canonical definitions, upstream proofs, or Modules 1–39.

## Module 40 Summary (`ProjectBarbarosa.Module40`)
Pure Lean 4 core (zero Mathlib, zero `sorry`, zero `admit`, zero custom `axiom` declarations):

- **Klein four-group $\mathbb{Z}_2 \times \mathbb{Z}_2$ & CPT involution:** `parity_invol`, `timeRev_invol`, `pt_invol`, `charge_conj_invol`, `parity_timeRev_comm`, `pt_eq_comp`, `cpt_invol`.
- **Exact 1+3D Minkowski interval invariance:** `minkowski_inv_P`, `minkowski_inv_T`, `minkowski_inv_PT`, `minkowski_inv_C`, `minkowski_inv_CPT`.
- **$O(1,3)$ four-component classification:** `o13_four_components_distinct` — proves `(det, Λ_00)` yields the four distinct signatures `(+1,+1)`, `(-1,+1)`, `(-1,-1)`, `(+1,-1)` (`decide`).

## Verification
- **Static Axiom Firewall (`grep -nE "\b(sorry|admit|axiom)\b"`):** Clean (only comment line 16 matched).
- **Python Bridge Test (`experiments/module40_lean_bridge_test.py`):** `PASS` (500 random trials + 4 component signatures).
- **Live Lean 4 Kernel Check:** Pending at https://live.lean-lang.org/ (no local `lean` binary in sandbox VM).

## Independent verification follow-up

See [independent audit](2027-01-02-round33-round34-independent-audit.md) for pinned Lean receipts, exact controls, and the separate preserved v2 experiment. The above draft status is historical; proposals remain noncanonical.
