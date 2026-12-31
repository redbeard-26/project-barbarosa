# Independent replication and controls (2026-12-31)

Scope: Q03, Q04, Q05, Q06, Q11, Q14, Q15. Source revision tested: commit `977ef23`, plus the Dirac/Yukawa script added in `55dc2fd`. AI-assisted; no independent human review yet. All lengths, couplings and densities are the source scripts' toy units.

## Summary

| Test ID | Question | Finding | Status |
|---|---|---|---|
| B-TEST-006-06 | all scripts | All ten imported scripts run to completion and reproduce the reported numbers checked | Reproduced numerically |
| B-TEST-003-11 | Q01–Q04, Q08–Q11 | Neither Lean source compiles as published. After four small repairs the 2026-12-31 revision compiles with no `sorryAx` | Proved conditionally, after repair |
| B-TEST-003-08 | Q03 | `unique_two_channel_match` in the 2026-12-31 Lean revision is false at k = 1 | Refuted |
| B-TEST-003-09 | Q04 | Positivity gives λ ≤ 1/2 only. λ = 1/2 is a premise of `positivity_boundary_pins_GR` | Proved |
| B-TEST-003-10 | Q03 | A pure two-leg echo with nonzero duration needs k ≤ 2 channels, without assuming orthogonality | Proved conditionally |
| B-TEST-004-01 | Q04 | The 1/μ tail holds up, within 6% to 15% of the continuum coefficient. The script's delay does not have the logarithmic shape, because of its averaging tube, link length and sink. A separate refinement recovers the logarithm | Toy-model result |
| B-TEST-006-07 | Q14 | The crowd-dilution operator contains a mass floor and its growth is flattening. A massless operator restores the growth | Refuted as implemented; repaired version is a toy-model result |
| B-TEST-006-08 | Q06 | The horizon floor follows π²D/(R+δ)². Its prefactor depends on the grain, so it is not a universal O(1) number | Toy-model result |
| B-TEST-006-09 | Q05 | The deceleration-to-acceleration crossover depends on a normalization that rescales the matter term by 52.3 | Refuted as parameter-free |
| B-TEST-006-10 | Q15 | Color suppression depends on the chosen link phase law. Under the similarity law there is none | Toy-model result |
| B-TEST-002-10 | Q11 | The exact tail weight is 1.342617e-5, confirming the earlier audit | Reproduced |

None of these results derives physical spacetime, gravity, cosmology or confinement.

## B-TEST-006-06: full script execution

Python 3.13, NumPy 2.5.3, SciPy 1.18.1, OpenBLAS 0.3.34, Linux x86-64. All ten scripts exit 0. Output is in [`experiments/results/2026-12-31/source`](../../experiments/results/2026-12-31/source).

Two reported values need context:

- Q06 quotes a horizon exponent of −1.961. The script prints −1.522 for its full fit. The quoted value is the slope between the last two radii only (3.5 and 4.0).
- The 29 December EM/gravity note says the fixed-density exponent 0.412 is approaching 0.667. The measured local exponents fall with N instead (B-TEST-006-07).

## B-TEST-003-10: why two channels (Q03)

**Statement.** Let k be the number of clock channels. If n rank-one legs ψᵢχᵢ† sum to T·I_k with T ≠ 0, then k ≤ n.

**Proof.** Put the ψᵢ in the columns of a k×n matrix W and the χᵢ†/T in the rows of an n×k matrix V. Then WV = I_k, so k = rank(WV) ≤ rank(W) ≤ n. ∎

**Application.** For two comoving clocks, X_B − X_A cancels between the outbound and return legs, so the two legs sum to the round-trip time times the identity. With pure legs, n = 2 and k ≤ 2. If k = 1, the traceless part vanishes and no spatial separation remains. If k = 2, every separation works: for a traceless Hermitian M with M² = r²I, both rI + M and rI − M are positive and have rank one when r > 0. So a pure radar echo between separated comoving clocks exists exactly when k = 2.

**What this changes.** The source argues for k = 2 from one orthogonal triangle. That argument does not cover general triangles: three orthonormal legs close at k = 3, since Σ eᵢeᵢ† = I₃. The two-leg echo is the constraint that excludes k ≥ 3, and it needs no orthogonality.

**Dimension sieve.** The audit asked what k² − 2 counts. Traceless Hermitian k×k matrices have dimension k² − 1, and their unit sphere has dimension k² − 2. Pure states have dimension 2k − 2. So the integer equation 2k − 2 = k² − 2 says that pure states fill the whole sphere of directions, which happens only at k = 2 (k = 0 aside).

**What it still assumes.** Comoving clocks, a complex channel space and rank-one legs. The last premise carries the result: legs of rank at most r give k ≤ 2r. Explaining why elementary flashes have rank one is the remaining gap. The theorem does not derive the clock parameter, the signature or a measured speed.

