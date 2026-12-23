# E-012 and E-014 · When a pressure correction fails

SIRA uses an empirical factor $1+2.6w$ to widen a Newtonian pressure estimate. For a singular, static, spherical Tolman–Oppenheimer–Volkoff solution with $P=w\epsilon$, the inferred Newtonian mass $m_N$ and true enclosed mass $m$ satisfy

$$
\frac{m_N}{m}=\sqrt{1+6w+w^2}.
$$

Squaring both positive factors gives a difference of $0.8w-5.76w^2$. Thus the corrected lower estimate exceeds the true mass for $0<w<5/36$.

## Independent numerical control

A regular-center integration with $w=0.05$ and 2,048 exact sensor intervals gave the following values in the simulation's mass units.

| Quantity | Value |
|---|---:|
| Reference mass | 4.26584140 |
| Empirically widened pressure interval | [4.28719804, 4.90743665] |
| Density interval | [4.23825979, 4.29372134] |

The two intervals overlap even though the pressure interval excludes the reference mass. The regular example ends at positive pressure. It tests a finite interior region. The singular solution provides the analytic counterexample, and the regular calculation provides numerical evidence with refinement checks. Neither evaluates the original polytrope corpus.

[Analytic derivation](../papers/P025/paper.pdf) · [Finite-sensor study](../papers/P027/paper.pdf) · [Numerical output](../experiments/R74/results.txt) · [Protocol and source pins](../experiments/R74/PLAN.md)

Reproduce from the repository root with `.venv/bin/python experiments/R72/check.py` and `.venv/bin/python experiments/R74/check.py`.
