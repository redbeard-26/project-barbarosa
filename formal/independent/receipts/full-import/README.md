# Full-import build receipts (2027-01-01)

Lean 4.15.0 and Mathlib v4.15.0, both built from source, with `import Mathlib`.

| File | Result | Receipt |
|---|---|---|
| [Canonical revision](../../../repaired/2026-12-31/EmergentSpacetime.lean) | `lake build` completes. 21 audited theorems, no `sorryAx` | `lake-build-output.txt` |
| [Independent checks](../../IndependentChecks.lean) | passes | `independent-checks.txt` |
| [Module 9 draft](../../../proposals/2027-01-01/Module9_GaugeHolonomyAndCosmology.lean), appended to the canonical file | 4 of 5 theorems pass; `adjugate_flrw_redshift_law` fails | `module9-as-published.txt` |
| [Module 9 repaired](../../../repaired/2027-01-01/Module9_GaugeHolonomyAndCosmology.lean), appended the same way | all 5 pass, no `sorryAx` | `module9-repaired.txt` |
| Starter `AxiomFirewall.lean` | fails (`clock_quotient_is_3D`) | `starter.txt` |
| December 31 source revision | fails | `original-revision.txt` |

To repeat the canonical build:

```sh
cd formal/repaired/2026-12-31
lake build
```

Do not run `lake update`; `lake-manifest.json` pins every dependency to the commits in Mathlib v4.15.0's own manifest. `lake exe cache get` should shorten the build, but prebuilt downloads were blocked here and that step was not tested.

To repeat the Module 9 check, from the same folder after the build:

```sh
cat EmergentSpacetime.lean ../2027-01-01/Module9_GaugeHolonomyAndCosmology.lean > /tmp/module9_check.lean
lake env lean /tmp/module9_check.lean
```

`lake-build-output.txt` keeps only the lines about this project. These checks were run by an AI agent and have not been repeated by another one. They show that the proofs are valid, not that the premises describe nature.
