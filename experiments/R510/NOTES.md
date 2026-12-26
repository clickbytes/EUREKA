# R510 · Which one-percent histories survive a change of test?

2026-12-26 · [E-465 and E-466](../../FINDINGS/EVIDENCE.md) · [plans](PLAN.md) and [second iteration](PLAN-2.md) · [checks](check.py) and [coverage](coverage.py) · [output](results.txt) · [review](review.md) · [run](RUN-001.md)

**Two different effects matter.** The original pair of separate cuts and a joint Gaussian test select entirely different PDG cases at the high density endpoint. Matching their joint coverage removes that complete reversal. Even then the number of cases depends on the shape of the test. The LBT sample gives zero in all these endpoint comparisons.

## Scope

All inputs are local at EUREKA 3951ac19d2d22c899bab311dbb90b50f525e0a7d. See [R498](../R498/NOTES.md) for the frozen shift after electron–positron annihilation, [R500](../R500/review-data.md) for observational caveats, [R507](../R507/NOTES.md) for the two nuclear extrapolations and [R509](../R509/analyze.py) for errors. Use the stored +1% histories for v relative to the strong scale, not a constant change during nucleosynthesis. The gravity response coefficient c multiplies twice the change in log scale ratio in the change in log Newton coupling in the adopted units. C labels the field history. Every test here is dimensionless. No new observations or network runs.

Use residuals (prediction minus center) divided by combined error. Helium mass fraction uses PDG 0.245 ± 0.003 or LBT 0.2458 ± 0.0013. Deuterium in units of 10⁻⁵ relative to hydrogen uses 2.513 ± 0.028. Add the R507 standard theory errors in quadrature as R509 did, PRIMAT for helium and the selected rate set for deuterium. These are alternatives, with shared inputs. Counts are neither probabilities nor independent trials.

## E-465 · Eliminate one shared density coordinate

F1. Let a and b be one positive yield at the two stored endpoints. R509 interpolates at x = sf between 0 and 0.96 as

$$y(x)=a(b/a)^{x/0.96}.$$

[The driver](../R509/scan.py) uses a density multiplier of $(1+d)^x$ with $d=0.01$, whereas the [stated model](../R509/PLAN.md) gives $(1+fd)^s$. Their log difference starts at $-sf(1-f)d^2/2$. We reproduce the driver. This distinction prevents interpreting x as an exact constraint on the stated model.

F2. For center m and combined error σ the two positive edges m ± kσ map to

$$x_\pm=0.96\,\frac{\ln[(m\pm k\sigma)/a]}{\ln(b/a)}.$$

Sort these endpoints even for decreasing yields. If a = b keep the full segment exactly when the constant is inside. Intersect both intervals with [0,0.96]. Touching counts. A separate density for each element would change the question.

F3–F4. Among 128 combinations per sample the only nonempty intervals end at 0.96 and start as below. All use PDG, KSW, NACRE II and neutron–proton input 1.71 MeV. Suffix 0 sets the triton and helium binding responses to zero and 1 uses the R507 estimates.

| History (c, C) | response | k=1.91 | k=1.96 | k=2.01 |
|---|---|---:|---:|---:|
| A (0, 0.92) | 0 | .6752 | .5664 | .4579 |
| A | 1 | .6126 | .4894 | .3663 |
| B (2/7, 0.68) | 0 | empty | empty | .9334 |
| B | 1 | empty | empty | .8519 |

Contraction requires tolerance of every additive pull perturbation up to 0.05 per component at a common x. Expansion allows favorable perturbations. This is a stress test. The [R509 review](../R509/review.md) reports direct runs at x = 0.60 just outside the original cuts despite the interpolated pass. **These crossings describe the interpolant only.**

F5. With fixed standardized Gaussian residuals u and v (helium and deuterium, v here denotes a residual), correlation ρ and q = −2 ln 0.05, the 95% ellipse requires

$$q\rho^2-2uv\rho+u^2+v^2-q\le0,\qquad |\rho|<1.$$

Intersect the interval between real roots with the open correlation domain. The roots are $(uv\pm\sqrt{(q-u^2)(q-v^2)})/q$. A negative discriminant gives no solution. At x = 0.96 A0 has pulls (−1.7800, +1.7796) and A1 (−1.7799, +1.7697). Their allowed correlations are approximately [−0.9999999713, −0.05737] and [−0.9999816044, −0.05144]. No correlation is inferred. At zero correlation the exploratory endpoint comparison accepts B0 and B1 only, versus A0 and A1 only for the separate cuts.

