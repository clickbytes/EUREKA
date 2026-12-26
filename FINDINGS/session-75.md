# Which five clock exposures could exclude a single quadratic field?

Session 75 · 26 December 2026 · E-506–543 · R549–586

[Six-page paper P188](../papers/P188/paper.pdf) · [Decision sheet](../papers/P188/final-equations.png) · [Finite S2 extension](../experiments/R586/NOTES.md) · [Verification](../experiments/R579/VERIFICATION.md) · [Evidence](EVIDENCE.md) · [Review](REVIEW.md)

**A pair of regular oscillator squares can produce five reported levels for which each four-level subset fits a single oscillator, while the five levels together exclude every single oscillator on the declared band.** The same masses, epoch and exposure design work for two different finite interpretations of STO N12. Each law produces its own predicted levels. A rival may choose either law, any field strength for the exclusion, a frequency anywhere in the band, a clock zero and a linear drift. The four-reading fit uses a strength allowance and may change its frequency and drift between subsets.

The conclusion is conditional on a prescribed matter-era history, a positive additive response without cross terms, fixed material coefficients and ordered exposures. The worked ten-year comparison allows a raw log mass-ratio error on each side of about $9\times10^{-36}$ for the specified composition. This is a sufficient budget for a deliberately tuned signal. We have no measured record, physical clock transfer or demonstrated instrument sensitivity at that scale.

## The question for STO

[S2 and N12](../experiments/R546/NOTES.md) at the [frozen source](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L68) motivate two distinct steps. S2 gives a differential mass-ratio law. Its finite extension for $m_i=a_i\Lambda+b_i v$ with fixed nonnegative coefficients can be calculated exactly. The quadratic response of v in N12 needs a choice of what scale is held fixed and what the shift means at finite size.

Set $R=v/\Lambda$, pick the reference value $R_*$ at zero field, and set $Z=R/R_*-1$. If p and q are the two reference mass fractions attributable to v, the normalized mass ratio and raw log gain are

$$
K=\frac{1+pZ}{1+qZ},\qquad
\frac{d\ln K}{d\ln R}=\frac{(p-q)(1+Z)}{(1+pZ)(1+qZ)}.
$$

This sensitivity evolves even for fixed coefficients. The numerator and denominator share a mass unit that cancels at each event. A real frequency standard must still be shown to track this ratio. For $p=q$ every square is silent. For $p\ne q$ a resolved ratio with the clock line removed gives $Z=(K-1)/(p-qK)$, provided the denominator and positive-ratio domain are respected. Inverting an averaged K generally returns an exposure-dependent effective value. [Finite inverse and calibration](../experiments/R581/NOTES.md) · [Exposure challenge](../experiments/R578/NOTES.md)

For a positive dimensionless square S, compare the fractional law $Z=S$ and the log law $Z=e^S-1$. Either interprets a shift of v as one of R only after fixing the other response or prescribing the change of R directly. Given the same S, their raw log separation is bounded by $S^2/2$, including either order of positive averaging. If $S\le10^{-6}$ across each gate, the resulting gap is at most $5\times10^{-13}$. Two closed allowances of $2.5\times10^{-13}$ can therefore share a record. In continuous ideal time a nonzero regular oscillator cannot change its frequency, amplitude and affine drift to turn one law exactly into the other. The analytic forms force a shared node set, then incompatible second-order coefficients. This identity proof requires a common origin. A finite separating schedule exists under compact strictly positive priors and calibrated translated exposures. It supplies no economical cadence. [Two laws under refitting](../experiments/R585/NOTES.md)

## Why the answer changes at four readings

