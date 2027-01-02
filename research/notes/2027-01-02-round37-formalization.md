# Round 37 Formalization Note — Module 43: 1+1D Causal Poset, Alexandrov Causal Diamonds & Minkowski Interval Area

- **Date:** 2027-01-02
- **Round:** 37
- **Branch:** `sync/round37-module43-causal-diamond-2027-01-02`
- **Base `main` HEAD:** `bc435128add6e8672178a3e2e3cdb86915b49406` (*"Verify rotation and horizon modules; repair rotation proofs and delimit signature claims"*)
- **Target Questions:** **Q02** (Causal Ordering & Acyclicity), **Q03** (Light-Cone Causality & Minkowski Interval), **Q04** (Causal-Interval Volume)
- **Verdict:** **PARTIAL** (500/500 Python bridge trials PASS; static Axiom Firewall grep clean; live Lean 4 kernel check pending at https://live.lean-lang.org/ because no local `lean` binary is available in the sandbox VM)

## 1. Upstream & Google Drive Reconciliation

- Upstream commit `bc435128` (`2027-01-02T10:58:42Z`) verified and repaired the rotation and horizon modules (Modules 41–42) and delimited signature claims.
- Open PRs on `redbeard-26/project-barbarosa` at the start of Round 37: none (`[]`).
- Google Drive `Physics` folder (`1__3wh5EN6Z1ndvxxXmvG737Ko9ipPbFB`): **0 new external files** uploaded since Round 36. No conflicting or overlapping imports required holding in draft.

## 2. Module 43 Summary (`ProjectBarbarosa.Module43`)

File: `formal/proposals/2027-01-02/Module43_CausalSetIntervalAndAlexandrovDiamondCore.lean` (pure Lean 4 core, zero Mathlib dependencies, zero `sorry`/`admit`/custom `axiom`).

### Core Definitions
- `NullEvent (u v : Int)` — discrete 1+1D event parameterized by null coordinates.
- `causalLe (p q : NullEvent) : Prop := p.u ≤ q.u ∧ p.v ≤ q.v` — product partial order representing causal precedence in 1+1D null coordinates.
- `inDiamond (p q r : NullEvent) : Prop := causalLe p r ∧ causalLe r q` — discrete Alexandrov causal diamond $I(p, q)$.

### Theorems (8 total, each followed by `#print axioms`)
1. `causal_refl` — reflexivity of `causalLe`.
2. `causal_antisymm` — antisymmetry of `causalLe` (excludes nontrivial closed causal loops).
3. `causal_trans` — transitivity of `causalLe`.
4. `diamond_endpoints_mem` — endpoints $p, q$ belong to $I(p, q)$ when `causalLe p q`.
5. `diamond_empty_of_not_le` — $I(p, q)$ is empty whenever `¬ causalLe p q`.
6. `diamond_nested_subset` — monotonicity/nesting of Alexandrov diamonds under causal interval inclusion.
7. `diamond_area_eq_minkowski_sq` — exact algebraic identity `(dt + dx) * (dt - dx) = dt * dt - dx * dx`, equating the null-coordinate Alexandrov diamond area to the squared 1+1D Minkowski interval.
8. `diamond_area_nonneg` — non-negativity of the diamond area for timelike/null separations (`|dx| ≤ dt`).

## 3. Verification & Axiom Firewall Status

- **Static Axiom Firewall grep** (`grep -nE "\b(sorry|admit|axiom)\b"`): clean (only a comment line matched; zero `sorry`, zero `admit`, zero custom `axiom`).
- **Python bridge test** (`experiments/module43_lean_bridge_test.py`): **PASS** (500/500 randomized trials checking poset axioms, diamond endpoint/emptiness/nesting properties, and diamond-area vs. Minkowski-interval identity).
- **Lean 4 kernel verification:** **Pending** (no local `lean` executable in the sandbox VM). Run directly at https://live.lean-lang.org/ to confirm zero kernel errors and standard axioms only.

## 4. Scope & Limitations

- Module 43 establishes the discrete 1+1D null-coordinate causal poset and Alexandrov diamond area identity in pure Lean 4 core (`Int`).
- Generalization to (3+1)D Myrheim–Meyer dimension estimation, Poisson sprinkling fluctuations, and curved-spacetime volume corrections remains open for subsequent rounds.

## Independent verification follow-up

See [independent audit](2027-01-02-round37-round38-independent-audit.md) for pinned Lean receipts and exact controls. The above draft status is historical; modules remain noncanonical.
