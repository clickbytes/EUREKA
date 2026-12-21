# E-024 · Equal energy and momentum, unequal trace

Consider a classical conformally improved scalar in a periodic cell, with $c=\hbar=1$, signature $(-,+,+,+)$ and mass $m=3$. For orthogonal modes of energy $E_j$ and frequency $\omega_j$, the time-averaged integrated trace is

$$
\mathcal T=\int \langle T^\mu{}_{\mu}\rangle\,dV
=-\sum_j E_j\frac{m^2}{\omega_j^2},\qquad
\omega_j^2=m^2+k_j^2.
$$

| Record | Total energy | Net momentum | Integrated trace |
|---|---:|---:|---:|
| Homogeneous rest mode | 100 | 0 | −100 |
| Opposite modes with wave numbers ±4 and energy 50 each | 100 | 0 | −36 |

The second configuration has 64% less trace magnitude relative to the first. Its two momenta cancel, while both trace contributions have the same sign. The total four-momentum therefore fails to identify the trace in this model.

STO E6 assumes a stationary isolated system. A physical cavity would require the supporting stresses in the record. Any clock-rate prediction also requires a transition coupling.

[Mode proof](../experiments/R84/modes.md) · [Working paper](../papers/P037/paper.pdf) · [Checks](../experiments/R84/results.txt) · [Source pins](../experiments/R84/PLAN.md)

Reproduce with `.venv/bin/python experiments/R84/check.py`.
