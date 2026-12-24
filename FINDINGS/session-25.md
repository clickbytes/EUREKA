# Session 25 · Five laws taken apart

2026-12-24 · [Results and premise matrix](../reconstruction/README.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md)

Each case asks which premises force a known law, and what else is possible when one is removed. The laws are known physics and nothing here is claimed as new. A separate worker derived every case from the frozen plan before reading the author's notes. These were internal reviews.

| Case | Short answer | Evidence |
|---|---|---|
| [FR01 · Mass and energy](../reconstruction/FR01.md) | Released energy is −Δ(Σm)/K. The absolute value E₀=m/K needs one more premise, because a conserved offset B is invisible. | E-175 · [P109](../papers/P109/paper.pdf) |
| [FR02 · Lorentz transformations](../reconstruction/FR02.md) | Symmetry gives one constant K≥0. It cannot tell Lorentz from Galilei. | E-176 · [P110](../papers/P110/paper.pdf) |
| [FR03 · Moving clocks](../reconstruction/FR03.md) | The slowing factor follows from boosts shared by all parts of the clock. Accelerated clocks need a condition on the force. | E-177 · [P111](../papers/P111/paper.pdf) |
| [FR04 · Energy, momentum and phase](../reconstruction/FR04.md) | E=Jω and P=Jk are already classical. The quantum input is a fixed step of J. | E-178 · [P112](../papers/P112/paper.pdf) |
| [FR07 · Inertial and gravitational mass](../reconstruction/FR07.md) | One metric and constant rest-energy ratios are needed. A common origin of mass does not replace them. | E-179 · [P113](../papers/P113/paper.pdf) |

## What the cases share

- FR02 supplies the boosts used by FR01, FR03 and FR07. Its inputs are counted once.
- FR01 makes the premise "velocity enters only through dτ" unnecessary in FR07.
- Equal fall and momentum conservation make a separate premise about active mass unnecessary.

## What STO supplies

STO contributes the identity that a universal change of mass is a change of metric, the two-origin mass law and its free-fall prediction. It does not supply the finite speed, the fixed step of action or constant mass ratios. Its rule that scale ratios vary points the other way and predicts unequal fall.

## Corrected on review

The reviews found errors in all five runs. Most were removal tests that broke a second premise at the same time. Examples: a radiation gas used as a body without a free action, de Sitter space offered as a test of homogeneity, and a one-way clock test that depended on synchronization. Each run lists the old and new claim under "Corrections after review".

~~~sh
for n in 220 221 222 223 224; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/premises.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR05, FR06, FR08, FR09, FR10 and FR11, then the joint question of how many premises remain. Later candidates are in [CANDIDATES.md](../reconstruction/CANDIDATES.md).
