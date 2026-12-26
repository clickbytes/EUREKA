# P188 · What a fifth clock exposure can reveal about a quadratic field

Revision 1 · 26 December 2026 · Working paper · [E-536](../../experiments/R579/NOTES.md)

[Paper](paper.pdf) · [Decision sheet PNG](final-equations.png) · [SVG](final-equations.svg) · [TeX](paper.tex) · [Sheet source](final-equations.tex) · [Registry](registry.json) · [Dependency graph](../../atlas/README.md#p188--revision-1) · [Verification](../../experiments/R579/RUN-001.md)

Page 2 constructs a one-mode fit for any four levels of a weak mixture on a short late window. Page 3 gives an equal-cap exception. Page 4 computes five alternating margins directly from levels with closed uncertainty budgets. Page 5 constructs a pair and an exposure-induced false positive. Page 6 summarizes the decisions. The common response and matter history are conditional. The paper uses the frozen STO source 27f8d868ed16cc121bd908dd641cb5859611d6a4. The design has no observed detection.

~~~sh
sh tools/render.sh P188
.venv/bin/python -B experiments/R579/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