| Assumptions on the rival | Four-row conclusion | Evidence |
|---|---|---|
| Constant offset, positive local interval and two freely excited phases, narrow continuous prior | One constructed pair defeats the whole ±1% band at finite width and closed per-side error $A/100$. Its cosine branch diverges at an extrapolated origin. | [R549–551](../experiments/R551/NOTES.md) · [Rank loss](../experiments/R552/NOTES.md) · [Restriction of the center test](../experiments/R553/NOTES.md) |
| Regular origin, freely fitted constant per rival, long integer cadence | The raw contrasts become moments weighted by the fourth power of a sine. Different frequencies can alias. At four point epochs two regular modes suffice for any finite positive mixture with unconstrained positive frequencies. | [Contrasts](../experiments/R554/NOTES.md) · [Width](../experiments/R555/NOTES.md) · [Distance](../experiments/R556/NOTES.md) · [Aliases](../experiments/R557/NOTES.md) · [Moment cone](../experiments/R558/NOTES.md) |
| Regular origin, fitted constant, common relative weighting proportional to squared relative time | One pair defeats every positive rival frequency using two signed moment inequalities, including arbitrarily many phase wraps. The illustrative center span is 2.14 million years. | [Interval implication](../experiments/R559/NOTES.md) · [Witness](../experiments/R560/NOTES.md) · [Sensitivity](../experiments/R561/NOTES.md) · [Fifth moment](../experiments/R563/NOTES.md) |
| Free offset and drift, late compact hull and continuous prior with a full trial turn | At small response a fitted regular rival can reproduce any quartet of the mixture with a strength reserve of 12.5%. | [Four-level construction](../experiments/R575/NOTES.md) · [Joint hypotheses](../experiments/R579/review.md) · [Finite composition](../experiments/R583/NOTES.md) |
| Same strength ceiling, no reserve | A separate pair spends the entire cap and defeats every one-mode rival in the four-reading example. The 12.5% reserve above is sufficient. Its minimum is unknown. | [Explicit contrast boundary](../experiments/R576/NOTES.md) |

At late proper times a single frequency can absorb a local slope and curvature. With a free affine clock calibration a nearby trial can even match the mixture through third order under the stated phase and amplitude premises. This explains the fourth-order size of the fifth reading's residual. [Local alias and corrected gain](../experiments/R562/NOTES.md) · [Known drift test](../experiments/R565/NOTES.md) · [Curvature](../experiments/R566/NOTES.md) · [Resource scale](../experiments/R567/NOTES.md) · [Cubic](../experiments/R568/NOTES.md) · [Third-order match](../experiments/R571/NOTES.md)

The four-level interpolation uses the exact finite mean. Two barycentric curvature coordinates remove the affine columns. In a high-frequency turn their response winds around zero. At each trial the first two gates determine the rival's fitted line, including its effect on exposure weights. A two-dimensional intermediate-value argument matches both remaining coordinates. It requires strictly ordered supports and free line coefficients. For the log of a mean ratio it also requires translated copies of a common profile. The contrast proof can be ill-conditioned near support collisions. [Finite determinant averages](../experiments/R572/NOTES.md) · [Actual line image](../experiments/R573/NOTES.md) · [Uniform response](../experiments/R574/NOTES.md) · [Signed gain](../experiments/R580/NOTES.md)

## Test an actual five-row record

[Use the exact decision sheet with five rows](../experiments/R577/LEVELS.md) · [Inspect the worked example](../experiments/R577/levels-example.txt)

Use a late proper-time support hull $[t_a,t_b]$ and a continuous band of proper angular frequencies $[w_-,W]$. Check $w_-t_a\ge4$ and $W(t_b-t_a)+\ln(t_b/t_a)\le\pi/2$. Obtain five log levels $Y_i$, indexed 0 to 4, with strictly separated positive supports. For arithmetic log levels use proper-time centroids $t_i$. For a log after ratio averaging use translations of the same acquisition profile. Let $e_i$ cover all rival level and reference errors relative to the reported data.

For each of 012, 014, 034, 123, 234 set $\rho=(t_j-t_i)/(t_k-t_i)$ for the ordered triple ijk. Compute the following number for both choices of sign.

$$
M_{ijk}(\sigma)=
\frac{\sigma(-1)^i[(1-\rho)Y_i+\rho Y_k-Y_j]-(1-\rho)e_i-e_j-\rho e_k}{2}.
$$

