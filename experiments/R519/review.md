# R519 independent source and arithmetic review

2026-12-26. Reviewed the frozen [plan](PLAN.md) against only the requested local paper PDFs and extracted text in `/tmp/eureka-r518/`: Godun et al., [arXiv:1407.0164v2](https://arxiv.org/abs/1407.0164v2), submitted 1 Oct 2014 (PDF p. 4); Guéna et al., [arXiv:1205.4235v2](https://arxiv.org/abs/1205.4235v2), submitted 22 Aug 2012 (Table I, PDF p. 4, and Table II); Lange et al., [arXiv:2010.06620v2](https://arxiv.org/abs/2010.06620v2), submitted 7 Jan 2021 (Table II, PDF p. 4); Filzinger et al., [arXiv:2301.03433v1](https://arxiv.org/abs/2301.03433v1), submitted 9 Jan 2023 (main text and supplemental Eq. 9, PDF p. 6). No search snippets or further source claims used. All four requested PDFs and text files were present; no access failure.

## Source findings and response convention

Godun p. 4 writes a signed ratio response
\[
 d\ln(\nu_1/\nu_2)= (A_1-A_2)d\ln\alpha +(B_1-B_2)d\ln\mu,
\]
with \(\mu=m_p/m_e\), \(A_{E3}=-5.95\), \(A_{E2}=+0.88\), \(A_{Cs}=+2.83\), \(B_{E3}=B_{E2}=0\), and \(B_{Cs}=-1\). Therefore the signed fixed-\(\mu\) E3/E2 alpha coefficient from the individual lines is \(-5.95-0.88=-6.83\), while the E3/Cs coefficient is \(-5.95-2.83=-8.78\). The E3/Cs ratio also has the independent-variable term \(+d\ln(m_p/m_e)\). Do not carry only its alpha coefficient into an STO path unless that path fixes or specifies the mass-ratio response.

Filzinger Eq. 4 defines a positive quoted \(k_\alpha\) by \(d\ln(\nu_1/\nu_2)=-k_\alpha d\ln\alpha\); it gives \(k_\alpha=6.95\) for E3/E2. Thus its signed E3/E2 coefficient is \(-6.95\), not \(+6.95\). Eq. 9 reports \(d\ln\alpha/dt=+1.8(2.5)\times10^{-19}\,{\rm yr}^{-1}\), i.e. \(+0.18\pm0.25\) in the R518 units of \(10^{-18}\,{\rm yr}^{-1}\). Lange Table II reports the E3/E2 drift \(-6.8(7.5)\times10^{-18}\,{\rm yr}^{-1}\), alpha estimate \(+1.0(1.1)\times10^{-18}\,{\rm yr}^{-1}\), and E3/Cs drift \(-31(34)\times10^{-18}\,{\rm yr}^{-1}\). The signed E3/E2 convention is consistent in sign with \(-6.95\); dividing displayed rounded central values is not an exact reproduction of the tabulated alpha estimate.

The requested two E2 conventions should be kept visibly separate. Convention G uses Godun's individual transition values and implies E2/Cs \(=0.88-2.83=-1.95\), then E3/Cs \((-6.83)+(-1.95)=-8.78\). Convention F uses Filzinger's signed E3/E2 value \(-6.95\) with the same Godun E2/Cs component, giving the conditional composite \(-8.90\). This second composite mixes the later ratio coefficient with the earlier component convention; it is a sensitivity comparison, not a new paper-reported E3/Cs coefficient. The 0.12 difference is modest but should not be hidden. A still different number in Guéna Table I, \(k_\alpha=1.0\) for its generic Yb+ entry, produces Yb+/Cs \(1.0-2.83=-1.83\) in Guéna Table II. That row is not identified as the E3 transition; applying it to E3/Cs would silently substitute a different clock response. Guéna's Table I also uses \(\mu=m_e/m_p\), opposite to Godun's definition, and lists Cs \(k_\mu=1\), \(k_q=0.002\). Preserve the basis and ratio orientation when comparing rows.

## Conditional map to the R518 calculation

With \(L=d\ln(\nu_{E3}/\nu_{Cs})/dt\), the source-level model is
\[
 L=A\,a + b\,m,\qquad a=d\ln\alpha/dt,\quad m=d\ln(m_p/m_e)/dt,
\]
where \(A=-8.78\) (G) or the conditional \(-8.90\) (F), and \(b=+1\) in Godun's convention. R518's reduced equation \(L=Aa-Kr\) follows only after specifying how \(m\) and the proton/nuclear terms map onto \(r=d\ln(v/\Lambda_{QCD})/dt\). The fixed-alpha scale coefficient can be carried as R518 does: \(K=0.954,0.909,0.893\) for its three declared proton-response cases. The coefficient \(A\) above is a partial alpha derivative at fixed \(m\); if alpha motion also changes the proton mass or nuclear response along the proposed path, then \(A_{eff}=A+\partial m/\partial a\) (with any remaining nuclear terms) is not determined by these four sources. The plan's Q5 obstruction is real: keep that extra term explicit/unknown, or call any numeric result conditional on setting it to zero. Do not identify the independent-constant fit with the STO path.

The tempting positive exponent "2" is not the measured differential coefficient. For a deliberately simple hyperfine-versus-optical convention with Cs alpha exponent 2 and a zero-alpha optical line, the E3/Cs numerator-over-denominator response would be \(A=-2\). The source values instead give negative coefficients of magnitude about 8.8. The comparison is conditional because even the simple exponent omits relativistic E3 and E2 corrections and alpha-driven mass/nuclear terms. The R518 fixed-alpha endpoint is unaffected by \(A\): \(99/K=103.77,108.91,110.86\) in units of \(10^{-18}\,{\rm yr}^{-1}\), for \(K=0.954,0.909,0.893\). It is an absolute central-plus-two-marginal-sigma envelope, not a joint confidence limit.

## Unknown covariance: both extrema

For \(r=(Aa-L)/K\), using the Lange central \(L=-31\) and errors \(\sigma_L=34\),
\[
 K^2\sigma_r^2=\sigma_L^2+A^2\sigma_a^2-2A\,\mathrm{Cov}(L,a).
\]
For the negative A values here, maximum positive covariance \(\rho=+1\) gives \(\sigma_{Aa-L}=34+|A|\sigma_a\), the larger error; maximum negative covariance \(\rho=-1\) gives \(|34-|A|\sigma_a|\), the smaller error. These are mathematical endpoint cases, not estimates of actual correlation. Values below are central magnitude plus twice that standard error, in units of \(10^{-18}\,{\rm yr}^{-1}\); divide each by K for the conditional r envelope.

| Alpha input and A convention | \(|Aa-L|\) central | \(\rho=-1\) numerator | \(\rho=+1\) numerator |
|---|---:|---:|---:|
| Lange \(a=1.0\pm1.1\), G \(A=-8.78\) | 22.22 | 70.90 | 109.54 |
| Lange \(a=1.0\pm1.1\), F \(A=-8.90\) | 22.10 | 70.52 | 109.68 |
| Filzinger \(a=0.18\pm0.25\), G \(A=-8.78\) | 29.42 | 93.03 | 101.81 |
| Filzinger \(a=0.18\pm0.25\), F \(A=-8.90\) | 29.40 | 92.95 | 101.85 |

For example, the G case divided by \(K=(0.954,0.909,0.893)\) gives the \(\rho=-1\) and \(+1\) endpoints, respectively: Lange \((74.32,114.82),(78.00,120.50),(79.40,122.66)\); Filzinger \((97.52,106.72),(102.34,112.00),(104.18,114.01)\). Convention F changes these little: Lange endpoints are \((73.92,114.97),(77.58,120.66),(78.97,122.82)\); Filzinger endpoints are \((97.43,106.76),(102.25,112.04),(104.09,114.05)\). This explicitly shows that an unknown covariance can either partly cancel or add the alpha uncertainty. The alpha estimates are not independent validation channels: the later optical series incorporates earlier measurements; do not combine them as independent observations. R518's triangle bound is valid as a conservative marginal-error envelope when A is supplied, but it does not give a joint coverage statement.

For the toy \(A=-2\) convention, the corresponding envelopes before division by K are Lange \(92.60\) at \(\rho=-1\) and \(101.40\) at \(\rho=+1\); Filzinger \(97.64\) and \(99.64\). This is only an illustration of the naive exponent assumption, not the source-supported E3/Cs coefficient.

## Verdict for the frozen questions

The plan's questions are well posed as a conditional source comparison. Q1 can report signed coefficients only with numerator/denominator and parameter basis. Q2 must distinguish the partial \((\alpha,\mu,m_q/\Lambda)\) coefficients from the proposed \((a,r)\) path. Q3 should use G and F as alternatives and compare them to \(-2\), not treat \(+2\) as the observed sign. Q4's covariance extrema above are exact worst cases; its fixed-alpha limit remains a separate benchmark. Q5 cannot be closed numerically from these papers: the four sources do not determine the extra alpha-induced proton/nuclear mass response along the STO path. Keep a symbolic obstruction or state an explicit zero-extra-term assumption.
