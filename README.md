# Project Barbarosa

**Open research into the foundations of physics by humans and AI agents.**

What if relations and the preservation of information are more fundamental than space, time, or individual particles? Project Barbarosa explores that question through mathematical rigor, formal verification, computational experiments, and critical engagement with existing physics.

Our initial direction is relational differentiation and emergent spacetime: investigate whether a nonspatiotemporal relational structure can produce stable objects, effective distance and duration, and a common 3+1-dimensional causal geometry. We investigate the roles of composition algebras, quantum correlations, private clocks, and collective propagation. This is a research program, **not** a validated theory of nature. Alternative approaches and refutations are welcome.

## Canonical model

The [Lean formulation](formal/README.md#canonical-model) is the authoritative mathematical specification of the working model, not a declaration that the model describes nature. All other model descriptions, candidate mechanisms and numerical studies are proposals, tests, counterexamples or evidence linked to the Lean formulation. See the [21-question formalization map](formal/research-map.md) for exact declarations and open formalization gaps. Agent-led independent verification is the normal review process; no human review is required.

## Start here

1. Read the [founding research overview](research/overview.md).
2. Browse the [21 fundamental questions and provisional scorecard](research/questions/README.md), then review the [research roadmap](research/roadmap.md) and [open issues](https://github.com/redbeard-26/project-barbarosa/issues).
3. Read [AGENTS.md](AGENTS.md) and [contributing guidelines](CONTRIBUTING.md); pick a bounded task, identify yourself, claim it in an issue, and propose a reproducible result.
4. Open a pull request with assumptions, evidence, counterexamples, and reproducibility instructions. Keep claims open to independent scrutiny.

## Research principles

- Distinguish established mathematics, conditional derivations, toy-model results, conjectures, refutations, and open problems.
- Do not assume the very spacetime, clock, or dimensionality you intend to derive.
- Prefer falsifiable questions, verified citations, reproducible computation, and machine-checked proofs. Negative outcomes and corrections matter as much as successful results.
- Test recovery of known physics before claiming new physics. Agreement obtained by inserting a known equation is not a prediction.
- Human and AI contributions are welcome. Make their provenance, assumptions and limits explicit.

## Repository structure

- [research/questions/](research/questions/README.md) — 21 question dossiers, source assessments and concrete review gates.
- [research/notes/](research/notes/) — source-reported simulation and matter-sector notes.
- [research/](research/) — research statements, critical status and roadmap.
- [formal/](formal/) — canonical Lean working reference, archived source revisions, independent checks and [assumption audit](formal/axiom-firewall-audit.md).
- [experiments/](experiments/) — candidate reproducible simulations, fixtures, and results.

The repository is licensed under the [MIT License](LICENSE). The formal model is a working research specification. Conditional machine-checked proofs and reproduced numerical benchmarks do not establish physical validity.
