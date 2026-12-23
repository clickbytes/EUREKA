# P100 · How much history survives a clock count?

[Working paper](paper.pdf) · [LaTeX](paper.tex) · [Equation sheet](final-equations.png) · [Vector sheet](final-equations.svg) · [Registry](registry.json) · [Combined graph](../../atlas/README.md#p100--revision-1)

[Session 18](../../FINDINGS/session-18.md) · [Offline atlas](../../atlas/sto.html#R191-F01) · [Previous thermal study](../P099/README.md)

A final count can constrain variation without preserving event order. This paper compares calibrated thermal responses, a separate mass-sensitive duration protocol and common-window tests of a two-scale response. The assumptions change across these questions. No measured clock coupling or theory discrimination follows.

The comparison input is STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Each source audit below records its exact uses and substitutions. The EUREKA chain starts at 1b7d8999a86cd5a2ed80749880470a30a9e3ecb6. Registry IDs F01–F08 summarize the eight chapters. Within each chapter the five local targets carry their own R number.

~~~mermaid
flowchart TD
 P099["P099 · calibrated ratios"] --> A["F01 · span"]
 A --> B["F02 · skew"]
 B -. four readings .-> C["F03 · uncertainty"]
 B -. lost order .-> D["F04 · windows"]
 P["R178–179 · point kinematics"] --> E["F05 · duration"]
 A -. different variable .-> E
 D -. time labels .-> F["F06 · common weight"]
 S["STO S1–S4"] -. response assumption .-> G["F07 · integrated scales"]
 F --> G
 C -. log error model .-> H["F08 · fixed relative rates"]
 G -. compare .-> H
~~~

## Evidence and controls

| Registry | Atlas | Study | Inputs | Review | Check | Replay |
|---|---|---|---|---|---|---|
| F01 | [22](../../atlas/sto.html#R191-F01) | [R191](../../experiments/R191/RUN-001.md) | [Sources](../../experiments/R191/sources.md) | [Review](../../experiments/R191/review.md) | [Exact](../../experiments/R191/check.py) | [Log](../../experiments/R191/verification.txt) |
| F02 | [23](../../atlas/sto.html#R192-F01) | [R192](../../experiments/R192/RUN-001.md) | [Sources](../../experiments/R192/sources.md) | [Review](../../experiments/R192/review.md) | [Exact](../../experiments/R192/check.py) | [Log](../../experiments/R192/verification.txt) |
| F03 | [24](../../atlas/sto.html#R193-F01) | [R193](../../experiments/R193/RUN-001.md) | [Sources](../../experiments/R193/sources.md) | [Review](../../experiments/R193/review.md) | [Exact](../../experiments/R193/check.py) | [Log](../../experiments/R193/verification.txt) |
| F04 | [25](../../atlas/sto.html#R194-F01) | [R194](../../experiments/R194/RUN-001.md) | [Sources](../../experiments/R194/sources.md) | [Review](../../experiments/R194/review.md) | [Exact](../../experiments/R194/check.py) | [Log](../../experiments/R194/verification.txt) |
| F05 | [26](../../atlas/sto.html#R195-F01) | [R195](../../experiments/R195/RUN-001.md) | [Sources](../../experiments/R195/sources.md) | [Review](../../experiments/R195/review.md) | [Exact](../../experiments/R195/check.py) | [Log](../../experiments/R195/verification.txt) |
| F06 | [27](../../atlas/sto.html#R196-F01) | [R196](../../experiments/R196/RUN-001.md) | [Sources](../../experiments/R196/sources.md) | [Review](../../experiments/R196/review.md) | [Exact](../../experiments/R196/check.py) | [Log](../../experiments/R196/verification.txt) |
| F07 | [28](../../atlas/sto.html#R197-F01) | [R197](../../experiments/R197/RUN-001.md) | [Sources](../../experiments/R197/sources.md) | [Review](../../experiments/R197/review.md) | [Exact](../../experiments/R197/check.py) | [Log](../../experiments/R197/verification.txt) |
| F08 | [29](../../atlas/sto.html#R198-F01) | [R198](../../experiments/R198/RUN-001.md) | [Sources](../../experiments/R198/sources.md) | [Review](../../experiments/R198/review.md) | [Exact](../../experiments/R198/check.py) | [Log](../../experiments/R198/verification.txt) |

## Reproduction

From the repository root, with the project environment and a populated Tectonic cache, run

~~~sh
.venv/bin/python tools/check.py --analytical --pins
cd papers/P100
tectonic --only-cached paper.tex
pdftocairo -f 10 -l 10 -singlefile -png -r 180 paper.pdf final-equations
pdftocairo -f 10 -l 10 -svg paper.pdf final-equations.svg
~~~

Controls cover selected identities and witnesses. Review the proofs for scope, especially strict endpoints, averaging measure, positive calibration and common observation windows.

[Registry regeneration](registry-replay.txt) · [Pinned replay](verification.txt) · [Render log](render.txt). The render log records the parent commit while the paper was still in the working tree. The published sources and renders first appear together in 1faf717.
