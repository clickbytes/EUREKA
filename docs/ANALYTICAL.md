# EUREKA · Analytical Research Framework

**Derive what is unknown from what is already known.**

New work begins with the [analytical campaigns](ANALYTICAL-PROGRAM.md) and [mode settings](../research-mode.json). The coordinator selects five connected formula targets, commits a plan before tests, and assigns source review, derivation and independent challenge. Use proofs, symbolic checks, dimensional analysis, historical reconstruction and existing measurements with their uncertainties. Keep simulations out of this workflow. The legacy experiment archive remains reproducible separately.

~~~mermaid
flowchart TD
 S[Established equations and definitions] --> D[Register symbols, units and sources]
 L[Pinned laboratory documents] --> D
 M[Existing measurements with calibration] --> D
 D --> P[Check ancestry and physical context]
 P --> X[Derive or eliminate]
 X --> V[Prove, check branches and seek counterexamples]
 V --> F[Archive equivalent forms and rejected arguments]
 V --> R[Independent review and literature check]
 R --> A[Paper, atlas and local feedback]
 A --> D
~~~

## First run

Use the configured environment from the repository root. The full clock check needs three pinned labs. Initialize only missing required inputs, without recursion. Positive monomial queries work independently of source worktrees.

~~~sh
git submodule update --init -- related/SEED related/time-matters related/SPECIAL-THEORY-OF-OBJECTIVITY
.venv/bin/python tools/check.py --analytical --pins
.venv/bin/python tools/analytical.py program
.venv/bin/python tools/analytical.py sources
.venv/bin/python tools/analytical.py discover SIRA
.venv/bin/python tools/analytical.py show P022/F03
.venv/bin/python tools/analytical.py clock
~~~

Discovery returns bounded untrusted text from pinned Git objects. Review the exact context and commit before admitting a formula. An available anchor means the text was found. It gives no independent support for the proposition. [Adapter scope and versions](../experiments/B05/sources.md).

## From a parameter to a result

~~~sh
.venv/bin/python tools/analytical.py atlas c
.venv/bin/python tools/analytical.py eliminate PHY.SR.ENERGY.001 PHY.GR.RADIUS.001 m
.venv/bin/python tools/analytical.py connect
.venv/bin/python tools/analytical.py show DER.MASS.002
.venv/bin/python tools/analytical.py infer E0 --known rs G c --using PHY.SR.ENERGY.001 PHY.GR.RADIUS.001
.venv/bin/python tools/analytical.py infer E0 --known rs G --using PHY.SR.ENERGY.001 PHY.GR.RADIUS.001
.venv/bin/python tools/analytical.py infer E0 --known rs FP --using DER.MASS.002
~~~

[Atlas of c](../atlas/parameter-c.md) lists seven routes among the curated positive relations, including the five author examples. A definition path marks an input already using the target. An absent path leaves independence unresolved. For example, an energy inferred from mass by multiplying by the very same $c^2$ cannot independently determine $c$. The registry cannot infer that calibration from an energy label.

The connect command searches one elimination followed by one factor match across the base registry. It groups equivalent equations by their positive solution while retaining both derivation histories. A symbol match suggests a bridge for review. The [mass example](../derivations/cross-project/mass.md) states the specific system identification. A human names retained operations in [steps.json](../derivations/steps.json). The show, infer, feedback and eliminate commands replay these steps and inherit their premises. Removing a selected row leaves other selected equations intact, even if a derived row still relies on the omitted source. Consult the closure before treating deletion as premise independence.

The infer command gives an exact formula or a scaling witness under positive equalities. Its input names are assumed known, with compatible values. It cannot verify numeric calibration, inequalities or prose conditions. See the [proof and operation coverage](../transformations/README.md). The [clock comparison](../derivations/cross-project/clock.md) follows its own explicit symbolic proof because signed momenta, sums and unknown functions fall outside the monomial grammar.

## One record per equation

Paper registries remain authoritative for paper IDs. The linked [formula extension](../formulas/registry.json) stores a variable dictionary and rows in the form product of powers equals a positive rational. Each variable carries meaning, SI unit and exponents ordered by kg, m, s, A. A symbol has one meaning inside its scope. The [clock dictionary](../formulas/clock.json) keeps its signed momentum separate. For a new relation supply a unique ID, source, kind, domain, experimental status, parents and integer powers. Every variable is positive here. An input hypothesized by the lab has kind hypothesis. A derivation cannot discard that status. Display strings, Markdown, TeX and upstream code are never evaluated as formulas.

Source attachments resolve lab, Git path, pin, publication and excerpt through [mappings](../integrations/mappings/sources.json). These are local provenance links. SEED-G's index and MATTER's context inform review. There is no live graph synchronization or claim of schema-level interchange. Update the parameter view after review with `.venv/bin/python tools/analytical.py atlas c > atlas/parameter-c.md`. Run analytical checks again.

## Adjudication and feedback

~~~sh
.venv/bin/python tools/analytical.py review experiments/B05/submission.json
.venv/bin/python tools/analytical.py feedback SEED-G DER.MASS.002
.venv/bin/python tools/analytical.py feedback time-matters CLK03
~~~

Review checks required fields only. Its output never authorizes publication. A novelty candidate additionally needs a literature record and independent review. This workflow has no automatic discovery approval, formal proof assistant or automated experimental validation. Feedback emits a local JSON draft addressed to a pinned lab. No repository write, message or submission occurs. The [role and campaign catalog](../integrations/campaigns.json) governs scheduling. Existing [batch tools](BATCHES.md) and [B04 replay](TRANSFORMS.md) stay separate.

## Session 07 · Parameter views

Run `.venv/bin/python tools/analytical.py atlas NAME` for c, G, hbar, alpha or k_B. [Curated discussions](../formulas/constant-routes.json) supplement generated monomial routes. Alpha and k_B are explanatory views only. They are outside the monomial solver. To refresh the checked files use

~~~sh
for key in c G hbar alpha k_B; do
  .venv/bin/python tools/analytical.py atlas "$key" >"atlas/parameter-$key.md"
done
~~~

For both local graph checks install jsonschema 4.25.1 as described in [the handoff](../HANDOFF.md). See the [five decisions](../FINDINGS/session-07.md).
