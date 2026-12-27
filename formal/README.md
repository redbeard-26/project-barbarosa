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
