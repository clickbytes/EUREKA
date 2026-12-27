# P190 · How much of the Hubble tension can a frozen shift of the Higgs value carry?

Revision 0 · 27 December 2026 · Working paper · Conditional · [E-567](../../experiments/R611/NOTES.md), [E-565](../../experiments/R609/NOTES.md), [E-566](../../experiments/R610/NOTES.md)

[Paper](paper.pdf) · [Decision sheet PNG](final-equations.png) · [SVG](final-equations.svg) · [TeX](paper.tex) · [Sheet source](final-equations.tex) · [Registry](registry.json) · [Dependency graph](../../atlas/README.md#p190--revision-0) · [Verification](../../experiments/R611/RUN-001.md) · [Referee report](../../experiments/R611/review-paper.md)

A larger Higgs value makes the electron heavier, and a heavier electron at recombination raises the Hubble constant inferred from the microwave background. If the shift was already there in the first minutes, helium and deuterium limit it. Page 2 derives the slope of the Hubble constant against the electron mass: 3.18 for the microwave background alone, 1.50 with the galaxy distance scale fixed, 1.5 to 2.5 in published fits. Pages 2 and 3 give the lattice response of the deuteron, derived a second time without the first answer, a helium estimate made without a reaction network, and the table of allowed shifts. Page 4 gives the result. With the 2026 helium value, the central lattice response and a neutron-proton input not below 1.71 MeV the shift is at most 1.00 %, and at the largest slope published with DESI data the Hubble constant rises by at most 1.70 km/s/Mpc. Pages 3 and 4 say where no ceiling exists: for one of the two lattice countings within one error of the response, for three of four cases with the older helium average, and for the whole gap, which needs 2.9 to 4.8 % and was never scanned. A referee's six required changes were made before this revision was committed. Page 6 is the decision sheet.

No fit and no new network run was made. The paper uses STO at 7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b. Every review is by AI workers. No physicist has read it. It claims no novelty.

~~~sh
sh tools/render.sh P190
.venv/bin/python -B experiments/R609/check.py
.venv/bin/python -B experiments/R610/check.py
.venv/bin/python -B experiments/R611/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
