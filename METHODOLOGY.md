# Comparative derivation protocol

## Current analytical mode

Follow [the analytical workflow](docs/ANALYTICAL.md). No simulations enter new research. Use a committed protocol, explicit equations and units, branch conditions, proofs, symbolic counterexamples and existing measurements with declared uncertainty. Record negative results and dependency graphs. Prior numerical protocols below document historical studies. The [campaign program](docs/ANALYTICAL-PROGRAM.md) precedes further reconstruction work.


## 1. Freeze a question

Create experiments/Rnn/PLAN.md before collecting evaluation evidence. Identify the observable, competing models, assumptions allowed per arm, forbidden targets, input revisions, unit convention, budget, controls, tolerances and stop rule. Commit the plan separately. Preserve deviations in a dated amendment. Anything inspected during design is development evidence.

## 2. Establish what the symbols mean

Record system boundary, observer, dimension, sign, domain, quantity held fixed and measurement procedure. Distinguish rest energy from kinetic energy, an isolated apparatus from its receiver, a rate ratio from an absolute clock rate and process evolution from proper time. State if c denotes a speed bound, a measured photon speed or an invariant of frame transformations. Their equality needs justification.

## 3. Derive and challenge

- Write each model independently. Name substitutions, eliminations, inverse operations, discarded roots and integration constants. For series give the expansion variable, regime, retained order and remainder.
- Try symmetry arguments, dimensional checks and limiting cases. A shared dimension does not establish a law. Run a second route with genuinely different premises or mark shared dependencies.
- Remove one premise at a time. Search for a counterexample satisfying all remaining premises. Failure to find one within budget is inconclusive. Claim minimality only relative to the tested premise space.
- Test whether differences survive a change of units, energy origin, frame or parameterization. For a thought experiment specify preparation, conserved quantities, observer, interactions, measured outputs and uncertainty.
- Separate a mathematical countermodel from an empirical competitor. Compare the latter against published data with calibration, uncertainty, covariance and fitted parameters stated. Freeze held-out predictions before accessing evaluation data.
- Search prior work, record query date and source locations. Rediscovery is valuable. With incomplete literature coverage keep novelty unresolved.

## 4. Publish and preserve

Each Pnnn folder owns paper.tex, paper.pdf, final-equations.tex, PNG, SVG, registry.json and verification instructions. Use the template. The last page should let a reader compare models without opening the code. Cite inline or via bibliography before the final equations. Update the atlas and add a reproducible check for each new formula family.

A registry row contains a local ID, model, status, parents, expression, domain and check. Use A for assumptions, D for intermediate derivations and F for final equations. Order parents before children. Every independent route gets a distinct node. Expressions are display data. Verification code must be reviewed separately. For reuse cite repository, commit, paper revision and local ID, e.g. P001@1/F02 plus Git SHA. Carry all upstream assumptions and evidence limits. Record supersession and downstream impact when changing a result. Never use a later consequence as its own premise.

| Status | Meaning |
|---|---|
| KNOWN | Established result with a source or standard derivation |
| REDISCOVERED | Recovered independently and then matched to prior work |
| EQUIVALENT | Explicit reversible mapping on the stated domain |
| DERIVED | Implication checked under listed premises |
| CONDITIONAL | Additional hypothesis still needs justification |
| COUNTEREXAMPLE | Witness against a stated implication |
| CANDIDATE | Proposed relation awaiting checks and prior-art review |
| PREDICTIVE | Observable and evaluation protocol specified before evaluation |
| REFUTED | Failed under the stated test, with evidence retained |
| UNRESOLVED | Evidence or assumptions insufficient |

These labels summarize a result. Keep separate records for mathematical correctness, empirical support and novelty. Each run log records commit, environment, commands, seed if relevant, data hashes, residuals, failures and decision. Record conflicting evidence alongside prior entries.

## 5. Tool boundaries

Today Python and SymPy check explicit identities. Tectonic and Poppler publish them. The atlas renders a Mermaid dependency graph. Local parents precede children. Cross-paper parents use Pnnn/ID at the current repository revision. Validate the combined graph before adding P002. Add numerical libraries for measured needs, Lean for selected proofs, Z3 for bounded consistency and C++ or CUDA only after profiling. Symbolic simplification is neither a formal proof of every premise nor a test of nature.

## 6. Five-target research turns

Begin each research turn with a graph of five formula targets, including
their hypotheses, parent equation IDs and pinned source references.
Edges distinguish derivation, equivalence, approximation and analogy.
Freeze the plan in a separate commit before executing its tests.
A target may be a consequence of an earlier turn. Record a proof,
counterexample or explicit unresolved obstruction for every target.
Update the atlas, findings, manuscripts, equation sheets, tests and
handoff after execution. End with five proposed targets for the next
turn. Preserve prior IDs and failed attempts.

In coordinated turns, use three high-reasoning Luna agents when available
and explicitly requested. Assign disjoint proof/check branches. The coordinator
reviews their actual equations, negative controls and measurement domains before
integration. Draw direct graph edges from the project's own pinned upstream
formula IDs, especially Objectivity, SPECIAL-THEORY-OF-OBJECTIVITY,
time-matters, SEED and SIRA. Compare reversible transforms, normalization,
units, approximations and source statuses. Record disagreements at the
original formula level, including when a native claim is reproduced under
its own premises. Keep upstream hypotheses conditional and source repositories
read-only. A failed implication or a missing measurement is a result.

## Choosing the next five transformations

Start from an unresolved discrepancy, an unexpected equivalence or a counterexample
in the preceding turn. State why it matters and which earlier result would change
the direction. Connect the five targets with named parent equations, including
a comparison with a different pinned model or measurement convention. Include
a competing explanation and a control that can separate it. For each possible
outcome, record what the next graph should investigate. Select the next five
after reviewing the evidence. Keep the original plan and date any amendment.
