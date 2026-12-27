# P189 · Can four atomic levels share two fixed mass coefficients?

Revision 1 · 26 December 2026 · Working paper · Conditional · [E-563](../../experiments/R607/NOTES.md)

[Paper](paper.pdf) · [Decision sheet PNG](final-equations.png) · [SVG](final-equations.svg) · [TeX](paper.tex) · [Sheet source](final-equations.tex) · [Registry](registry.json) · [Dependency graph](../../atlas/README.md#p189--revision-1) · [Verification](../../experiments/R607/RUN-001.md)

Page 2 states the two-scale hypothesis as a rank-two test on measured hydrogen and deuterium levels. Page 3 shows that at fixed alpha four labels 0<z<1/2 of the point Coulomb spectrum with summed z at most one force rank three, with a free nuclear ratio at every label. Page 4 prices the first common line for three labels with a held threshold aperture. Page 5 records escapes through an unbounded nuclear derivative, electromagnetic drift, one scalar reader and an unregistered kick. Page 6 lists what an acquisition would have to release. The material assignment, occupation scope and correction supports are conditional. The paper uses the frozen STO source 27f8d868ed16cc121bd908dd641cb5859611d6a4. The examples are retrospective, the design has no observed detection and external scientific review is pending.

~~~sh
sh tools/render.sh P189
.venv/bin/python -B experiments/R607/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