Take the minimum of the five values for each orientation, then the larger of the two minima. A strictly positive answer excludes the whole one-square union under the stated premises. Equality is inconclusive. The quantity is the optimum common-line alternating margin in the reported units. Adding a line leaves the three-row values unchanged. With irregular shapes in a log of an averaged ratio, an affine baseline alone can fake the signature. The comparator must pass through the same gate as the rival. [Decision on measured levels](../experiments/R577/NOTES.md) · [Width counterexample](../experiments/R578/NOTES.md)

The physical reason for this test is a count of intersections. One proper oscillator has at most one node or turn inside this phase hull. On an interval of a fixed slope sign, every curvature zero of the finite clock response crosses in one orientation. A level of the derivative can then occur at most twice. Five ordered signs relative to a line would require at least three derivative meetings. This survives the changing fractions of both materials. The exponential branch admits positive curvature of the transfer near zero, so it needs a separate calculation. The completed cubic in R586 supplies its sign across the reference-share box. [Phase proof](../experiments/R564/NOTES.md) · [Single square](../experiments/R569/NOTES.md) · [Fractional composition](../experiments/R582/NOTES.md) · [Union proof](../experiments/R586/NOTES.md)

## Size of the witness

Choose the [R570 harmonic pair](../experiments/R570/NOTES.md) with one node and a second sine factor at its peak. Write $x=2\omega(t-t_c)$ and $d=\omega L$. The exposure windows have centers $x/d=-2,-\sqrt2,0,\sqrt2,2$ and radius 1/20 in this variable. The pair weights depend on the proper span $2L$. A calibrated line cancels the leading trend. The remaining quartic has the required signs over each whole gate. Both finite choices transmit an alternating margin above $|p-q|A d^4/25$ in the raw log ratio. The construction permits a cost $|p-q|A d^4/100$ per side.

| Outer span in proper years | Closed per-side log allowance for p = 3/4, q = 1/4 | Clock interpretation |
|---|---:|---|
| 10 | $9.06\times10^{-36}$ | Finite reference shares halve the unit-response allowance |
| 40 | $2.3195\times10^{-33}$ | A separately adjusted mixture at the longer span |

The premise uses $A\simeq1.2560\times10^{-10}$ at the nominal weight, a matter-only extrapolation and the conditional normalization in [R584](../experiments/R584/NOTES.md). For four-subset compatibility use $m_0=w_-/W$, $n/m_0^2\le10^{-4}$ in [R583 units](../experiments/R583/NOTES.md), $w_- t_c\ge3000$, $(W-w_-)t_c\ge2\pi$, $|W(t-t_c)|\le .005$ and the 9/8 allowance. These conditions hold in the two examples. If the true rival has different calibration or mass priors, revisit both sides. A lower bound on the magnitude of the generating share difference is necessary for a uniform positive guarantee. No instrument, dark matter fraction or field count has been measured.

## Review and next question

The first four-row result, a singular matrix example, the signed slope enclosure and the inflection arguments all received challenges. The abstract singular matrix in R552 still lacks a physical realization. The local coefficient budget in R562 was doubled after a signed counterexample. R564 withdrew forward rotation at every point under arbitrary expansion. The matter-specific late bound uses extra premises. R574 now specifies unit sensitivity at the relevant law. R586 retains the missing inverse-velocity term found during replay. Earlier versions and failed checks remain in the run records.

The 38 studies contain 190 linked targets, including the P188 synthesis. Each study has its own protocol and independent AI challenge. Analytical checking covers selected identities and conditions. Scientific assessment stays with the author. [Verification and commands](../experiments/R579/VERIFICATION.md) · [All review scopes](REVIEW.md) · [Previous session](session-74.md)

The next question is whether replacing exact matter expansion by an allowed interval for the expansion rate and its time derivative preserves the changing-composition crossing argument. A distortion of the common phase clock could consume the tiny pair margin even when the single-mode root count survives.
