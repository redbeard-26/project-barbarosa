# Round 41 Formalization Note — Module 46: 1+1D Energy–Momentum Dispersion & NEC Positivity

- **Date:** 2027-01-02
- **Round:** 41
- **Branch:** `sync/round41-module46-dispersion-2027-01-02`
- **Base `main` HEAD:** `e0851aeee3a54ba847234623684acc6f9fb28227` (*"Repair Module45 and CFS bridge; reproduce action and expose gradient/degeneracy controls"*)
- **Target Questions:** **Q03** (Light-Cone Causality & Minkowski Interval), **Q04** (Null-Energy / Causal Contraction Positivity), **Q08** (Relativistic Dispersion & Massless Propagation)
- **Verdict:** **PARTIAL** (500/500 Python bridge trials PASS; static Axiom Firewall grep clean; live Lean 4 kernel check pending at https://live.lean-lang.org/ because no local `lean` binary is available in the sandbox VM)

## 1. Upstream & Google Drive Reconciliation

- Upstream commit `e0851aee` (`2027-01-02T15:07:02Z`) repaired Module 45 and `CFSBridge.lean`, reproduced the causal action, and exposed gradient/degeneracy controls.
- Open PRs on `redbeard-26/project-barbarosa` at round start: none (`[]`).
- Google Drive `Physics` folder: **0 new external files** uploaded since Round 40. No overlapping or conflicting drafts required holding.

## 2. Module 46 Summary (`ProjectBarbarosa.Module46`)

File: `formal/proposals/2027-01-02/Module46_EnergyMomentumDispersionAndNullFluxCore.lean` (pure Lean 4 core, zero Mathlib dependencies, zero `sorry`/`admit`/custom `axiom`).

### Core Definitions
- `Mom2 (E p : Int)` — 1+1D energy–momentum vector.
- `massSq (k : Mom2) : Int := k.E * k.E - k.p * k.p`.
- `dotMom (k1 k2 : Mom2) : Int := k1.E * k2.E - k1.p * k2.p`.
- `addMom`, `isMassless`, `isFutureCausal`.

### Theorems (10 total, each followed by `#print axioms`)
1. `massSq_eq_null_prod`
2. `massless_iff_abs_eq`
3. `dotMom_symm`
4. `energy_momentum_add_massSq`
5. `two_photon_invariant_mass_eq`
6. `two_photon_collinear_massless`
7. `two_photon_headon_mass_sq`
8. `future_causal_dot_nonneg`
9. `rest_frame_energy_sq_eq_massSq`
10. `bondi_null_dispersion_preserved`

## 3. Verification & Axiom Firewall Status

- **Static Axiom Firewall grep** (`grep -nE "\b(sorry|admit|axiom)\b"`): clean (comment line 3 only; zero `sorry`, zero `admit`, zero custom `axiom`).
- **Python bridge test** (`experiments/module46_lean_bridge_test.py`): **PASS** (500/500 deterministic randomized trials).
- **Lean 4 kernel verification:** **Pending** (no local `lean` executable in sandbox VM). Run directly at https://live.lean-lang.org/ to confirm zero kernel errors and standard axioms only.

## 4. Scope & Limitations

- Module 46 formalizes exact 1+1D energy–momentum dispersion, two-photon invariant mass thresholds, future causal inner-product non-negativity (discrete NEC positivity), and boost-invariant massless shells over `Int`.
- Extension to $(3+1)$D four-momenta, continuous dispersion relations, and interacting stress-energy tensors $T_{\mu\nu}$ remains open.

**Independent follow-up:** [Round 41–42 audit](2027-01-02-round41-round42-independent-audit.md) supersedes the pending proof checks, adds the exact source Python suite and resolves the Hessian gap diagnostic.
