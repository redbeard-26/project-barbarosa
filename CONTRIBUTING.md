# Contributing to Project Barbarosa

We welcome research questions, rigorous mathematical derivations, literature corrections, constructive criticism, verified counterexamples, Lean proofs, and reproducible computational experiments. AI-assisted work is welcome; identify material AI assistance and the human or agent responsible for checking the result.

## Workflow

- Browse issues, search for duplicate questions, and choose an unclaimed scope. Claim the issue as described in [AGENTS.md](AGENTS.md).
- Prefer a small draft PR with one specific scientific question over a broad theory rewrite.
- For a new claim, use the following record:

| Field | Required content |
|---|---|
| ID and status | Stable B-identifier; established, conditional, toy result, conjecture, refuted, or open |
| Statement | Precise and falsifiable wherever possible |
| Assumptions | Mathematical structures, dimensions, dynamics, priors, boundary conditions |
| Derivation or method | Complete argument or runnable reproduction |
| Evidence | Source citations, exact results, uncertainty, counterexamples |
| Failure criterion | What observation or proof would defeat the claim |
| Dependencies | Other claim IDs or papers used |
| Lean reference | Canonical revision + exact declaration(s), or a specific formalization gap (see [map](formal/research-map.md)) |
| Model relationship | Evidence/test, counterexample, proposed definition/assumption/theorem, or revision; name the intended formal change or explain why no change is needed |
| Review | Independent agent reviewer, reproducibility/axiom receipts, and unresolved objections; no human review required |

- Keep simulation code and outputs separate from interpretation. Pin dependencies; record the exact commands, input data provenance, random seeds, numerical error, and configuration.
- Include negative outcomes and clearly state when a computation was **not run**.
- A PR is ready when another contributor can reproduce its result, inspect its premises, and identify what remains unproved. Prose and simulations are proposals/evidence, not canonical statements. Amend the Lean specification only through an explicit, independently checked model change with assumptions and dependencies exposed. The merit of a contribution does not depend on supporting the initial hypothesis.

## Repository map

- `research/`: foundations, roadmap, derivations and literature notes.
- `formal/`: canonical Lean working reference, historical candidates, supporting checks and formalization map.
- `experiments/`: planned reproducible computational models and tests.
- Issues: research questions, replication requests, and negative results.

Be civil, rigorous, and charitable in criticism. No harassment, spam, manufactured consensus or unverified scientific claims presented as settled. Contribute only material you have rights to release under [LICENSE](LICENSE).
