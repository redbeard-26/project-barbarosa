# Groups within groups: a nested particle rule (31 December 2026)

## Linkage record

- **Questions and tests:** Q01, Q03, Q04, Q12, Q20; B-003 (#3) and B-006 (#9); B-TEST-006-27.
- **Lean anchor:** [repaired formulation](../../formal/repaired/2026-12-31/EmergentSpacetime.lean) (unchanged by this work). Declarations are named in the text.
- **Model status:** outside-model proposal and toy evidence. Nothing here amends the canonical model.
- **Review:** AI-run. No independent agent or human has reviewed it.
- **Lean:** grouping is stated in the proposals `Herm2.add_assoc'` and `Herm2.det_add_pureLink` ([network_twist](../../formal/proposals/2027-01-01/network_twist/README.md)). The canonical file has no charge or particle sector (Q18, Q20 gaps).

**Scope of the RCHO statements.** R, C, H and O themselves are only the four division algebras. Charge assignments, left/right grading and the Higgs pairing are choices made in the repo's current particle construction (`rcho_standard_model_clock_audit.py`, `rcho_dirac_yukawa_mass_bridge_audit.py`). Where this note says "RCHO", it means that construction. Its statements are not constraints on the model.

Run `python3 nested_groups.py` (a few seconds). The mass checks use random parts. The charge checks use the one-generation charge list, which matches the saved output of the clock audit.

## The rule

1. Every particle is a group with a 2x2 matrix P, a charge label set from RCHO, and links between its parts. Every part is the same kind of object. No level is the bottom one.
2. Mass squared of a group = the parts' own mass squared, added up, plus the mismatch between each pair of parts. The mismatch inside each part is already counted in that part's own mass.
3. "Massless" means that a part's own mass is small compared with its energy in the group. It is an approximation at the level being described.
4. Parts can be related in two ways, and the repo's particle construction uses both:
   - **Together** (like quarks in a proton): charges add.
   - **In turn** (like the left and right halves of an electron): each half carries the full charge, and the link between them flips one into the other.

## Results

| Check | Result |
|---|---|
| Mass of 27 parts, calculated directly and from 9 groups, 3 groups or single parts | Identical |
| Error from calling parts massless (6 parts, mass/energy = x) | About 0.12 x^2: 0.14% at x = 0.1, 0.001% at x = 0.01 |
| Groups of 1 to 5 RCHO parts (20,348 combinations) | Charge modulo 1 is always set by color type |
| Color-neutral groups among them (6,906) | All have whole-number charge |
| Labels of each RCHO particle from three RCHO parts | Possible for all 8 types |

The charge results follow exactly from the repo's Z6 result, so they hold for groups of any size. The last row compares color type (triality), weak parity, hypercharge and charge only. It does not show that such groups form. One solution always exists: a particle plus a neutral pair. This is why nesting can continue without producing new kinds of charge.

Spin: a spin-1/2 particle made of spin-1/2 parts that exist together needs an odd number of them. Two halves that take turns do not have this restriction.

## Comparison with the repo's particle construction

**Agrees**
- Mass joins an even-grade (left) piece to an odd-grade (right) piece. This is the two-spinor particle.
- Charges of 1/3 and 2/3 appear only with color, at every level of grouping.
- Spin comes from the left action and weak charge from the right action. The rule keeps them separate.

**Requires a change to our earlier picture**
- We described a massive particle as two light links added together. For the electron, each half already has charge -1, so adding would give -2. The halves must take turns. The mass algebra keeps the same form if P is the weighted average of the two halves.
- The halves have different hypercharge (-1/2 and -1). The link that flips them must carry the difference of 1/2. In the repo's construction this is the Higgs pairing. That is a property of the construction, not a premise adopted here.

**Conflicts still open**
- RCHO treats its 32 components as elementary. It has no rule for what is inside an electron, so parts below that level are an addition to RCHO. Reusing the same labels at every level is our proposal.
- A group is only as light as its parts plus their mismatch, unless links contribute negative energy. In 20,000 random groups without link energy, none was lighter than its parts combined.
- The repo's own caution applies: inner parts must be eliminated with their effect on the outside kept, not dropped. In its example, dropping gives 1/2 and eliminating gives 2/3.

## Size without prior space

Proposed definition: a group's size is how far its links to outside particles differ from those of a single matrix. A group is small if outside particles cannot tell it from one matrix. This uses only relations. It has not been simulated.

This replaces our earlier objection to looped light, which assumed a size in existing space. The measurement still constrains the model. Collisions show no electron structure up to a scale of 8.3 to 10.3 TeV (Particle Data Group, 95% confidence, eeee contact limits, https://pdg.lbl.gov/encoder_listings/sxxx005-sumtab.pdf). That is about 16 million times the electron's mass. If the electron has parts that exist together, their links must stay hidden to that energy while nearly all of their mismatch cancels.

RCHO's mass model has a cancellation of this type: three contributions around a loop nearly cancel for the electron (0.040, compared with 2.379 for the tau). It reduces the mass by about 3,500, not 16 million. The left and right halves avoid the problem because they take turns and are not separate parts.