## E-466 · Match coverage before comparing shapes

G1–G3. For independent standard Gaussian components the probability inside a square is the product of two marginal probabilities. Integrating the rotationally symmetric density in polar coordinates gives the disk probability. Thus the smallest joint coverages accepting a point are

$$p_{box}=\mathrm{erf}(\max(|u|,|v|)/\sqrt2)^2,\qquad p_{disk}=1-e^{-(u^2+v^2)/2}.$$

Both start at zero and tend to one. Invert with $k=\Phi^{-1}((1+\sqrt p)/2)$ and squared radius $-2\ln(1-p)$.

G4. High endpoint only, PDG. LBT has empty sets throughout.

| Joint coverage | Square | Disk |
|---|---|---|
| 90.2508% (original k=1.96) | A0, A1 | empty |
| 95% (k=2.23648) | A0, A1, B0, B1 and both B responses at 1.87 MeV | B0, B1 |

G5. Bounds below are rounded. Among A0 and B0 the square picks A0 alone for p in [0.85548, 0.91090). The disk picks B0 alone for [0.93911, 0.95789). **These intervals do not intersect.** Opposite rankings survive, but the apparent exclusive swap requires unequal coverage for this pair.

No test here establishes a preferred gravity response, a density law, or exclusion of the STO extension. A physical comparison needs a justified joint error model including shared theory and density uncertainties without double counting. The Gaussian exercise has fixed inputs and no correction for selecting a history. No novelty claim. Reproduce with `python -B experiments/R510/coverage.py` from the repository root.

## E-467 · Can the archived errors supply the correlation?

[Third plan](PLAN-3.md) · [source of the error budget](../R498/report.py) · [check](bounds.py) · [full intervals](bounds.txt). Reproduce with `python -B experiments/R510/bounds.py`.

H1. R498 combines eight rate responses, neutron lifetime and density by quadrature and includes an additional helium uncertainty of 0.0002. Reconstructing the PRIMAT helium theory standard deviation gives **0.0002350005**, in agreement with R509's input. The older 0.00029 in [R498 prose](../R498/NOTES.md) differs. We preserve the stored convention including PRIMAT helium errors for NACRE II predictions.

H2–H3. Suppose observations are independent of one another and of theory. Keep the standard response errors fixed at the shifted point. Let a,b be helium and deuterium theory standard deviations, S,T the corresponding total errors, h,d the signed responses to one common density uncertainty of 0.00015 in baryon density parameter Ω_b h² (the h in that conventional symbol is the reduced Hubble constant). Here d denotes a response, distinct from the earlier shift. Let F be the helium error component independent of deuterium, orthogonal to the other helium components. Cauchy gives $|\rho|\le ab/(ST)$. Removing the common density direction yields the stronger interval

$$\rho\in\frac{hd\ \pm\ \sqrt{(a^2-h^2-F^2)(b^2-d^2)}}{ST}$$

where ± denotes the closed interval between the endpoints. Indeed the remaining covariance is a dot product of vectors with the two residual norms. Aligned or opposite vectors attain the extremes, and rotation fills the interval. A zero norm fixes the covariance at hd. This is sharp with unrestricted residual directions. It is an outer bound for the actual rates. PRIMAT records more signed components than we use. NACRE II provides a density slope, recovered as a signed yield difference by multiplying by the standard yield and 0.00015/0.02230. The density uncertainty is counted once around a specified endpoint.

H4–H5. Intersect each interval with F5. At x = 0.96, under the fixed Gaussian 95% test, the counts across all 256 pairs are

| Independent F | PDG NACRE II correlation range | All correlations | Some only | None |
|---|---|---|---|---:|
| 0.0002 | [−0.03791, +0.02701] | B0, B1 | — | 254 |
| 0 | [−0.07549, +0.06459] | B0, B1 | A0, A1 | 252 |

F = 0 lets the floor share uncertainty while retaining its variance. Both B cases survive even the larger range. The independent floor prevents the negative correlation A requires. This is a sensitivity result for the specified error decomposition. No physical source for a shared floor has been established. The rates, c and C cannot be inferred separately from the table. No one-percent history passes with LBT in either envelope at this endpoint.
