# E-018 · Clock ratios and free fall

For two bodies instantaneously at rest at the same event, take Objectivity’s static scalar mass model with a common metric acceleration and no other forces. Let $s_i$ be the logarithmic response of body mass to the scale ratio and $\kappa_i$ that of the measured transition. Write $\delta=\ln(H/\Lambda)$.

$$
\mathbf a_A-\mathbf a_B=-c^2(s_A-s_B)\nabla\delta,
\qquad
\nabla\ln(\nu_A/\nu_B)=(\kappa_A-\kappa_B)\nabla\delta.
$$

For equal sensitivity differences, including the mass-proportional frequency model, these imply

$$
\mathbf a_A-\mathbf a_B=-c^2\nabla\ln(\nu_A/\nu_B).
$$

The right side has units of acceleration. A spatially varying field with unequal sensitivity differences produces a residual even within the assumed model. Comparing real clocks requires calibration of transition response, environmental shifts and differential gain. The identity is a conditional consistency check. It gives no measured acceleration or clock anomaly.

[Proof and counter-control](../experiments/R78/consistency.md) · [Working paper](../papers/P031/paper.pdf) · [Checks](../experiments/R78/results.txt) · [Source pins](../experiments/R78/PLAN.md)

Reproduce with `.venv/bin/python experiments/R78/check.py`.
