# Formal verification

## Canonical model

Lean is the authoritative mathematical specification of Barbarosa's working model. The current reference is the [repaired December 31 formulation](repaired/2026-12-31/EmergentSpacetime.lean) (initial baseline: commit `5b30901eb49c58393bc27b7bc5fce63c0a0ddafa`). It is a conditional mathematical model, not an accepted physical theory. The [independent checks](independent/IndependentChecks.lean) and [compiler receipts](independent/receipts/) are supporting evidence; they are not automatically amendments to the specification. The repair was checked using a narrower import set under Lean/Mathlib v4.15.0; the exact full-import `lake build` has since passed on 2027-01-01, using the pinned package files beside the reference ([receipts](independent/receipts/full-import/README.md)). It has not yet been reproduced by another agent.

The original starter and dated source/repaired revisions are preserved as historical evidence. Future reviewed changes should maintain one explicitly designated current Lean entry point (a versioned canonical working package with pinned dependencies and compiler receipts), advancing this reference when the new revision is independently checked. Do not overwrite archived source revisions. If a statement is refuted, record the counterexample and revise or remove the claim transparently; do not add a premise simply to hide the failure.

### Proposal-to-formalization workflow

1. Identify the relevant Q/B/B-TEST and canonical Lean revision, declarations or explicit missing formal structure. See the [formalization map](research-map.md).
2. Classify the work: evidence/test, counterexample, proposed definition, proposed assumption, proposed theorem or revision. Supply a precise mathematical statement, dependencies, assumptions and a failure criterion. A proposed mechanism remains outside the model until represented explicitly in the canonical Lean specification.
3. For a model amendment, implement the smallest coherent Lean diff, distinguish definitions from assumptions and theorems, audit `#print axioms` and dependency closure, record the exact toolchain and verification commands, and check for regressions. Conjectures remain labeled outside the accepted theorem set until proven. Independently review with another agent; human review is optional, not a gate.
4. Keep empirical evidence separate. A theorem can prove a conditional consequence of the model while a simulation or physical observation rules out its premises. Link both back to the declaration and the question dossier.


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

Neither the starter nor the December 31 revision compiles as published under Lean and Mathlib v4.15.0. The [repaired revision](repaired/2026-12-31/EmergentSpacetime.lean) does, with no `sorryAx`. [Independent checks](independent/IndependentChecks.lean) adds the two-leg channel bound and shows which premises carry the λ = 1/2 result. See the [findings](../research/notes/2026-12-31-independent-replication.md) and [compiler receipts](independent/receipts). This supersedes the "not yet built" remarks above. The exact full-import package build has since [passed](independent/receipts/full-import/README.md). Further independent agent scrutiny remains open; human review is not required.

## Proposed extensions (not canonical)

- [Module 9 draft](proposals/2027-01-01/Module9_GaugeHolonomyAndCosmology.lean) proposes Q05/Q06/Q13 conditional identities. The [Round 2–3 audit](../research/notes/2027-01-01-round2-round3-formalization.md) links exact declarations, notes the compact-phase counterexample and endpoint-ratio premise, and identifies kernel/reproduction gates. As published, four of its five theorems pass the kernel check and `adjugate_flrw_redshift_law` fails. A [repaired copy](repaired/2027-01-01/Module9_GaugeHolonomyAndCosmology.lean) adds two `ring` steps, changes no statement, and passes ([receipts](independent/receipts/full-import/README.md)). Do not promote until independent agent checks are complete. Q21 proposes a separate chiral charge and matter-sector extension.
- [Module 10 draft](proposals/2027-01-01/Module10_RCHOQuantumNumbersAndAnomalies.lean) proposes rational quantum-number/anomaly table (Q17/Q18/Q21); [Module 11 draft](proposals/2027-01-01/Module11_SpinorDoubleCoverAndPauliExclusion.lean) proposes spinor/exchange identities (Q12). [Round 4–5 audit](../research/notes/2027-01-01-round4-round5-formalization.md) identifies anomaly-preserving alternate charge assignments and exchange-sector nonuniqueness; neither draft has a kernel receipt.

## Round 6–7 proposals

[Module 12](proposals/2027-01-01/Module12_RayleighHierarchyAndNeutrality.lean) and [Module 13](proposals/2027-01-01/Module13_ThreeGenerationCirculantAndLoopDet.lean) are imported source drafts (not kernel-verified or canonical). [Independent algebraic controls](../research/notes/2027-01-01-round6-round7-formalization.md) identify the weighted-neutrality and unique-family-count gaps and the determinant phase interface defect. See [research map](research-map.md).

## Round 8–9 proposals

[Module 14](proposals/2027-01-01/Module14_OctonionColorTrapping.lean) and [Module 15](proposals/2027-01-01/Module15_GravitationalLensingAndDarkMatterBounds.lean) archived unchanged as source proposals. The new drafts cover remaining question areas; source Round 9 filenames vary from the actual artifacts. [Audit and controls](../research/notes/2027-01-01-round8-round9-formalization.md). Neither has a kernel receipt; canonical reference remains Modules 1–8.

## Round 10–11 proposals

[Module 16](proposals/2027-01-01/Module16_FiniteBandwidthAndRayleighScaling.lean) and [Module 17](proposals/2027-01-01/Module17_CausalArrowAndFlatPatchRadar.lean) are source proposals. [Audit](../research/notes/2027-01-01-round10-round11-formalization.md) records collective/per-source grain mismatch, private-clock shift counterexample, nonmetric triangle limitation. Neither kernel-verified; canonical unchanged.

## Round 12–13 proposals

