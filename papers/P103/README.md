# P103 · Which fraction of a signal was counted twice?

[Paper](paper.pdf) · [Final equations](final-equations.png) · [SVG](final-equations.svg) · [Registry](registry.json) · [Graph](../../atlas/README.md#p103--revision-1) · [Run](../../experiments/R212/RUN-001.md) · [Checks](../../experiments/R212/verification.txt)

For the P102 clocks, two overlapping records and their union bound the fraction of total first-channel action supplied by the common part. Measuring that part can further restrict the admissible fraction. Free gains do not identify elapsed proper time. See [F05](../../experiments/R212/share-review.md).

## Reproduction

From the repository root run `.venv/bin/python experiments/R212/check.py` and `.venv/bin/python tools/check.py --analytical --pins`. With cached TeX resources, from this folder run `tectonic --only-cached paper.tex`, `pdftocairo -f 7 -l 7 -singlefile -png -r 180 paper.pdf final-equations`, and `pdftocairo -f 7 -l 7 -svg paper.pdf final-equations.svg`. [Build record](render.txt).
