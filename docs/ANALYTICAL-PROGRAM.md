# Analytical program and campaign queue

## Purpose and status

The A01–A12 queue puts algebraic genealogy, shared factors, and assumption reduction ahead of further time reconstruction. Every campaign is proposed. The queue names sources and questions; it does not claim that a general analytic engine or any cross-lab workflow already exists. B05 checks catalogue structure and two known identities only.

## First five formula targets

These are the first five questions in order. The explanations state what a future worker should trace, not completed findings.

1. **A01 · Genealogy of $E=mc^2$ — P001/F09.** Follow the record's declared parents to conserved four-momentum and null rays. Mark where the common energy zero and symmetric-emission boundary enter. The relation is conditional on those premises; writing its genealogy does not establish a new mass measurement.
2. **A02 · $c^2$ across physics — P001/F02, P001/F08–F09, P018/F03, P022/F02 and P071/F03.** Put each appearance of $c^2$ beside its units, frame and source assumptions. The same symbol is a dimensional speed conversion in these formulae, not five independent determinations of a numerical constant.
3. **A03 · Shared relativistic factors — P001/F08, P018/F03 and P022/F04.** Compare occurrences of $\gamma$ and proper time, recording which coordinate time and velocity each relation holds fixed. A shared algebraic factor alone does not make the models or observables identical.
4. **A04 · Eliminate time — P022/F04.** Starting from the conditional integrated-share equations $C_i=b_iT+(1-b_i)\tau$, ask what can be removed when the same $T$ and $\tau$ occur in several records. A valid elimination must report the residual degeneracy and the continuum-integration premise.
5. **A05 · Eliminate mass — P018/F03 and P001/F02.** Relate the receiver's fixed-momentum response to its stated energy shell, then identify which rest-energy variables can be removed. Keep the receiver boundary and equilibrium assumptions explicit.

```mermaid
flowchart LR
  A01["A01 · P001/F09\ngenealogy and boundary"] --> A02["A02 · P001/P018/P022/P071\nwhere c² enters"]
  A02 --> A03["A03 · P001/P018/P022\nshared relativistic factors"]
  A03 --> A04["A04 · P022/F04\neliminate time"]
  A04 --> A05["A05 · P018/F03 + P001/F02\neliminate mass"]
  A05 --> gate["Check sources, dimensions, frames,\nbranches and remaining freedom"]
  gate -->|separately reviewed| next["Only then propose a\ntime-reconstruction protocol"]
```

### Provenance and circularity of $c$

The five listed relation groups expose $c$ in distinct forms: $pc$ in the P001/F02 norm; $Mc^2$ in P001/F08–F09; the receiver shell and velocity response in P018/F03; a causal-spread identity in P022/F02; and normalized $z=pc/U$ in P071/F03. These records share ancestors and imports. In particular, P001's emission and invariant relations are not independent measurements, and P022/P071 are conditional on their displayed premises. Dimensional analysis identifies $c$ as a speed conversion. This queue does not infer a numerical $c$ from five independent observations or remove circularity by counting equations.

## Queue A01–A12

Lab names below match the exact keys in `docs/pins.json`. Each question is proposed and any lab listed is prospective context.

| ID | Campaign | Labs | Question |
|---|---|---|---|
| A01 | Genealogy of $E=mc^2$ | SEED-G, SEED | Which declared ancestors and boundaries lead to the P001 mass-energy relation? |
| A02 | $c^2$ across physics | SEED, objectivity | How does the same speed conversion enter distinct formula families, and where do their premises differ? |
| A03 | Shared relativistic factors | time-matters, SEED | When the same relativistic factor appears in multiple models, which frames, rates and held-fixed quantities are shared? |
| A04 | Eliminate time | SIRA, time-matters | What parameter combinations remain after eliminating the common time variables from stated process-rate relations? |
| A05 | Eliminate mass | mass-confusion, SEED | Which receiver response relations permit elimination of a rest-mass variable, and under what boundary assumptions? |
| A06 | Pressure | SIRA, MATTER | Which pressure and geometry records identify a static source, and which degeneracies remain? |
| A07 | Electromagnetism and inertia | objectivity, SEED | Which electromagnetic energy terms enter the stated inertial relations, and what is assumed about the boundary? |
| A08 | Process rates | time-matters, ASAP | Which process-rate claims are identities, calibrated models, or open observational questions? |
| A09 | Internal energy and mass | MATTER, objectivity | How do internal energy and mass enter the selected material models and their units? |
| A10 | Fundamental constants | SEED, AVED | Which constants are inputs to each model, and which combinations are actually identifiable? |
| A11 | Redshift and time matter | ASAP, DFID | What observation history, light-cone and calibration inputs are needed for a future redshift comparison? |
| A12 | Minimal shared premises | SEED-G, SEED, SPECIAL-THEORY-OF-OBJECTIVITY, objectivity, time-matters, mass-confusion, MATTER, SIRA, AVED, ASAP, DFID, research-boilerplate | What is the smallest explicit premise set shared across the reviewed questions? |

