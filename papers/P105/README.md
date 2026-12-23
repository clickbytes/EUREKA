# P105 · Which observations shared the same events?

[Paper](paper.pdf) · [Final equations](final-equations.png) · [SVG](final-equations.svg) · [Registry](registry.json) · [Graph](../../atlas/README.md#p105--revision-1) · [Run](../../experiments/R214/RUN-001.md) · [Checks](../../experiments/R214/verification.txt)

Two incidence patterns have nested ratio ranges when column gains are free. See the [constructive solver](../../experiments/R214/masks.py) and the [independent box audit](../../experiments/R214/box-audit.txt).

## Reproduction

From the repository root run `.venv/bin/python experiments/R214/check.py` and `.venv/bin/python tools/check.py --analytical --pins`. With cached TeX resources, from this folder run `tectonic --only-cached paper.tex`, `pdftocairo -f 7 -l 7 -singlefile -png -r 180 paper.pdf final-equations`, and `pdftocairo -f 7 -l 7 -svg paper.pdf final-equations.svg`. [Build record](render.txt).
