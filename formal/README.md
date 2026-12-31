# Formal verification

The first Lean 4 / Mathlib **candidate** has been imported from the project's December 27 starter archive into [starter/](starter/). It is preserved unchanged for independent review. No build, kernel check or physics validation has been performed here; the package pins Lean and Mathlib v4.15.0 but still needs a resolved dependency manifest.

Read the [assumption audit and smallest auditable task](axiom-firewall-audit.md), then [issue #3](https://github.com/redbeard-26/project-barbarosa/issues/3) before attempting verification. The working candidate must not be confused with accepted proofs.

Reproduction target (not yet run):
```sh
cd formal/starter
lake update
lake exe cache get
lake build
```

Record exact dependency commits and inspect every relevant `#print axioms` result. No admitted proof counts as verified, and independently judge if each theorem establishes the intended statement. See [research roadmap](../research/roadmap.md).

## December 31 source revision

[EmergentSpacetime.lean](source-revisions/2026-12-31/EmergentSpacetime.lean) extracts the complete code section from “Emergent Spacetime — Lean 4 Formalization (Axiom Firewall)”, modified 2026-12-31 18:42:25 UTC, normalizing document line endings and omitting Google Docs code-block markers. It adds Modules 7 and 8; preserved separately from the original pinned starter, not substituted into its build. Source claims zero sorry; no kernel build or axiom output verified here. [Audit](../research/notes/2026-12-31-quantum-foundations-benchmarks.md) identifies theorem statements, premises and experimental controls. A compatible pinned toolchain, independently checked dependencies, and actual kernel receipts are needed.

## Independent build (December 31)

Neither the starter nor the December 31 revision compiles as published under Lean and Mathlib v4.15.0. The [repaired revision](repaired/2026-12-31/EmergentSpacetime.lean) does, with no `sorryAx`. [Independent checks](independent/IndependentChecks.lean) adds the two-leg channel bound and shows which premises carry the λ = 1/2 result. See the [findings](../research/notes/2026-12-31-independent-replication.md) and [compiler receipts](independent/receipts). This supersedes the "not yet built" remarks above. Human review is still needed.
