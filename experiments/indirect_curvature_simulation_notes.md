# Indirect curvature falsification — working simulation notes

**Status:** Imported experimental proposal and Python benchmark; not independently executed or validated. These working notes are derived from a static review of the supplied script, not a separate source-document transcription or a report of observed results.

**Source provenance:** Michael Carey's Project Barbarosa research upload, `indirect_curvature_falsification.py`, Drive modification 2026-12-29 19:37:49 UTC. Imported without changes in commit `78321d06daec89ed16ccceb2feb32774d47009b0`. The separate simulation notes document has not yet appeared in the accessible research folder. Relevant existing lanes: #3 (clocks and Hermitian geometry), #4 (locality/kernel), #5 (relational resolvent and screening).

## Research question

Can a finite network of Hermitian 2×2 states with rapidly decaying direct pair couplings yield a multi-hop response resembling an inverse-mismatch potential, and can a chord-weighted echo observable reproduce a logarithmic delay shape better than endpoint-only dressing?

## Reproduction

```sh
python3 experiments/indirect_curvature_falsification.py
```

Requires Python 3 and NumPy. The script uses `np.random.default_rng(42)`, a sea of 1,600 states, ball radius 7.5, overlap scale 1.35, coupling 0.15, mass strength 0.35, chord slack scale 0.30 and impact mismatches 3.2, 2.2, 1.5, 1.0, 0.65, 0.40. Dense eigensolves and linear solves are used. Record exact Python/NumPy/BLAS versions, stdout and runtime in an independent replication. No output is currently recorded from this import.

## Four proposed checks (B-TEST-003/004/005 follow-up candidates)

1. **Echo / clock offsets:** compare a 3–4–5 matrix-state triangle against explicit clock offsets; compare naive scalar dressing versus adjugate dressing. Expect a flat round trip of 10 and offset invariance under the modeled convention. Check rank-one positivity, tolerance and denominator/slope admissibility explicitly.
2. **Static resolvent / potential:** use Gaussian overlap `G` and degree-balanced `L = diag(max(deg, percentile80(deg))+0.001) − G`. Compare the minimum eigenvalues of `I−G` and `L`; fit the point-source solution `L φ = source` to a Gaussian versus inverse mismatch over [1.4, 5.5]. Since G is symmetric nonnegative and diagonal dominance has a positive margin, L's positivity follows from the construction; it is not evidence independently derived from the fundamental primitive.
3. **Endpoint control:** observe echo delays as source impact mismatch varies, using the average of the endpoint potentials for dressing.
4. **Chord-sea candidate:** weight interior states by `exp(−(μ_iA+μ_iB−μ_AB)/0.30)`, compare delays with the chosen logarithmic target and with the endpoint control.

## Assumptions and falsification risks

- Although mismatch is calculated from determinants, the initial state ensemble uses triples sampled uniformly in a three-dimensional ball. For traceless Hermitian Pauli coordinates, `−det(X_j−X_i)` is exactly the squared Euclidean norm of the triple difference. Three-dimensional locality is therefore built into this test ensemble. The script does **not** derive dimension, time, or geometry from a coordinate-free primitive.
- Gaussian overlap decays rapidly but is nonzero at all finite separations. The degree-percentile boundary sink and positive diagonal floor are choices; vary them to test sensitivity.
- The adjugate coupling, clock-rate correction and chord-weighting rule are hypotheses. A deviation from a Pythagorean relation of dressed echo lengths by itself neither establishes intrinsic curvature nor the equivalence principle.
- Fit scores on one interval and one seed do not establish an asymptotic power law or physical Shapiro delay. Compare alternative powers, offset/background terms, finite-volume effects, held-out impact parameters, and permutations or different state ensembles. Preregister fit windows, metrics and tolerances before rerunning.
- Printed PASS/FALSIFIED labels in the source are unconditional strings, except for the null-leg positivity assertion. Interpret them as intended expectations, not independently evaluated gate receipts. Add explicit numerical acceptance conditions and negative controls in a separate reviewed PR.
- No real-world physical calibration or independent derivation of the dressing is supplied. Toy-model comparisons can support or defeat a candidate under fixed assumptions, not verify general relativity or establish emergent spacetime.

## Invitation

Independent contributors: reproduce the unmodified baseline, record numerical outputs including failures, then propose one bounded follow-up control in the relevant issue. Preserve the original import and distinguish any revised implementation from the baseline.
