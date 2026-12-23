# Working on the STO formula atlas

**Completed · [R171 · Multiple clocks and constants](../experiments/R171/PLAN.md)**
Start at [chapter 01, node N](../atlas/sto.html#N). Can three transitions distinguish two changing parameters? The plan is frozen at ff6c51e. [Chapter 02 results](../experiments/R171/RUN-001.md) are available. [Chapter 03](../experiments/R172/RUN-001.md) covers a calibrated fourth transition. [Chapter 04](../experiments/R173/RUN-001.md) tests shared measurement errors. [Chapter 05](../experiments/R174/RUN-001.md) relaxes known magnitudes. [Chapter 06](../experiments/R175/RUN-001.md) compares clock histories and spatial gradients. The prompts below are examples for replay.

## Start a session

Use one of these requests in the EUREKA workspace.

- **One step** — “Work through R171/F01 only. Show every cancellation, check it independently and stop at the reference change. Save the derivation for the next session.”
- **Full chapter** — “Execute R171 under the frozen plan. Derive and challenge F01–F05, publish the reviewed chapter in atlas/sto.html and merge the verified PR.”
- **Resume** — “Resume R171 from HANDOFF.md. Show the last verified equation and continue with the first unfinished target.”

For a new chapter, replace the ID and start by freezing a [plan](../templates/PLAN.md) for one unresolved question from the previous chapter. Preserve the [tree](STO-FORMULA-TREE.md) and check the [ranked queue](NEXT-FIVE.md) for duplicate work.

## Chapter 02 work order

~~~mermaid
flowchart TD
    N[R170 N · hidden variation] --> A[F01 · ratios and reference]
    A --> B[F02 · log sensitivities]
    B --> C[F03 · recover changes]
    B --> D[F04 · invisible changes]
    C --> E[F05 · finite ambiguity]
    D --> E
    E --> R[Independent review]
    R --> H[HTML chapter and next question]
~~~

**First page of the notebook.** Write hνᵢ = L Fᵢ(x,y) for A, B and C at the same event. Keep the three readings visible. Form ν_A/ν_C and ν_B/ν_C before differentiating. Use ν_A/ν_B from those same readings as a consistency check. Then choose A as the reference and repeat. If C is a reference, its response can still depend on both parameters.

## Repeat for each target

1. **Name the input.** Cite parent equations, source commit, frame, units, domain and fixed quantities. Mark every introduced law.
2. **Derive by hand.** Show each substitution, cancellation, differentiation or inversion. Record the condition before any division.
3. **Challenge independently.** Use an exact positive example and a failing or singular case. Ask a separate reviewer to reconstruct the critical step. Retain the failed argument and correction.
4. **Record the boundary.** State what the observable determines, what remains ambiguous and which assumption would change the answer. Distinguish an identity, a conditional inference and an obstruction.
5. **Leave a restart point.** Append the target ID, reviewed equation, unresolved branch and next operation to the run record. For a partial session update HANDOFF.md and leave unfinished nodes open.

## Close a chapter

Keep the derivations readable offline in [atlas/sto.html](../atlas/sto.html). Preserve old anchors. Give new nodes stable IDs such as R171-F01. Include the graph, inputs, derivations, controls, limitations, sources and one next question. Link the run record and findings in both directions. Check navigation at phone and desktop widths.

After adjudication update the evidence ledger, findings index and relevant priority rationale. Commit priorities before regenerating the board. For R171 create the exact check during execution and run from the repository root with the configured environment.

~~~sh
.venv/bin/python experiments/R171/check.py
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff --check
~~~

Capture full output, versions, plan and execution commits, failures, reviewer findings and throughput. Update this page's start link and HANDOFF.md. Push the research branch, verify the PR head and required checks, merge preserving commits, then verify origin/main. A finished chapter may end in an obstruction. Empirical testing requires a separate protocol.
