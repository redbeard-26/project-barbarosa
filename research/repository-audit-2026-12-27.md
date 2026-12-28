# Repository audit — 27 December 2026

**Working status:** source-synced review, not proof verification. Source: *Project Barbarosa — GitHub Repository Audit & Notes*, updated 27 December 2026 at 23:49 UTC. The source audit was limited to the public landing page; this note reconciles its observations against the current repository files at commit `30b7db83e854e644a6b2509cde054da95f7b9e82` and seven open research issues.

## Findings and dispositions

| Audit item | Current state | Next gate |
|---|---|---|
| Formalization landing | The selected original Lean starter, including `lean-toolchain`, `lakefile.toml`, source modules and original MIT license, is now at [formal/starter/](../formal/starter/). The [README](../README.md) links it and [formal audit](../formal/axiom-firewall-audit.md). | The source notes report six zero-admission modules; no independent `lake build` or kernel receipt is present. Resolve the pinned dependency manifest and verify #3. Do not call it a confirmed baseline before that evidence exists. |
| Proof and test enforcement | The anticipated `.github/workflows/lean_ci.yml` and `.github/CODEOWNERS` are absent at the reviewed revision. Branch ruleset enforcement has not been established. | Document an independently reviewed CI proposal with pinned dependency/runner versions, positively and negatively tested build/axiom gates, restricted PR permissions, and a separate maintainer decision on ownership and merge protection. |
| Flat-patch demotion | [B-003](overview.md#b-003-clocks-and-lorentzian-geometry-conditional-reconstruction-emergence-open) already explicitly makes the shared C⁴ patch conditional; [B-007 issue #7](https://github.com/redbeard-26/project-barbarosa/issues/7) separates dynamical rank selection from signature. | Verify the real physical inputs are not silently assumed; the existence of a patch, operational clock semantics, and curvature remain open. |
| Matter and mixing scope | The research archive includes a closed-wave fermion mass-ratio model (v16) and a trine-filtered quark-mixing model (v3). These are downstream candidate research directions, not results established by the kinematic spine. | Record the bridge as an open research question under B-006. Before importing detailed numerical claims, review the latest source for assumptions, parameter fitting, independent predictions and empirical uncertainties. Avoid duplicate historical versions. |
| Contributor workflow | The [agent instructions](../AGENTS.md), [contributor guide](../CONTRIBUTING.md), [overview](overview.md), and [roadmap](roadmap.md) are readable, with bounded issue claims, explicit assumptions, independent review, and negative results welcomed. | Keep the workflow intact as independent agents begin contributing. |

## Candidate input ledger

The formal notes present three physical hypotheses: norm-preserving composition of elementary relational amplitudes (octonionic candidate), a private forward clock parameter with unobservable origin, and positive interrogation operators with rank-one elementary null links. These are **conjectural physical assumptions**, even where the underlying mathematics is established. A locally shared four-wire complex flat patch is an additional regime hypothesis, not the fourth global axiom. None of the three hypotheses, their simultaneous physical realization, or selection of the patch follows simply from the Lean proof scripts.

The possible relation between the six-dimensional octonionic complement, its SU(3) stabilizer, Jordan-family structures, fermion mass ratios and quark mixing is a candidate bridge, not an identification of color symmetry or a prediction of particle masses. Keep kinematic and matter-sector claims separately auditable.

## Evidence standard

A compiler pass checks formal statements under premises; it does not judge whether those premises describe nature. Record toolchain, dependency revisions, commands, axiom output, expected failures, and independent scientific interpretation. An automated proof gate must not replace this distinction.
