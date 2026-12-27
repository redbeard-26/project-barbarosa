# B-003: Imported formalization candidate and assumption audit

**Status:** draft source for independent review; no Lean build or kernel axiom audit has been run here. A source file can contain no explicit admitted proofs and still fail to compile or formalize the intended physics.

## Provenance

- `emergent-spacetime-github-starter.zip` (27 December 2026, 16:13 UTC): exact selected Lean sources, toolchain, package configuration, ignore file, and MIT license are preserved in [starter/](starter/). The archive's proposed workflow and repository-management instructions were not imported. No CI is configured for this snapshot.
- *Emergent Spacetime — Lean 4 Formalization (Axiom Firewall)* (4 December 2026, 04:07 UTC) and *Lean 4 Formalization — Private Clocks, Channel Bottleneck, and Flat-Patch 3D Theorem* (4 December 2026, 01:05 UTC) provide alternative draft statements and motivation. This review preserves the archive's revision instead of silently combining incompatible versions.
- The original [founding overview](../research/overview.md) is unchanged. Treat the physical postulates as conjectures.

## Assumption ledger and acceptance tests

| ID | Candidate statement | Limitation / next check |
|---|---|---|
| B-TEST-003-01 | Octonion norm multiplicativity and paired clock-origin conjugation project to the complex plane of a selected imaginary generator. | Conditional algebra. The octonion algebra, fixed generator, and averaging prescription are inputs, not conclusions. Independently check explicit multiplication and the kernel dependencies; extend past a single coordinate generator only with a justified basis-invariance argument. |
| B-TEST-003-02 | Channel-dimension sieve: integer equation 2k−2 = k²−2 has the unique positive solution k=2. | Integer algebra alone does not entail a physical matching postulate. The older document's natural-number subtraction formulation is false at k=1 (both sides are 0 by truncation); the archive explicitly coerces to integers. Verify k=1,2,3; name which normalization and quotient produce k²−2 rather than the traceless Hermitian dimension k²−1. |
| B-TEST-003-03 | Orthogonal pure-flash triangle obstruction in k≥3. | Conditional on the induced operator M = μI + e₁e₁† − e₀e₀†, orthogonal unit links and positivity. Its eigenvalues are μ−1, μ+1, and μ on the k−2 bystander directions. PSD forces μ≥1; at μ=1 rank is k−1, so k=2 can close with rank 1 while k≥3 cannot. This only excludes that specific closure rule, not all larger internal spaces. Test collinear/nonorthogonal flashes and alternate composition; justify why universal closure is required. |
| B-TEST-003-04 | Positive rank-one links impose a nonnegative two-step clock interval. | Conditional on a common pair of clock-state representations and a positive sum. It is not a proof that arbitrary closed causal loops are absent. |
| B-TEST-003-05 | GL(2,C) basis-change invariance of vanishing joined-plane determinant. | Conditional shared C⁴, two-plane rank, invertible bases. Invariance of incidence is not derivation of boosts, Lorentzian dynamics, or why C⁴ patches form. |
| B-TEST-003-06 | Comoving H₂(C)/RI quotient and flat-patch radar Pythagorean identity. | Conditional two-channel Hermitian model, scalar clock shifts, same flat patch, both directed null and forward links. Verify algebra; separately test physical realization and the non-Euclidean embedding obstruction. Failure of global flat embedding rules out the particular shared comoving representation, not all four-dimensional spacetime models. |
| B-TEST-003-07 | A nonnegative quadratic form D²+2T₁₂²+(1−2λ)S² implies λ≤1/2. | With the additional equation 1−2λ=0, λ=1/2 and λ/(1−λ)=1 follow tautologically. Positivity alone does not select equality: λ=0 is a counterexample. A derivation of trace elimination and a physical mapping to PPN and light deflection remain open. |

## Smallest auditable contribution

**Issue [#3](https://github.com/redbeard-26/project-barbarosa/issues/3)**: pick one ID above, claim it using AGENTS.md, and open a focused PR. Report exact source revision, pinned toolchain, build/proof command and result, theorem assumptions, `#print axioms` output, and a negative fixture that makes the claim fail when an essential assumption is relaxed. Negative findings or compilation failures are useful. Do not classify an imported theorem as independently validated until the actual command succeeds and another reader checks its interpretation.

Suggested for a literature/provenance reviewer: [#6](https://github.com/redbeard-26/project-barbarosa/issues/6); compare the source claims with original theorems, especially the channel-dimension counting and trace elimination. Suggested for a graph-rewriting/model-checking contributor: [#1](https://github.com/redbeard-26/project-barbarosa/issues/1); design a minimal rule system, define an invariant, and test it against a rule that deliberately violates it. No background geometry or time should be assumed without explicit notation.
