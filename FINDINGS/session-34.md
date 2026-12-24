# Session 34 · Second synthesis, turbulence, mass action and uncertainty

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Second synthesis](../reconstruction/SYNTHESIS-2.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 33](session-33.md)

## How many premises do 36 laws need together?

The 36 cases use 219 premises. When one case derives what another assumes, 182 remain, and 81 of them are laws or symmetries. The alternatives we examined give 70 to 106. This is a property of our list, not the number of laws of nature: it depends on the wording and on the chosen laws, the entries are not shown to be independent, and they have no single model in common. E-212 · [P146](../papers/P146/paper.pdf)

## Three more laws

| Case | Short answer | Evidence |
|---|---|---|
| [FR41 · Turbulence](../reconstruction/FR41.md) | The energy loss fixes the third moment of velocity differences for steady incompressible flow in three dimensions. The 5/3 spectrum does not follow. | E-217 · [P151](../papers/P151/paper.pdf) |
| [FR42 · Mass action](../reconstruction/FR42.md) | Thermal weights of dilute molecules fix the equilibrium ratio. They do not fix the rates. | E-218 · [P152](../papers/P152/paper.pdf) |
| [FR43 · Uncertainty](../reconstruction/FR43.md) | One wave with squared outcome rules limits the product of spreads. A simple rule for disturbance does not hold for every definition of error. | E-219 · [P153](../papers/P153/paper.pdf) |

## Withdrawn on review

- The synthesis first gave 172 premises and 75 laws and symmetries. Eight derivations used premises outside the list, stronger ones, or a loop. A second round removed two more, and the numbers 180 and 80 with them.
- FR41 first required isotropy for the direction average and wrote the law with the energy input.
- FR42 first had the closure premise the wrong way round and used a value from small vessels as a bulk value.
- FR43 first left out that outputs take values ±1 in the worst-case bound, and listed a positive inner product as an independent premise.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 257 262 263 264; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** R265–R267: gravitational radiation, closed orbits and superfluid flow.
