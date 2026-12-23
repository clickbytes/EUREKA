# Working on the STO formula atlas

[Next 30 minutes](STO-R214-30-MIN.md) · [R214 protocol](../experiments/R214/PLAN.md) · [Session 22 · R212 and R213](../FINDINGS/session-22.md) · [Earlier work graph](STO-45-MIN.md)

Open the [atlas file](../atlas/sto.html) locally. On GitHub, [download the raw HTML](https://raw.githubusercontent.com/clickbytes/EUREKA/main/atlas/sto.html) and open it in a browser. Use Search or Ctrl/⌘ K for a symbol, a phrase or a formula ID such as R171/F05. Single letters such as v and V are case-sensitive. Press Enter for the first match and Escape to close.

Use the last entry in [HANDOFF](../HANDOFF.md) for the current question and the [chapter index](STO-FORMULA-TREE.md#chapter-index) for completed work. Chapters 01–33 are complete. In part VI, try R212/F05 and R213/F03. Compare the shared action interval with and without a reading of the intersection, then inspect the excluded contact at the exact tolerance. The [R214 plan](../experiments/R214/PLAN.md) asks whether counts can distinguish pairwise overlaps from one common part. See the [release guide](../FINDINGS/sto-v0.5.0/README.md).

## Start a session

Use one of these requests in the EUREKA workspace.

- **One step** — “Work through R214/F01 only. Write the six disjoint action pairs for the pair arm before eliminating any gains. Save the derivation for the next session.”
- **Full chapter** — “Execute R214 under its frozen plan. Derive and challenge F01–F05, publish the reviewed chapter in atlas/sto.html and merge the verified PR.”
- **Resume** — “Resume R214 from HANDOFF.md. Show the last verified equation and continue with the first unfinished target.”

For a new chapter, replace the ID and start by freezing a [plan](../templates/PLAN.md) for one unresolved question from the previous chapter. Preserve the [tree](STO-FORMULA-TREE.md) and check the [ranked queue](NEXT-FIVE.md) for duplicate work.

## Worked example · Chapter 02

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

After adjudication update the evidence ledger, findings index and relevant priority rationale. Commit priorities before regenerating the board. For R214 create the exact check during execution and run from the repository root with the configured environment.

~~~sh
.venv/bin/python experiments/R214/check.py
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff --check
~~~

Capture full output, versions, plan and execution commits, failures, reviewer findings and throughput. Update this page's start link and HANDOFF.md. Push the research branch, verify the PR head and required checks, merge preserving commits, then verify origin/main. A finished chapter may end in an obstruction. Empirical testing requires a separate protocol.

## Coverage at every release

Follow the [coverage gate and five research directions](STO-COVERAGE.md). Update the inventory after the chapter, reviews and paper registry are in place. Record changes in registered entries, shared run IDs, HTML steps and scoped chapter reviews separately. Regenerate with `python tools/atlas_coverage.py --write` before the final analytical check.

## Equation typography

The standalone HTML uses native MathML. Select **LaTeX** in the sticky bar to display the source of each typeset formula. Select again to return to mathematical notation. The page carries its own source annotations and works offline.

Edit the TeX in the relevant `annotation` element. To add a display, place one `<code>…</code>` element per line in a `<div class="eq">`. For a mathematical expression in prose use `<code class="tex">…</code>`. Write math-mode source without delimiters, escaping HTML characters. Keep each display line short enough for the narrow layout. Use a single shared label when breaking an equality across rows.

The optional publishing tool uses KaTeX 0.16.22 at build time. From the repository root, with Node and npm available, use a temporary dependency directory.

~~~sh
math_build=$(mktemp -d)
npm install --prefix "$math_build" --ignore-scripts --no-audit --no-fund katex@0.16.22
NODE_PATH="$math_build/node_modules" node tools/atlas_math.cjs --write
NODE_PATH="$math_build/node_modules" node tools/atlas_math.cjs
NODE_PATH="$math_build/node_modules" node tools/atlas_math.cjs --tex > "$math_build/equations.tex"
tectonic "$math_build/equations.tex"
~~~

The last command checks TeX syntax on a temporary compilation sheet. Inspect both mathematical meaning and rendered layout separately. Check the original article or run before changing a derivative, sign, symbol, operator, domain or unit. Preserve the chapter and step anchors used by search.