**Failure criterion.** A pure two-leg echo with T ≠ 0 at k ≥ 3 would refute it.

## B-TEST-003-08 and 09: Lean statements

- The 2026-12-31 revision states `unique_two_channel_match` over natural numbers for k ≥ 1. At k = 1 both sides are 0 by truncated subtraction, so the equation holds while k = 2 is false. The starter's integer version does not have this defect. The revision also omits this theorem from its `#print axioms` list.
- `positivity_boundary_pins_GR` takes 1 − 2λ = 0 as a hypothesis. Its conclusion follows from that hypothesis alone. λ = 0 satisfies positivity and gives γ = 0, so positivity does not select the GR value.

Lean sources: [`formal/independent/IndependentChecks.lean`](../../formal/independent/IndependentChecks.lean). It compiles, and every theorem depends only on `propext`, `Classical.choice` and `Quot.sound` or a subset.

## B-TEST-003-11: Lean build

Lean 4.15.0 (commit `11651562caae`) and the 1,703 Mathlib v4.15.0 modules needed were compiled from source, because the prebuilt downloads were blocked. The dependencies were taken at the revisions in Mathlib's manifest. `import Mathlib` was replaced by the [narrower list](../../formal/independent/receipts/imports-used.txt). A `lake build` with the full import has not been run.

| File | Result as published | Failing theorems |
|---|---|---|
| Starter | Fails | `clock_quotient_is_3D` |
| 2026-12-31 revision | Fails | `unique_two_channel_match`, `clock_quotient_is_3D`, `entangled_marginal_no_signaling`, `lieb_robinson_cone_suppression` |

Lean reports `sorryAx` for the last three because their proofs contain errors, although the text contains no `sorry`. Those three statements are correct and only their proof scripts needed repair. `unique_two_channel_match` is false as stated, so its statement was changed to integers. The other statements are unchanged.

The [repaired revision](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) compiles, and all 21 audited theorems use only the three standard axioms. The original files are untouched. Compiler output is in [receipts](../../formal/independent/receipts). A compiled theorem establishes its statement under its premises, not its physical interpretation.

## B-TEST-004-01: gravity benchmark (Q04)

Five seeds, N = 1600, R = 7.5, ℓ = 1.35.

**The 1/μ tail is supported.** For a Gaussian graph of node density ρ, the continuum limit is L → −D∇² with D = ½κρ(2π)^{3/2}ℓ⁵. A unit source on one node is a density δ/ρ, which gives φ = (1/4πDρ)(1/μ − 1/R′) with no fitted coefficient. The fitted coefficient divided by the prediction is 0.85 ± 0.03 for the source operator and 0.94 ± 0.07 for a strictly massless one (standard deviation over seeds). A Yukawa fit returned zero screening in this box, although the source operator does contain a mass floor (B-TEST-006-07). The nodes are sampled from a three-dimensional ball, so the 1/μ form reflects that input and is not evidence that three dimensions emerge.

**The script as written does not show the logarithm.** R² of its chord delay against candidate shapes, on its six impact parameters:

| Shape | Mean R² | Range |
|---|---:|---|
| Linear in b | 0.9935 | 0.9858–0.9967 |
| Gaussian in b | 0.9751 | 0.9510–0.9958 |
| b² | 0.9621 | 0.9258–0.9864 |
| GR logarithm | 0.8575 | 0.8104–0.9097 |
| 1/b | 0.6566 | 0.5987–0.7255 |

**The setup causes this, not the 1/μ potential.** An exact 1/r potential, with no network, was put through the source's clock rule:

| Averaging | R², GR logarithm | R², linear in b |
|---|---:|---:|
| Source tube, exp(−slack/0.30) | 0.957 | 0.971 |
| Uniform along the path | 0.9988 | 0.872 |

The source tube therefore hides the logarithm even when the potential is exact. A separate network refinement (not included in this change, and not rerun here) reports two further causes: links longer than the closest approach, and the 80th-percentile sink. With links of 0.2, a uniform path average and no interior sink, it finds R² = 0.9994 for the logarithm and 0.880 for a straight line. The uniform average and the loss-free interior are modifications that the model still has to justify. The factor of two in light bending comes from the chosen adjugate rule.

## B-TEST-006-07: crowd dilution (Q14)

Fixed density, N = 300 to 4800, four seeds each.

| Operator | Background/pair load | Local exponents |
|---|---|---|
| Source | 166, 237, 308, 396, 478 | 0.51, 0.38, 0.36, 0.27 |
| Massless with exterior shell | 137, 206, 283, 432, 632 | 0.59, 0.46, 0.61, 0.55 |
| Continuum prediction, δ = 0.5 | 149, 201, 283, 409, 602 | 0.44, 0.49, 0.53, 0.56 |

