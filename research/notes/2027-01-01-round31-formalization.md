# Project Barbarosa — Round 31 Formalization Note (2027-01-01)

- **Branch:** `sync/round31-module38-chsh-bell-tsirelson-2027-01-01`
- **Base `main` HEAD:** `fad5e81d2da755563d3fc037774fa32a1ba5788b` (upstream commit verifying Pauli and Dirac modules, repairing matrix fields, and checking signature selection)
- **Target Questions:** Q11/Q13 (Quantum Nonlocality & Correlations), Q10 (Classical vs. Quantum Information Constraints)
- **Status:** `PARTIAL` — pure Lean 4 core draft passes static Axiom Firewall grep check and exact Python bridge test; live Lean 4 kernel check pending at https://live.lean-lang.org/.

## Drive-to-GitHub Reconciliation
- Checked Google Drive `Physics` recent files: **zero new external Drive `Physics` files** appeared since Round 30.
- Acknowledged upstream verification commit `fad5e81d` (Modules 36–37 verified/repaired) and confirmed open PRs: `[]`.
- Zero overlap or conflict with canonical definitions, upstream proofs, or Modules 1–37.

## Module 38 Summary (`ProjectBarbarosa.Module38`)
Pure Lean 4 core (zero Mathlib, zero `sorry`, zero `admit`, zero custom `axiom` declarations):

- `chsh_lhv_abs_le_two` — exhaustive check over all 16 `Bool^4` spin assignments that `-2 ≤ S ≤ 2` (`decide`).
- `chsh_lhv_sq_eq_four` — exact `S^2 = 4` across all 16 deterministic LHV assignments (`decide`).
- `inv_sqrt2_lower_witness` — exact integer check `2 * 707^2 = 999698 < 1000^2` (`decide`).
- `chsh_tsirelson_witness_bracket` — scaled quantum witness `S_1000 = 2828` satisfies `4 * 1000^2 < 2828^2 < 8 * 1000^2` (`decide`).
- `chsh_pr_box_exceeds_tsirelson` — PR-box correlations `(1, 1, 1, -1)` yield `S = 4`, `S^2 = 16 > 8` (`decide`).
- `chsh_factorization` — algebraic identity `chsh a0 a1 b0 b1 = a0*(b0 + b1) + a1*(b0 - b1)` over arbitrary `Int`.

## Verification
- **Static Axiom Firewall (`grep -nE "\b(sorry|admit|axiom)\b"`):** Clean (only comment line 14 matched).
- **Python Bridge Test (`experiments/module38_lean_bridge_test.py`):** `PASS` (16 LHV + Tsirelson witness + PR-box + 500 factorization trials).
- **Live Lean 4 Kernel Check:** Pending at https://live.lean-lang.org/ (no local `lean` binary in sandbox VM).

## Independent verification follow-up

See [independent audit](2027-01-02-round31-round32-independent-audit.md) for pinned Lean receipts and exact controls. The above draft status is historical; modules remain noncanonical.
