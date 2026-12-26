# What can clocks and free fall identify?

Session 74 · 26 December 2026 · Five-hour research campaign, block 1 · E-471–505

[Working paper P187](../papers/P187/paper.pdf) · [Formula sheet](../papers/P187/final-equations.png) · [Evidence](EVIDENCE.md) · [Review](REVIEW.md) · [Verification](../experiments/R534/VERIFICATION.md)

**A clock can follow a changing scale while remaining unable to tell how many fields drive it.** For the homogeneous model below we found the exact condition under which that ambiguity persists for every positive mixture, even with perfect time resolution. Separately, combining two signed free-fall signals with a calibrated clock would test the quadratic coupling assumed in one extension of the Special Theory of Objectivity (STO). No matched detection is available here.

These are analytical tests of additional premises. They do not establish STO, mathematical precedence or instrument performance. The source lab remains unchanged at [27f8d86](../related/SPECIAL-THEORY-OF-OBJECTIVITY). The starting point was [session 73](session-73.md), EUREKA 1e06094. Each linked study gives its own frozen plan, units, controls, assumptions and record of corrections.

## 1 · The clock zero can hide a second field

Suppose a calibrated log reading is $y=y_0+\sum_i x_i^2$. The positive response constants have been absorbed into dimensionless modes. All modes follow the same equation in proper time,

$$\ddot x_i+3H\dot x_i+Qx_i=0,\qquad H=\dot a/a.$$

For a constant unknown zero, **every** such record can be explained by one squared mode and a different zero if and only if $a^6Q$ is constant throughout the interval. This is a property of the specified family of records. A single compatible record cannot establish the symmetry.

[The proof in R543](../experiments/R543/NOTES.md) changes the time coordinate by $d\tau=a^{-3}dt$. At positive constant $a^6Q$ every square is just a constant plus one harmonic in that time. The sum has the same form. Its mean can always be shifted so the result becomes a single square. The zero and negative branches need separate arguments. Equality before measurement survives identical averaging.

When the symmetry fails, an ideal continuous record can fix the zero. A second test still matters. For $z=y-y_0$ define

$$\Delta=z(\ddot z+3H\dot z+2Qz)/2-\dot z^2/4.$$

One field requires $\Delta=0$. Given the third-order evolution, positive semidefiniteness and rank at most one at one epoch are sufficient. This includes nodes. [R538 derives the criterion](../experiments/R538/NOTES.md). [R536 gives a counterexample](../experiments/R536/NOTES.md) in which four independent equations determine both coefficients of $Q=\mu+\kappa a^{-3}$ and the zero, yet $\Delta>0$. The inferred coefficients alone would misidentify the mixture.

[Small damping](../experiments/R544/NOTES.md) can leave a mixture arbitrarily close to a single field. Conversely, [R545](../experiments/R545/NOTES.md) constructs a four-reading exclusion with a positive error budget under independently specified dynamics. These are complementary sufficient conditions.

## 2 · Two sources can test the shape of the coupling

Use dimensionless canonical coordinates $x=\phi/M$ and $u=\ln(v/\Lambda_{\rm QCD})$. Fix other drivers. For a clock $Y=Y_0+ku$ and signed forces with calibrated responses $d_i$ and source compositions $f_i$, the leading unscreened model gives

$$P=\frac{\eta_1/(2d_1)-\eta_2/(2d_2)}{f_1-f_2}=\|\nabla u\|^2.$$

Subtracting removes one common charge. The two sources must have distinct weights and share a background and transfer. An exact law $P=au+b$ with nonzero slope then forces a nonconstant one-field coupling with two continuous derivatives to be $u=a(x-x_0)^2/4-b/a$ on a connected interval. Here a is the **slope**, unrelated to the cosmological scale factor in section 1. The clock zero changes the intercept. Slope inference can survive constant channel offsets. Absolute potential reconstruction needs stronger calibration.

- [R517](../experiments/R517/NOTES.md) eliminates amplitude by comparing changes. The example near a field zero gives ten-year changes in signed acceleration ratios around $10^{-24}$ to $10^{-23}$. Separate limits from different windows cannot supply that observation.
- [R521](../experiments/R521/NOTES.md) generalizes the subtraction to a vector. [R522](../experiments/R522/NOTES.md) and [R523](../experiments/R523/NOTES.md) show how unequal transfer or timing breaks it. [R524](../experiments/R524/NOTES.md) identifies which directions a complete grid can constrain.
- [R525](../experiments/R525/NOTES.md) proves the interval result. [R526](../experiments/R526/NOTES.md) classifies the global Euclidean case. An annulus defeats the local multi-field version. [R527](../experiments/R527/NOTES.md) gives smooth examples where the residual tends to zero and the distance from every quadratic stays positive. [R528](../experiments/R528/NOTES.md) compares earlier geometry and leaves priority open.
- [R532](../experiments/R532/NOTES.md) recovers field distance from a general positive profile. [R533](../experiments/R533/NOTES.md) adds a source-free equation to infer a potential derivative on a regular branch. [R534](../experiments/R534/NOTES.md) connects these conditions in P187.

## 3 · What the archived clocks actually test