The pinned `objectivity` repository (labelled OBJECTIVITY in prose) and `SPECIAL-THEORY-OF-OBJECTIVITY` are separate repositories and separate pins. They must not be merged into one lab or premise set. A12 lists all twelve pinned labs as possible context; it does not claim they have been reviewed for that campaign.

## Roles and scheduling

BABE, FRACTALS, HARMONY and LEXIS can enter the queue once they provide formalized equations, scope and a pinned revision. The research-boilerplate pin is infrastructure. It supplies no physical premise by default.

Use a 1+3 schedule. One coordinator freezes the question and integrates the results. Three workers can cover source mapping, derivation and independent challenge. Rotate responsibilities for independent verification. A worker cannot review their own result. Roles can be combined or sequenced. For B01 jobs use the existing claim, submit and review operations with distinct worker and reviewer identities. The analytical examples run separately.

| Role | Responsibility |
|---|---|
| Archivist | Records exact pins, hashes, plans, commands, results, errors and retained revisions. |
| Historian | Traces genealogy and dated context while keeping provenance and prior-work claims separate. |
| Algebraist | Hand-derives and translates bounded symbolic relations under declared assumptions. |
| Analyst | Checks variables, dimensions, frames, data boundaries, branches and uncertainty. |
| Connector | Maps shared and differing premises across named labs without merging their identities. |
| Theorist | States conditional models, derives consequences and identifies missing premises. |
| Skeptic | Builds counterexamples and tests premise removal, limiting cases and alternative explanations. |
| Verifier | Independently reproduces a result and records corrections without reviewing its own work. |
| Librarian | Maintains the pinned-source index, references and precise lab-name mapping. |
| Editor | Keeps the reader-facing explanation, status vocabulary and handoff clear and accurate. |
| Governor | Acts as the coordinator who freezes scope, assigns three worker slots, integrates and arbitrates. Scientific acceptance remains the author's decision. |

## Levels and statuses

Levels describe mathematical or scientific maturity. Workflow status is separate and may be proposed, queued, in progress, blocked, checked, reviewed, accepted, rejected or superseded. No campaign is advanced beyond `proposed` here.

| Level | Name | Meaning |
|---|---|---|
| L0 | notation | Symbols and conventions are declared. |
| L1 | algebra | Algebraic transformations are checked. |
| L2 | equivalent representation | Two representations match under an explicit map. |
| L3 | variable elimination | A named variable is removed and the remaining freedom is stated. |
| L4 | families linked | A relation between formula families has explicit premises. |
| L5 | known result different premises | A known result is recognized while premise differences remain visible. |
| L6 | redundant assumption | An assumption is shown redundant for a specific conclusion. |
| L7 | nonidentifiability | Distinct admissible targets produce the same record. |
| L8 | possibly new math | A mathematical candidate exists; no novelty claim follows from this label. |
| L9 | testable prediction | Model, coupling, observable and discriminating outcome are stated. |
| L10 | independent confirmation | Independent confirmation has been reviewed and recorded. |

## Operation taxonomy

The OP labels are a proposed vocabulary. They do not assert that a tool currently executes these operations.

| ID | Name |
|---|---|
| OP01 | Rearrangement |
| OP02 | Substitution |
| OP03 | Elimination |
| OP04 | Factorization |
| OP05 | Differentiation |
| OP06 | Integration |
| OP07 | Series expansion |
| OP08 | Dimensional reduction |
| OP09 | Inversion |
| OP10 | Generalization |
| OP11 | Limit analysis |
| OP12 | Symmetry analysis |
| OP13 | Assumption removal |
| OP14 | Structural matching |
| OP15 | Cross-domain derivation |
| OP16 | Counterexample generation |

## Scope boundary

No simulation, external-lab script or registry-string execution is part of this program. A mathematical identity is not a policy approval, cross-lab agreement, experiment or scientific acceptance. Any time-reconstruction study needs its own reviewed protocol after the earlier questions are adjudicated.