[Module 18](proposals/2027-01-01/Module18_BellTsirelsonAndBornUniqueness.lean) and [Module 19](proposals/2027-01-01/Module19_CosmologicalRedshiftAndVacuumCancellation.lean) are proposed partial pure-core mirrors. [Audit](../research/notes/2027-01-01-round12-round13-formalization.md) records missing general Gram/measurement premises, finite-interval redshift counterexample and additional coupling assumptions. Canonical remains Modules 1–8; no new kernel verification.

## Round 14–15 proposals

[Module 20](proposals/2027-01-01/Module20_LoopHolonomyAndRCHOAnomaliesCore.lean) and [Module 21](proposals/2027-01-01/Module21_SphaleronBLAndSpinorDoubleCoverCore.lean) are source partial pure-core mirrors. [Audit](../research/notes/2027-01-01-round14-round15-formalization.md) records a stronger color center/representation-conjugacy control, CP basis issue and discrete spinor limitation. No kernel receipt; canonical unchanged.

## Network twist proposals

[Network twist](proposals/2027-01-01/network_twist/README.md): four files that compile against the canonical formulation under Lean 4.15.0 with a subset of Mathlib, no `sorry`, [receipt](proposals/2027-01-01/network_twist/receipts/check-output.txt). They propose links as their own objects, because canonical links (differences of node states) leave no twist around a loop. This is an open decision and the canonical definitions are unchanged. No independent review yet. [Note](../research/notes/2026-12-31-network-first-twist.md).

## Emergent space and metric proposals

[Emergent space](proposals/2027-01-01/emergent_space/README.md): two files that compile against the canonical formulation under Lean 4.15.0 with a subset of Mathlib, no `sorry`, [receipt](proposals/2027-01-01/emergent_space/receipts/check-output.txt). They define order, distance, topology, dimension at a scale and one best-fit metric per region from clocks and links alone. Canonical definitions are unchanged. No independent review yet. [Note](../research/notes/2027-01-01-emergent-space-definition.md).

## Round 16–19 proposals

[Module22](proposals/2027-01-01/Module22_ThreeGenerationC3AndV16LedgerCore.lean), [Module23](proposals/2027-01-01/Module23_UnifiedColorFamilyAndKoideCore.lean), [Module24](proposals/2027-01-01/Module24_CKMTrineUnitarityAndJarlskogCore.lean) and [Module25](proposals/2027-01-01/Module25_ElectroweakSymmetryBreakingCore.lean) remain source drafts, not kernel checked. [Round16–17 audit](../research/notes/2027-01-01-round16-round17-formalization.md); [Round18–19 audit](../research/notes/2027-01-01-round18-round19-formalization.md). The new source draft coverage does not supersede the canonical model or its full-import receipt.

## States in internal dimensions

[Five proposal files](proposals/2027-01-01/internal_dimensions/README.md) that compile against the canonical formulation under Lean 4.15.0 with a subset of Mathlib, no `sorry`. Canonical definitions are unchanged. No independent review yet. [Note](../research/notes/2027-01-01-option-c-internal-dimensions.md).

## Twist carried by frame changes

[One proposal file](proposals/2027-01-01/link_twist/README.md) that compiles against the canonical formulation under Lean 4.15.0 with a subset of Mathlib, no `sorry`. Canonical definitions are unchanged. No independent review yet. [Note](../research/notes/2027-01-01-option-d-link-twist.md).

## Node orientations

[One proposal file](proposals/2027-01-01/node_orientation/README.md) that compiles against the canonical formulation under Lean 4.15.0 with a subset of Mathlib, no `sorry`. It evaluates links that compare node orientations, and the result is negative: such links make the origin of states special. Canonical definitions are unchanged. No independent review yet. [Note](../research/notes/2027-01-01-option-e-node-orientation.md).

## Link delays

[One proposal file](proposals/2027-01-01/link_delay/README.md) that compiles against the canonical formulation under Lean 4.15.0 with a subset of Mathlib, no `sorry`. Canonical definitions are unchanged. No independent review yet. [Note](../research/notes/2027-01-01-option-b-link-delays.md).

## Round 21–22 independent verification

[Module28 repaired](repaired/2027-01-01/Module28_ManifoldWindowBathtubAndWLSBoundsCore.lean), [Module29 repaired](repaired/2027-01-01/Module29_HorizonAreaLawAndLandauerCore.lean) and [three controls](independent/Round21Round22Controls.lean) pass Lean 4.15.0 with standard-only axiom reports. The originals failed and remain archived; both original Python bridges reran successfully. [Independent receipt and interpretation limits](../research/notes/2027-01-01-round21-round22-independent-audit.md). These are conditional outside-model artifacts; not promoted.

## Round 39–40 proposals and controls

[Module45 repaired](repaired/2027-01-02/Module45_ProperTimeTwinInequalityAndDopplerCore.lean) and [CFSBridge repaired](repaired/2027-01-02/CFSBridge.lean) pass independent Lean 4.15.0 checks; [audit and numerical controls](../research/notes/2027-01-02-round39-round40-independent-audit.md) document 26 audited declarations and conditional limitations, including CFS scalar-kernel and action/gradient counterexamples. Not canonical.

## Round 41–42 proposals and controls

[Module46 repaired](repaired/2027-01-02/Module46_EnergyMomentumDispersionAndNullFluxCore.lean), [CFS analytical condensation repaired](repaired/2027-01-02/CFSAnalyticalCondensation.lean) and [independent audit](../research/notes/2027-01-02-round41-round42-independent-audit.md): 23 checked theorem/control declarations, exact archived Python replication and resolved Hessian null-mode/gap counting. Physical stress-energy, rank/distinctness selection and strict spatial causal support remain open. Not canonical.
