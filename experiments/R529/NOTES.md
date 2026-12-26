# R529 · A three-ratio test without a fitted scalar amplitude

E-486 · 2026-12-26 · [plan](PLAN.md) · [check](check.py) · [output](results.txt) · [review](review.md)

**One linear combination of three clock drifts must vanish under the stated two-driver response law.** Using the published central values and a common constant-rate assumption, the residual magnitude is about 1.47–1.51 standard errors across the tested cases, even allowing every correlation compatible with the marginal standard errors. The Rb/Cs uncertainty dominates. These data do not establish that the combination vanishes. The rule tests the adopted clock responses and driver count, not the quadratic dynamics or STO uniquely.

## AA1 · Three signed readings

Use log drifts in units of $10^{-18}$ per year. The source versions and PDF hashes are in [R518](../R518/RUN-001.md) and [R519](../R519/RUN-001.md) at EUREKA 0489dc0. Let $a=d\ln\alpha/dt$ and $r=d\ln(v/\Lambda)/dt$, with fixed Yukawas and no extra alpha-induced mass term. Each driver must be constant across all windows, or the same linear functional must be applied to all records.

| Ratio | Linear response | Measured slope |
|---|---|---:|
| L, Yb⁺ E3/Cs | $A a-Kr$, A = −8.78 | −31 ± 34 |
| O, Yb⁺ E3/E2 | $D a$, D = −6.95 | −6.8 ± 7.5 or −1.2 ± 1.8 |
| R, Rb/Cs | $B a-kr$, B = −0.49, k = 0.021 | −136 ± 91 |

The first two use [Lange, Table II](https://arxiv.org/pdf/2010.06620v2#page=4), [Filzinger, p. 2](https://arxiv.org/pdf/2301.03433v1#page=2) and the [R519](../R519/NOTES.md) signed partial response. Use the measured optical ratios directly, without rounding through a derived alpha estimate. The two optical versions overlap. The third is [Guéna, Tables I–II](https://arxiv.org/pdf/1205.4235v2#page=4). The Rb and Cs electron-to-proton terms cancel. The quark coefficient is −0.019 − 0.002 = −0.021 and the direct alpha term is 2.34 − 2.83 = −0.49. K = 0.954 or the two R519 alternatives. The nuclear sensitivities are fixed inputs in this exercise.

## AA2 · Eliminate both rates

For nonzero K and D set

$$p=k/K,\qquad q=(B-pA)/D,\qquad J=R-pL-qO.$$

Each driver coefficient in J is exactly zero. With K = 0.954 the combination is approximately $R-0.022013 L-0.042695 O$. No value of r, phase, amplitude or size of the alpha drift is inserted. With zero K or D this particular elimination fails and the rank of the original response matrix must be checked. If k = 0 the L term disappears. With a time-dependent signal and genuinely matched kernels the same cancellation holds at the level of the three reported linear functionals.

## AA3–AA4 · Unknown covariance

Let the three standard-error lengths be $s=(91,34|p|,\sigma_O|q|)$. Every positive semidefinite correlation matrix is a Gram matrix of unit vectors. The standard error of J is the norm of the sum of those vectors with these magnitudes and signs. The triangle and reverse triangle inequalities therefore give

$$\max(0,2\max s_i-\sum s_i)\le\sigma_J\le\sum s_i.$$

Here the first length exceeds the sum of the others. Collinear vectors with the two smaller contributions opposed to or aligned with the largest attain both extrema. This includes singular matrices. No correlation is inferred.

| K | O series | Implied R | J | Standard error range |
|---|---|---:|---:|---:|
| .954 | 2021 | −0.973 | −135.027 | 89.931–92.069 |
| .954 | 2023 | −0.734 | −135.266 | 90.175–91.825 |
| .909 | 2023 | −0.766 | −135.234 | 90.140–91.860 |
| .893 | 2023 | −0.778 | −135.222 | 90.127–91.873 |

[All six combinations](results.txt) stay below twice even the smallest possible standard error. These numbers include neither a coefficient uncertainty model nor a fitted time history. The data were known in advance. No probability of the theory or discovery significance is assigned.

## AA5 · What a real comparison needs

Guéna's record covers about fourteen years beginning in 1998. Lange's E3/Cs series spans 2010–2019 and the optical data extend from 2016 to 2020 or 2022. Their sensitivities to a changing rate need not agree. Synchronization would require common normalized weights on the rate, a common local time standard, validated responses and calibrated drift. A shared unknown Cs error slope d enters both R and L as −d. It changes J by $(p-1)d$, so this combination is **not** immune to that nuisance. Different Cs instruments can also contribute independent errors. The [R516 reference test](../R516/NOTES.md) explains the missing information.

Reproduce with `python -B experiments/R529/check.py`.
