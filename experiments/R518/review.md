# R518 independent review

Scope: frozen P1–P5 plan, both archived arXiv sources, reported signs, dates and units, constant-rate algebra, error propagation, and the interval witness. Reviewed the local PDFs and extracted text in `/tmp/eureka-r518/`; no source lab was modified and no data fit or simulation was run.

## Verdict

**One mandatory completion is needed for P5.** The source transcription, signs, units, date ranges, and P1–P4 algebra check out. P5's table quantifies the change in the conservative uncertainty allowance per |A|, but does not quantify the change in the inferred central rate under the planned common-constant-rate substitution. Add the conditional central-rate shift or mark that part of P5 unresolved. For the same L and K, substituting the reported central alpha rates gives

\[
\Delta r = \frac{A(0.18-1.0)}{K} = -\frac{0.82A}{K}\times10^{-18}\ {\rm yr}^{-1},
\]

when A is the dimensionless differential alpha sensitivity and the rate inputs are in the stated (10^{-18}\,\mathrm{yr}^{-1}) units. This is only a counterfactual same-window comparison: P4 correctly shows that the records have different exposures, so it must not be presented as a measured correction. The planned strange-charge variants change K but do not remove the need to state this conditional dependence.

## Source and equation checks

- Lange et al. (arXiv:2010.06620 v2) report E3/E2 fractional slope \(-6.8(7.5)\times10^{-18}\,\mathrm{yr}^{-1}\), sensitivity \(\kappa_\alpha=-6.95\), and inferred \(\dot\alpha/\alpha=1.0(1.1)\times10^{-18}\,\mathrm{yr}^{-1}\). Their E3/Cs slope is \(-31(34)\times10^{-18}\,\mathrm{yr}^{-1}\). The signs in R518's (O=-6.95a) and (L=Aa-Kr) convention are consistent with the optical numerator and Cs denominator.
- Filzinger et al. (arXiv:2301.03433 v1) report the combined E3/E2 drift \(-1.2(1.8)\times10^{-18}\,\mathrm{yr}^{-1}\), corresponding to \(\dot\alpha/\alpha=1.8(2.5)\times10^{-19}\,\mathrm{yr}^{-1}\). R518's conversion to (0.18(0.25)) in units of (10^{-18}\,\mathrm{yr}^{-1}) is correct. The later estimate includes the earlier record and is properly described as an alternative, not independent evidence.
- The cited windows are supported by the sources: Lange's E3/Cs record MJD 55479–58830 and E3/E2 record MJD 57527–59081; Filzinger's combined optical record extends from MJD 57527 through 59900. Filzinger's new portion is MJD 59097–59900, so the small gap is real and the broad endpoint interval is accurately reported. The endpoint-secant example is explicitly distinguished from the papers' actual regression estimators.
- For (r=(Aa-L)/K), the variance identity and covariance envelope in P3 are correct. With (L=-31(34)), the alpha-fixed (2\sigma) absolute envelope is \((31+2\cdot34)/0.954=103.7736\) in the stated units. The added allowances per |A| are (3.2/0.954=3.3543) for the 2021 alpha estimate and (0.68/0.954=0.7128) for 2023. The other K rows also reproduce.
- P4's quadratic witness has secant slope equal to \(\lambda\) times the interval midpoint. Relative to the Cs midpoint, the optical midpoint offsets are (4598/1461) and (6236/1461) years. Thus its stated secant differences and the units of the implied spurious rate are correct.
- The local PDF hashes match the source record. `python -B experiments/R518/check.py` exits successfully with all PASS lines.

## Optional clarification

- State directly that the P3 triangle bound is conservative and not a joint confidence interval; the existing text already says it is not a joint confidence level.
