# Session 26 · Six more laws taken apart

2026-12-24 · [Results and premise matrix](../reconstruction/README.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 25](session-25.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR05 · Uncertainty](../reconstruction/FR05.md) | The inequality belongs to all waves. The physics is in p=λk and in the rule for outcomes. A classical model with restricted knowledge obeys it too. | E-180 · [P114](../papers/P114/paper.pdf) |
| [FR06 · Light and Maxwell](../reconstruction/FR06.md) | A theory of light with no fixed scale, a smooth weak-field limit and bounded energy is Maxwell's. Gauge symmetry and linearity are then results. | E-181 · [P115](../papers/P115/paper.pdf) |
| [FR08 · Inverse-square law](../reconstruction/FR08.md) | The exponent is the dimension minus one only if the conserved flux is the force itself. | E-182 · [P116](../papers/P116/paper.pdf) |
| [FR09 · Einstein's equations](../reconstruction/FR09.md) | Objectivity, locality and conservation are not enough. The costly premise is that the metric is the only gravitational field. | E-183 · [P117](../papers/P117/paper.pdf) |
| [FR10 · Redshift](../reconstruction/FR10.md) | Expanding space and growing masses are the same theory if every scale takes part. Tired light is a different theory. | E-184 · [P118](../papers/P118/paper.pdf) |
| [FR11 · Entropy and the arrow of time](../reconstruction/FR11.md) | Reversible laws give no arrow. It comes from a special state at one end, which stays unexplained. | E-185 · [P119](../papers/P119/paper.pdf) |

## STO

- FR09 is the sharpest conflict. STO's selection rule makes scale ratios fields, and the uniqueness theorem allows only the metric. Einstein's equations hold in STO where all ratios are frozen at a stationary point.
- The sequestered form C1 assumes Einstein gravity. It is not a derivation of it. The program page has been corrected.
- FR10 supports STO's change of units, and lists the Planck mass, Λ and regulator conditions that it needs.
- STO's duration has no direction, as its own text says.

## Withdrawn on review

- FR08 first claimed that the premise "the conserved flux is the force" is redundant. The flux J=g−ℓ²∇(∇·g) refutes that. Only linearity of an algebraic flux can be removed.
- FR11 first said that leaving the starting cells makes entropy rise. A swap of equal cells refutes it.
- FR09 first counted "no fixed background" as needed. Its linear countermodel does not extend to second order.
- FR05 first presented a restricted classical model as a separate route. It satisfies the same premises.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 225 226 227 228 229 230; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** [R231](../experiments/R231/PLAN.md) asks how many premises the eleven cases need together. FR12 to FR15 test the premises that most cases share.
