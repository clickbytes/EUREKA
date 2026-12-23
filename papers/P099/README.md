# P099 · Can three clocks detect a temperature excursion?

[Working paper](paper.pdf) · [Equation sheet](final-equations.png) · [Vector sheet](final-equations.svg) · [Registry](registry.json) · [Combined graph](../../atlas/README.md#p099--revision-1)

[Atlas 21](../../atlas/sto.html#R190-F01) presents the derivations offline. The paper uses the same formula numbers as [R190](../../experiments/R190/RUN-001.md). Each conclusion is conditional on the specified response and ideal observation model.

## Source and dependency record

The [source audit](../../experiments/R190/sources.md) gives exact lines and commits. The upstream STO pin is 27f8d868ed16cc121bd908dd641cb5859611d6a4. Its species-specific rate assumption and point-source duration supply context. We introduce the thermal couplings explicitly. No upstream law supplies the unknown temperature profile.

~~~mermaid
flowchart TD
 S["STO S2 · species rate"] -. comparison .-> A["F01 · endpoint laws"]
 U["R189/F02 · balanced equilibria"] --> A
 R["R170/C · independent gaps"] --> A
 P["STO E3 and R178/F02 · phase units"] --> B["F02 · normalized counts"]
 A -->|independent gaps| B
 A -->|independent gaps| C["F03 · dwell exchange"]
 B --> D["F04 · bounds and attainability"]
 C --> D
 D --> E["F05 · two-ratio test"]
 B --> E
~~~

[Pre-execution plan](../../experiments/R190/PLAN.md) · [Exact controls](../../experiments/R190/check.py) · [Independent review](../../experiments/R190/review.md) · [Replay record](../../experiments/R190/verification.txt)

## Reproduction

Run from the repository root in the configured environment. Only this paper needs rendering.

~~~sh
.venv/bin/python experiments/R190/check.py
.venv/bin/python tools/check.py --analytical --pins
cd papers/P099
tectonic paper.tex
N=$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')
pdftocairo -f "$N" -l "$N" -singlefile -png -r 180 paper.pdf final-equations
pdftocairo -f "$N" -l "$N" -svg paper.pdf final-equations.svg
pdftoppm -scale-to 900 -png paper.pdf /tmp/pages099
~~~