The Q14 dossier requires a strictly massless bulk. The source operator sets each diagonal to at least the 80th-percentile degree, which leaves a positive on-site mass on most interior nodes (mean 0.24 at N = 4800). The implied screening length is about 4.6, shorter than the horizon radius of 10.6, so the load should saturate. The measured exponents fall accordingly.

With massless interior nodes and an exterior shell as the only sink, the load follows

load/pair ≈ (4πρ/6)·[(R+δ)² − 1] / [1/2 − 1/(R+δ)],

which tends to N^(2/3) at fixed density, the same scaling as Nℓ/R. The mechanism's scaling therefore survives if the operator is repaired. The step from this ratio to a measured force hierarchy, and the p = 1 versus p = 2 choice, remain open. Extrapolating to N ~ 10⁸⁰ is an assumption, not a measurement.

## B-TEST-006-08: horizon floor (Q06)

Density 1.10, R = 2 to 8, four to six seeds per point.

| ℓ | R²λ at R = 4 | R²λ at R = 8 | π²D | δ over R = 2 to 8 |
|---|---:|---:|---:|---|
| 0.75 | 2.08 | 2.42 | 3.04 | 0.74 to 0.96 |
| 1.20 | 18.91 | 24.76 | 31.91 | 1.03 to 1.54 |

The floor matches λ = π²D/(R+δ)², the lowest mode of a ball with an absorbing edge. This supports the 1/R² scaling. It also shows that 2.02 was not a converged constant, and that the prefactor is π²D. D depends on κ, ρ and ℓ, and it changes by a factor of 10.5 between the two grains. The result is therefore a boundary-mode scaling law. It cannot fix Ω_Λ until D is derived independently. The absorbing edge is an input; a free boundary has λ = 0.

## B-TEST-006-09: expansion crossover (Q05)

Gate D2 divides the matter energy by |E(a₀)| = 52.34 and leaves the floor 0.10871 unscaled.

| Matter amplitude at a₀ | Behavior for 1.35 ≤ a ≤ 3.25 |
|---|---|
| 1 (source choice) | Crosses to acceleration at a = 2.69 |
| 52.34 (unnormalized network energy) | Decelerates throughout |
| 10 | Decelerates throughout |
| 0.1 | Accelerates throughout |

The crossover is set by the ratio of matter amplitude to floor, which the source picks by normalization. In addition, 22 of 60 trajectory samples lie beyond the tabulated range, where the matter force is held constant. The printed late value q = −0.524 comes from a = 4.41. The last supported sample is a = 3.25, with q = −0.23.

The exponent 0.674 in gate D1 depends on the assumed time origin. It is 0.58, 0.67 or 0.85 for t₀ = 0.5, 0.667 or 1.0 a₀/v₀, and 0.64 when the origin is fitted.

## B-TEST-006-10: color suppression (Q15)

Ratios to the clock-plane amplitude, N = 800, 120 phase draws. A pure-noise mean sits near RMS/√120.

| Link law | μ range | Magnitude of mean | RMS |
|---|---|---:|---:|
| PGP (source) | 2.5–3.5 | 0.050 | 0.122 |
| PGP (source) | 4.5–5.5 | 0.0022 | 0.010 |
| PGP⁻¹ (similarity) | 2.5–3.5 | 0.093 | 1.000 |
| PGP⁻¹ (similarity) | 4.5–5.5 | 0.081 | 1.000 |

Under the source law the RMS also falls, so the effect is more than cancellation of an average, but it is about 100× and not 400× at long range. Under the similarity law the propagator magnitude is unchanged exactly, because a private clock reset is then a change of basis. The simulation uses scalar phases and contains no octonion product, so the result is not specific to color. Q15 needs a derivation of the link law before the suppression can count as evidence.

Uniform Catalan sampling of parenthesizations gives nearly the same coherence as the source sampler (0.212 versus 0.216 at 12 factors). That audit concern does not change the result, but at 12 factors both are close to the 30-sample noise floor of 0.183.

## Reproduction

```sh
pip install numpy==2.5.3 scipy==1.18.1
python3 experiments/independent_controls_2026_12_31.py            # all controls
python3 experiments/independent_controls_2026_12_31.py crowd      # one control
```

Seeds are fixed in the script. Output is in [`experiments/results/2026-12-31/controls`](../../experiments/results/2026-12-31/controls).

## Next steps

1. Q03: derive rank-one flashes, or show what fails at rank two, where up to four channels are allowed.
2. Q14: replace the percentile floor with the massless operator in both EM/gravity scripts and rerun the p = 1 and p = 2 fork.
3. Q05: derive the inertia that multiplies the collective coordinate, which fixes the matter-to-floor ratio.
4. Q04: derive the uniform path average and the loss-free interior from the model, since the logarithm depends on both.
