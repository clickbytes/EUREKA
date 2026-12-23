# P104 · Many windows with one common part

[Paper](paper.pdf) · [Final equations](final-equations.png) · [SVG](final-equations.svg) · [Registry](registry.json) · [Graph](../../atlas/README.md#p104--revision-1) · [Run](../../experiments/R213/RUN-001.md) · [Checks](../../experiments/R213/verification.txt)

A positive common part changes the sharp ratio bounds for any number of otherwise disjoint windows. On a nominal calibration line the log tolerance reduces to linear and quadratic contacts. An [exact solver](../../experiments/R213/share.py) recovers the admissible first-channel share, including open, closed and singleton cases.

## Reproduction

From the repository root run `.venv/bin/python experiments/R213/check.py` and `.venv/bin/python tools/check.py --analytical --pins`. With cached TeX resources, from this folder run `tectonic --only-cached paper.tex`, `pdftocairo -f 8 -l 8 -singlefile -png -r 180 paper.pdf final-equations`, and `pdftocairo -f 8 -l 8 -svg paper.pdf final-equations.svg`. [Build record](render.txt).
