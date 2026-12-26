# P187 · When do clocks and free fall force a quadratic coupling?

Revision 1 · 26 December 2026 · Working paper · [E-491](../../experiments/R534/NOTES.md)

[Read the paper](paper.pdf) · [Final sheet PNG](final-equations.png) · [SVG](final-equations.svg) · [TeX](paper.tex) · [Sheet source](final-equations.tex) · [Registry](registry.json) · [Dependency graph](../../atlas/README.md) · [Verification](../../experiments/R534/RUN-001.md)

An exact affine relation between a calibrated clock and the squared gradient inferred from two signed forces determines a nonconstant one-field coupling with continuous second derivative. Page 4 explains why an approximate line can fail to constrain the profile near zero. Page 5 separates coupling information from additional dynamics needed for a potential derivative.

The model is an extension considered in EUREKA. The STO source is read-only at 27f8d868ed16cc121bd908dd641cb5859611d6a4. No experimental validation, claim of precedence or human review.

From the repository root with Tectonic and Poppler on PATH, run the following.

~~~sh
sh tools/render.sh P187
python -B experiments/R534/check.py
python tools/check.py --analytical --pins
~~~
