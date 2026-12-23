# P101 · Can one calibration explain every window?

[Working paper](paper.pdf) · [LaTeX source](paper.tex) · [Final equations](final-equations.tex) · [PNG](final-equations.png) · [SVG](final-equations.svg) · [Registry](registry.json) · [Combined graph](../../atlas/README.md#p101--revision-2)

[Chapter 30](../../atlas/sto.html#R199-F01) · [R199 run](../../experiments/R199/RUN-001.md) · [E-156](../../FINDINGS/EVIDENCE.md) · [Reader summary](../../FINDINGS/session-19.md)

The question is whether one calibration can fit three observed count rows across a finite set of independently realizable windows. An independently varying mixed-channel gain is a separate comparison. The presupposed clock laws do not follow from a mass formula alone.

## Reading guide

| ID | Pages | Question |
|---|---|---|
| F01 | 1 | Which scales cancel and which two positive weights must remain? |
| F02 | 2 | How can we produce true counts inside the stated bounds? |
| F03 | 3–6 | Can a finite interval test decide all windows? How many windows can prove failure? |
| F04 | 4–6 | Which common log-error thresholds are attained? |
| F05 | 7 | Which conclusions depend on calibration and independent exposures? |
| All | 8 | Equations, conditions and comparison table |

Revision 2 adds a direct expression on page 6 under [supplement cf8393f](../../experiments/R199/PLAN-F03.md). The [independent derivation](../../experiments/R199/direct-review.md) checks both directions of the chord comparison and tied bounds. Revision 1 is preserved at 7c7951b.

The five IDs correspond to the [frozen protocol](../../experiments/R199/PLAN.md) ac57612dca9c144007e4d5378950c43b8f7a6c5b. The EUREKA baseline was 64332c6897b6a259f5c44f9e35a42936bd876edd. The [source audit](../../experiments/R199/sources.md) records the STO comparison at 27f8d868ed16cc121bd908dd641cb5859611d6a4. The three-window control and the narrower count interval were introduced during review.

~~~mermaid
flowchart TD
 P["P100/F07 · two scales"] --> A["F01 · eliminate actions"]
 W["P100/F08 · fixed relative rates"] -. compare .-> B["F02 · reconstruct counts"]
 A --> B
 B --> C["F03 · finite intersection"]
 C --> D["F04 · error threshold"]
 B --> E["F05 · alternative calibrations"]
 D -. compare .-> E
 C --> T["Three-window witness"]
~~~

## Reproduction

Run from the root with the [analytical environment](../../docs/ANALYTICAL.md#first-run). The typeset sources require the shared style file, Tectonic and Poppler. For a first build without cached TeX resources, omit the cache flag.

~~~sh
.venv/bin/python experiments/R199/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
cd papers/P101
tectonic --only-cached paper.tex
pdftocairo -f 8 -l 8 -singlefile -png -r 180 paper.pdf final-equations
pdftocairo -f 8 -l 8 -svg paper.pdf final-equations.svg
~~~

[Exact controls](../../experiments/R199/check.py) · [Independent construction](../../experiments/R199/construction.md) · [Review](../../experiments/R199/review.md) · [Render log](render.txt) · [Registry regeneration](registry-replay.txt) · [Pinned replay](../../experiments/R199/verification.txt)

The exact controls test selected identities, contacts and counterexamples. The general result relies on the derivation. No data fit, population model, experimental validation or novelty claim.
