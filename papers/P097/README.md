# P097 · Verification and source record

Working paper, rev 1. Read [PDF](paper.pdf), [comparison](final-equations.png), [registry](registry.json), [graph](../../integrations/feedback/session-15.seed-g.json) and [atlas](../../atlas/README.md#p097--revision-1). The six equations follow the exact sign and domain conventions of the source notes. Protocols, corrections, reviews and run records are in [R160](../../experiments/R160/RUN-001.md), [R161](../../experiments/R161/RUN-001.md) and [R162](../../experiments/R162/RUN-001.md). Run at repository root.

~~~sh
for i in 160 161 162; do .venv/bin/python experiments/R$i/check.py; done
.venv/bin/python experiments/R162/graph.py
.venv/bin/python tools/check.py --analytical --pins
cd papers/P097
tectonic paper.tex
N=$(pdfinfo paper.pdf | awk '/Pages:/ {print $2}')
pdftocairo -f "$N" -l "$N" -singlefile -png -r 180 paper.pdf final-equations
pdftocairo -f "$N" -l "$N" -svg paper.pdf final-equations.svg
pdftoppm -png -scale-to 580 paper.pdf /tmp/pages097
~~~

## Sources read on 2026-12-22 UTC

- Query “Giulini Laue theorem stationary open system conserved quantity boosts stress energy hypersurface arxiv pdf”. [Giulini v1](https://arxiv.org/pdf/1808.09320), theorem 1, p. 11, author preprint extract. Compares boost covariance and vanishing stress integrals for a time-independent tensor under the stated boundary hypotheses. Our dynamic selection changes that hypothesis.
- Query “dominant energy condition inequalities type I null flux Hawking Ellis Maeda Martinez arxiv”. [Maeda and Martínez v5](https://arxiv.org/pdf/1810.02487), pp. 7–8, DEC2–DEC4, author preprint extracts. Used for the causal-current criterion. The projection for two parts is derived here.
- Local comparison. [SEED](https://github.com/clickbytes/SEED/blob/04680c8c23ed664c83dd51f4ec4219f6e90e0322/docs/dispersion-control.md) gives g=r conditional on the norm. [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/moving-calorimeter.md) gives ΔE=γQ and cΔp=γβQ at fixed velocity. Thus ΔE−vΔp=rQ=gQ after channel alignment. This does not equate holding momentum fixed with holding velocity fixed. Neither input gives the dynamic bound. SEED-G supplies the graph schema only.
- R159 is a conditional model. R160–162 explicitly permit opposite local source terms. No experimental search or measurement comparison was performed for the common-history channels. The literature check is selective. Priority, constitutive realization and independent empirical support are unresolved.

The comparison page, all five rendered pages and the hand-entered equations were reviewed visually or by direct comparison. The script checks selected algebraic controls. Smoothness, limits and physical compatibility require the separate arguments.
