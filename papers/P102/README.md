# P102 · Two windows and their union

[Working paper](paper.pdf) · [LaTeX source](paper.tex) · [Final equations](final-equations.tex) · [PNG](final-equations.png) · [SVG](final-equations.svg) · [Registry](registry.json) · [Combined graph](../../atlas/README.md#p102--revision-1)

[Chapter 31](../../atlas/sto.html#R200-F01) · [R200 run](../../experiments/R200/RUN-001.md) · [E-167](../../FINDINGS/EVIDENCE.md) · [Reader summary](../../FINDINGS/session-21.md)

Unknown positive species calibration and common gains can be tested using the same latent count boxes for two disjoint windows and their exact union. For a common log half-width the nominally incompatible ratio-order case has an exact threshold given by simple cycles of a seven-node constraint graph. Equality is a separate condition. All counts, gains, and constituent action weights are positive in accepted fits.

| Target | Pages | Main implication |
|---|---|---|
| F01–02 | 1 | Actions add before readout gains. Union ratio strictly between constituents or all coincide. |
| F03 | 2 | Exact projected ratio polygon and joint interval construction. |
| F04 | 3–6 | Linear test, boundary proof, graph threshold and difficult control. |
| F05 | 7 | Joint linear formulation with equal known readout gains. |
| All | 8 | Model-specific final mathematical formulations. |

~~~mermaid
flowchart TD
  P["P101/F01–F05 · independent windows"] --> A["F01 · add actions"]
  A --> B["F02 · exact ratio order"]
  B --> C["F03 · ratio polygons"]
  C --> D["F04 · linear feasibility"]
  D --> T["F04 · cycles and attainment"]
  A --> E["F05 · known gains"]
  T --> X["Exact controls and independent review"]
  E --> X
~~~

[Plan 1f25e00](../../experiments/R200/PLAN.md) preceded execution at 5b0cd9712051de03a7d83067d850e2f39c451477. The [source review](../../experiments/R200/sources.md) records the STO comparison at 27f8d868ed16cc121bd908dd641cb5859611d6a4. [Construction](../../experiments/R200/construction.md) · [Independent threshold proof](../../experiments/R200/review.md) · [Threshold review](../../experiments/R200/threshold-review.md) · [Joint-code review](../../experiments/R200/joint-review.md). Examples were visible development controls. The exact graph and cubic obstruction were developed during the review.

## Reproduction

~~~sh
.venv/bin/python experiments/R200/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
(cd papers/P102 && tectonic --only-cached paper.tex && pdftocairo -f 8 -l 8 -singlefile -png -r 180 paper.pdf final-equations && pdftocairo -f 8 -l 8 -svg paper.pdf final-equations.svg)
~~~

[Render record](render.txt) · [Registry replay](registry-replay.txt) · [Pinned replay](../../experiments/R200/verification.txt). Exact controls cover selected formulas and witnesses; the general mathematical implications rely on the proofs. Physical acceptance and experimental validation remain outside this study.
