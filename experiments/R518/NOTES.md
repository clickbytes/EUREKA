# R518 · Two clock drifts do not necessarily share a time window

E-475 · [plan](PLAN.md) · [source record](RUN-001.md) · [check](check.py) · [output](results.txt) · [review](review.md)

**A constant alpha rate can be removed with an optical comparison. A second published slope from a different interval does not in general remove a time-dependent alpha drift.** The two sources in the plan do not give a direct numerical E3/Cs alpha coefficient in the passages used below. We keep it symbolic. The benchmark with alpha fixed is reproducible.

## P1 · Input conventions

Use changes of log frequency ratios. Quote all rates in units of $10^{-18}$ per year. [Lange et al., Table II and Figs. 2–3](https://arxiv.org/pdf/2010.06620v2#page=4) report E3/Cs $L=-31\pm34$ and E3/E2 $O=-6.8\pm7.5$. Their Eq. 2 and accompanying text specify $O=-6.95a$ with $a=d\ln\alpha/dt$. The reported estimate is $a=1.0\pm1.1$. The later [Filzinger et al., p. 2 and supplemental Eq. 9](https://arxiv.org/pdf/2301.03433v1#page=2) give $O=-1.2\pm1.8$ and $a=0.18\pm0.25$. We use the reported alpha estimates directly because dividing rounded values need not reproduce their final digits. The second estimate includes the earlier record, so it is an alternative, not a second independent constraint.

## P2–P3 · The constant-rate comparison

For $r=d\ln(v/\Lambda_{QCD})/dt$ and fixed Yukawas take the [R440 corrected](../R440/NOTES.md) scale coefficient $K=1-f_p+0.002$, with $f_p=0.048$ in the light-quark example. This sign follows from the optical numerator and hyperfine denominator. Use an effective differential alpha response A at fixed r, including any alpha response of the mass and nuclear terms under the selected convention. The reference clock and sensitivity must be fixed separately. For common constant rates,

$$L=Aa-Kr,\qquad r=\frac{Aa-L}{K}=\frac{A O/(-6.95)-L}{K}.$$

A zero K loses the scale rate. If the optical differential coefficient vanished, the second comparison would not measure a. The published proton-to-electron drift uses additional input and overlapping data. It cannot be reused as an independent measurement here.

With fixed sensitivities, $K^2\sigma_r^2=\sigma_L^2+A^2\sigma_a^2-2A\operatorname{cov}(L,a)$. Unknown covariance puts $|K|\sigma_r$ between $|\sigma_L-|A|\sigma_a|$ and $\sigma_L+|A|\sigma_a$. Thus the central magnitude plus twice its standard error is bounded above by

$$\frac{|31+A\hat a|+2(34+|A|\sigma_a)}{|K|}\le\frac{99+|A|(|\hat a|+2\sigma_a)}{|K|}.$$

This is an error scale, not a joint confidence level. With alpha fixed to zero, drop the alpha term entirely and obtain $99/0.954=103.77$ in these units, as in [R444](../R444/NOTES.md).

## P4 · Exposure obstruction

Lange's Cs comparison spans MJD 55479–58830, the optical series 57527–59081. Filzinger extends the latter to 59900. To see why substituting the second rate can fail, consider an illustrative **endpoint secant** on each of these ranges, not the papers' actual estimators. Let $t=(\mathrm{MJD}-57527)/365.25$ in years and let $\ln\alpha$ vary by $\lambda t^2/2$, with λ in inverse years squared. Its secant rate is λ times the midpoint. The two optical midpoints differ from the Cs midpoint by 4598/1461 and 6236/1461 years respectively. At r = 0 the inferred spurious r is $A\lambda$ times that difference divided by K. Real regression weights require their own moment comparison. This example demonstrates a possible bias and supplies no measured correction.

## P5 · Dependence on the input

| K | Fixed alpha | Additional upper allowance per unit of absolute A, 2021 | Same, 2023 |
|---|---:|---:|---:|
| 0.954 | 103.77 | 3.3543 | 0.7128 |
| 0.909 | 108.91 | 3.5204 | 0.7481 |
| 0.893 | 110.86 | 3.5834 | 0.7615 |

For fixed L and K, changing the alpha estimate moves the inferred central r by $A(0.18-1.0)/K=-0.82A/K$ in the table units. This is a counterfactual common-rate substitution across different windows. [R519](../R519/NOTES.md) evaluates a signed partial-response scenario.

The last two K values use R444's illustrative proton sensitivities 0.093 and 0.109 while holding the nuclear correction fixed. The allowance shrinks under the newer estimate if the rates are common. The inference requires the energy-scale convention, a specified A, and the common-rate assumption. It gives no limit on arbitrary oscillatory signals or curvature.

Reproduce with `python -B experiments/R518/check.py`.