Under fixed sensitivities and common constant rates of two drivers, three signed drifts must obey a linear relation. With L = Yb⁺ E3/Cs, O = Yb⁺ E3/E2 and R = Rb/Cs the example at $K=0.954$ gives

$$J\simeq R-0.022013L-0.042695O=0.$$

[The six evaluations](../experiments/R529/NOTES.md) give residuals of magnitude 1.47–1.51 standard errors over the tested response choices and admissible covariance range. This is neither a discovery nor a precision test of the field dynamics. A Cs reference error survives, the Rb/Cs uncertainty dominates and the series cover different periods. The optical releases overlap. The original measurements and response inputs are linked in [R518](../experiments/R518/RUN-001.md) and [R519](../experiments/R519/RUN-001.md).

| Question for the experiment | Conditional answer |
|---|---|
| Can two channels remove a shared disturbance? | [R514](../experiments/R514/NOTES.md) requires distinct response directions. [R520](../experiments/R520/NOTES.md) shows that raw readings can outperform projection if the disturbance is a fitted straight line. |
| Can a reference erase the signal? | [R516](../experiments/R516/NOTES.md) shows that two optical ratios against Cs can lose their common scale sensitivity when subtracted. |
| Can different periods be compared? | [R515](../experiments/R515/NOTES.md), [R530](../experiments/R530/NOTES.md) and [R531](../experiments/R531/NOTES.md) distinguish exposure, fitted slope and harmonic transfer. A curvature bound and actual weights are missing. |
| Can the equations be tested without differentiating observations? | [R535](../experiments/R535/NOTES.md) transfers derivatives onto a chosen weight. [R537](../experiments/R537/NOTES.md) requires that weight to lie in the span of available gates for arbitrary continuous records. |

## 4 · Detection and frequency discrimination

[Five equal gates](../experiments/R539/NOTES.md) recover a sampled cosine for a nonconstant noiseless record. [R540](../experiments/R540/NOTES.md) keeps the shared errors in successive differences. [R542](../experiments/R542/NOTES.md) proves exact uniqueness for three pairwise irrationally related spacings, yet arbitrarily high frequencies can still fit a finite record to any positive tolerance without an amplitude or frequency cap.

[R541](../experiments/R541/NOTES.md) compares the R513 endpoint masses of $7.4\times10^{-30}$ and $5.08\times10^{-29}$ eV in the undamped model. At ten-year spacing and the illustrative true amplitude, the all-phase error threshold for five readings against the other free-amplitude oscillator is about $5.54\times10^{-31}$ per dimensionless reading. The previous three-reading threshold against a constant was $9.54\times10^{-22}$. The span also changes from 20 to 40 years. Neither number is a measured sensitivity.

## 5 · A transfer decision for STO N12

The pinned [N12 text](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L159) uses a quadratic shift. The finite variable matters. Denote the scale ratio relative to a reference by $1+s$ and its logarithm by $u$. In the calibrated one-field setting there are two possible completions.

| Exact law | Predicted normalized force contrast | Reading to test as a square plus a constant |
|---|---|---|
| $u=Cx^2/2$ | $P=2Cu$ | $Y=Y_0+ku$ after calibration |
| $s=Cx^2/2$ | $P=2C(e^{-u}-e^{-2u})$ | $e^{Y/k}$ with a positive baseline |

At $s=0.01$ the local slope of the second law would be interpreted as $0.970493C$ under the first. [R546](../experiments/R546/NOTES.md) shows that the second law gives a quadratic in $t=e^{-Y/k}$ even when the clock and force zeros are unknown. Fit $Z=P_0+\alpha t+\beta t^2$ to three distinct levels. The recovered coupling is $C=-\alpha^2/(2\beta)$ after sign and branch checks. Three levels interpolate the polynomial. A fourth can challenge it. This requires calibrated gains and signed, simultaneous source information.

[R547](../experiments/R547/NOTES.md) treats the positive baseline and transformed noise. [R548](../experiments/R548/NOTES.md) shows why the transformation belongs before averaging. Over the normalized range 1 to 1.01 the largest possible discrepancy between the mean scale and the exponential of its mean log is about $1.244\times10^{-5}$. That is a range bound. It does not describe the variation during any actual exposure.

**Proposal to the author.** Define the finite response and specify which quantity the instrument averages. Use P187 directly only for the log quadratic. Keep both alternatives conditional until the response and its order of accuracy are stated.

## 6 · Decision for the next block

The most useful next calculation is a joint test with **uncertain** frequency and bounded errors. The four-reading rank exclusion currently fixes the dynamics, while the frequency comparison allows unknown amplitude but fixes two candidate frequencies. Can one certificate exclude a single field over an entire specified frequency interval while retaining exposure averaging and the clock zero?

~~~mermaid
flowchart LR
    A["Signed forces and clock calibration"] --> B["P187 coupling test"]
    B --> C["Regular-branch dynamics"]
    D["Exposure kernels"] --> E["Weighted oscillator tests"]
    E --> F["Frequency and offset constraints"]
    F --> G["State rank with bounded errors"]
    C --> G
    G --> H["Open interval-wide exclusion"]
~~~

Review includes withdrawn arguments, corrected branches and failed checker attempts. The [verification record](../experiments/R534/VERIFICATION.md) distinguishes automated controls from mathematical review. Scientific acceptance remains with the author.
