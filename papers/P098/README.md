# P098 · Verification and source record

[Working paper](paper.pdf) · [equation sheet](final-equations.png) · [registry](registry.json) · [dependency graph](../../atlas/README.md). See P097 for the signs and duration-averaged support function. The following internal records give the assumptions, adversarial reviews, corrections and source links.

| Route | What to check |
|---|---|
| [R163](../../experiments/R163/RUN-001.md) | Source versus local field, moving the center time |
| [R164](../../experiments/R164/RUN-001.md) | Rest derivatives, persistence and short translated profiles |
| [R165](../../experiments/R165/RUN-001.md) | Endpoint shift, equality case and two-speed contrast |
| [R166](../../experiments/R166/RUN-001.md) | Time integration, finite tilt replacement and instantaneous counterexample |
| [R167](../../experiments/R167/RUN-001.md) | Critical joint norm and exceptional closure |

~~~mermaid
flowchart TD
    A[P097/F01 tilted energy] --> B[F01 source moments]
    B --> C[F02 shifted Chebyshev bound]
    C --> D[F03 duration threshold]
    E[P097/F03 cap targets] --> F[F04 short-window realization]
    D --> G[F07 exceptional closure]
    C --> H[F05 strict finite test]
    C --> I[F06 critical finite test]
    J[P097/F05 shared window] --> K[F08 two-speed example]
~~~

From the repository root with assertions enabled and the configured environment use

~~~sh
for i in 163 164 165 166 167; do .venv/bin/python experiments/R$i/check.py; done
.venv/bin/python tools/check.py --analytical --pins
cd papers/P098
tectonic paper.tex
N=$(pdfinfo paper.pdf | awk '/Pages:/ {print $2}')
pdftocairo -f "$N" -l "$N" -singlefile -png -r 180 paper.pdf final-equations
pdftocairo -f "$N" -l "$N" -svg paper.pdf final-equations.svg
pdftoppm -png -scale-to 580 paper.pdf /tmp/pages098
~~~

## Reading record · 2026-12-22 UTC

- Inherit [P097's source extracts](../P097/README.md) for the stationary comparison, dominance and input laboratory pins. The model here allows nonzero divergence in each individual share.
- Queries included “local Radon transform range theorem strip angle moments polynomial projections singularities support Helgason Ludwig 1966 DOI” and “local Radon transforms support theorem hyperplanes analytic moments compact support Jan Boman distributions algebraic hypersurfaces polynomial moments”. [J. Boman v1](https://arxiv.org/pdf/1910.01725), pp. 6–7, extract on polynomial moments. Its geometric hypothesis is different. [Finch](https://library2.msri.org/books/Book47/files/finch.pdf), PDF pp. 15–16, secondary discussion of moment conditions. [Ludwig](https://doi.org/10.1002/cpa.3160190105), publisher metadata only. None of these is used to assert the threshold or its priority.
- The eight-page PDF was rendered and visually inspected. A long line on page 3 was corrected before the final render. Algebraic controls do not certify every proof step or detect all transcription errors. No real apparatus, calibration sample or experimental support was assumed. The title refers to a conditional comparison, with no claim of novelty.
