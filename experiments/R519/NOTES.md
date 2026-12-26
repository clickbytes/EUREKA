# R519 · A conditional numerical correction for alpha drift

E-476 · 2026-12-26 · [plan](PLAN.md) · [run and pins](RUN-001.md) · [output](results.txt) · [review](review.md)

For a common constant rate and the partial sensitivities below, the [R518](../R518/NOTES.md) central magnitude plus twice the largest standard error goes from **1.038 to 1.067 × 10⁻¹⁶ per year** when substituting the 2023 optical alpha estimate for fixed alpha at K = 0.954. This change is conditional on the coefficient path and the covariance envelope. There is no detection or new measured bound here.

## Q1 · Sign and reference

[Godun et al., p. 4](https://arxiv.org/pdf/1407.0164v2#page=4) use the logarithmic frequency ratio in numerator-minus-denominator order. With their E3 coefficient −5.95 and Cs coefficient +2.83 the E3/Cs partial response to alpha is −8.78. Replacing it by −2 would omit most of the response. Their E2 coefficient +0.88 would imply −6.83 for E3/E2. [Lange et al., Eq. 2 and accompanying text](https://arxiv.org/pdf/2010.06620v2#page=4) use −6.95 for that optical ratio. We keep each paper's reported alpha rate in R518. The E2 mismatch is a calibration caveat, not evidence for evolving constants.

## Q2 · Transform variables

[Guéna et al., Table I](https://arxiv.org/pdf/1205.4235v2#page=4) give the Cs coefficients 2.83, 1, 0.002 for alpha, electron-to-proton mass ratio and light-quark mass relative to the strong scale. Their mass ratio is the reciprocal of Lange's. The mass response in **E3/Cs** is −1 for the former convention or +1 for the latter. We retain the small quark term even though Godun neglect it. In the [R440](../R440/NOTES.md) fixed-Yukawa approximation,

$$d\ln(m_e/m_p)=(1-f_p)\,d\ln(v/\Lambda),\qquad d\ln X_q=d\ln(v/\Lambda).$$

Hence $L=-8.78a-Kr$ with $K=1-f_p+0.002$, where L, a and r are log rates of E3/Cs, alpha and the Higgs to strong scale ratio. This substitution assumes no extra alpha-induced mass or nuclear response beyond the selected partial derivatives. All rate estimates refer to the same constant-rate hypothesis.

## Q3–Q4 · Comparison in units of 10⁻¹⁸ per year

Use the [R518 measurements and time windows](../R518/NOTES.md), including [Filzinger et al., supplemental Eq. 9](https://arxiv.org/pdf/2301.03433v1). The two optical analyses overlap. They are alternatives. For K positive and A = −8.78,

$$\hat r=(31+A\hat a)/K,\qquad \sigma_{min}=|34-|A|\sigma_a|/K,\qquad \sigma_{max}=(34+|A|\sigma_a)/K.$$

Perfectly positively correlated errors give the maximum for this sign of A. Perfect anticorrelation gives the minimum. The reported uncertainty of each slope is used as a standard error for this exercise. Unknown input correlations, constant-rate assumptions and sensitivity coefficients limit interpretation.

| K | Alpha scenario | Estimate | Standard error range | Absolute estimate + twice maximum error |
|---|---|---:|---:|---:|
| .954 | fixed | 32.49 | 35.64 | 103.77 |
| .954 | 2021 | 23.29 | 25.52–45.76 | 114.82 |
| .954 | 2023 | 30.84 | 33.34–37.94 | 106.72 |
| .909 | 2023 | 32.36 | 34.99–39.82 | 112.00 |
| .893 | 2023 | 32.94 | 35.62–40.53 | 114.01 |

The last two K values are scenarios from [R444](../R444/NOTES.md), not a full nuclear uncertainty interval. The fixed-alpha control gives 99/K. The input errors alone do not provide a confidence level for the envelope.

## Q5 · What is still free?

If $d\ln(m_e/m_p)$ has an extra term $h\,d\ln\alpha$, the effective coefficient changes to $A-h$. Replacing r by $r-ha/K$ gives the same L. The optical comparison measures a and cannot determine h. The same issue arises for any uncalibrated contribution to A. Thus the numerical result is a reproducible partial-response scenario. It does not settle a theory in which multiple masses and couplings vary independently. Zero K removes the scale channel and zero alpha drift masks this particular ambiguity.

Reproduce with `python -B experiments/R519/check.py`.
