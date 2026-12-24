# R333 · F02 and F03: earlier work and today's numbers

2026-12-24. Pages fetched from arxiv.org; PDFs read as `pdftotext` output, in the relevant passages only. Nothing below was re-derived or re-run.

## F02 · Has anyone matched a closure history to today's universe?

**Answer.** In the sources read, no. One paper tried one model class (global closure, linear potential) and reports that no solution is compatible with observations. Other papers show that solutions exist, or estimate orders of magnitude. This is a bounded search, not proof that no such history exists.

| Source | What is solved | Curvature and today's densities matched? | How the ends are cut |
|---|---|---|---|
| Kaloper, Padilla [1309.6562](https://arxiv.org/abs/1309.6562) (abstract only) | The global mechanism. Finite spacetime, future collapse, w near -1 is transient. | Not in the abstract. | Not in the abstract. |
| Kaloper, Padilla [1406.0711](https://arxiv.org/abs/1406.0711) (secs. 3, 4.1-4.3, end) | FRW with k and one fluid: existence of Bang/Crunch solutions by a potential argument. Order-of-magnitude estimate of the average. | No. Says the residual Lambda cannot be the dark energy. Says a large old near-FRW universe needs k = 1. A realistic fit is left to later work. | At Planck density (or curvature). Stiff fluid gives a logarithm, bounded after the cut. Black holes: interiors negligible in the volume, and their mass term below about 0.1 of today's density (Schwarzschild, rough). |
| Kaloper, Padilla [1409.7073](https://arxiv.org/abs/1409.7073) (most of the text) | Closed FRW, linear potential m^3 phi; analytic slow-roll estimates. Argues the closure picks initial values that give acceleration now. | Order of magnitude only (m^3 about M_Pl H0^2). No densities, no fit. Expects Omega_k < 0 (closed). Says a detailed analysis is warranted. | Planck density; the log from the kinetic crunch is then small. |
| Avelino [1410.4555](https://arxiv.org/abs/1410.4555) (second half and conclusions) | Closed one-fluid universes, numerical iteration. Linear potential quintessence. | No fit to data. | No cut. For w going to 1 fast enough the integral diverges, so he calls the linear model not viable. |
| Ferreira, Avelino [1508.00631](https://arxiv.org/abs/1508.00631) (main text) | Global closure, linear potential, matter, curvature; analytic and numerical. | **Tried.** Imposes abs(w+1) < 0.1, abs(Omega_k) < 5e-3, Omega_DE about 0.69. No solution: the average and <R> do not vanish. Solutions appear only with so much curvature that it dominates before the field. | A physical cutoff rho_cut at or below M_Pl^4, at both ends. |
| Kaloper, Padilla, Stefanyszyn, Zahariade [1505.01492](https://arxiv.org/abs/1505.01492) (key passages) | Local version. | Not needed: there <R> is not forced to zero. A residual is fixed by measurement and infinite universes are allowed. | Not needed. |
| Kaloper, Padilla [1606.04958](https://arxiv.org/abs/1606.04958) (keyword scan, eqs. 3-4) | Local version with graviton loops; residual from <R> is again not zero. | No cosmological fit seen. | - |
| Avelino [1411.0104](https://arxiv.org/abs/1411.0104) (abstract, conclusions, parts) | Black-hole interiors with mass inflation in the average. | No history. Interiors may matter; depends on unknown high-energy physics. This weakens the 1406.0711 black-hole estimate. | Classical; a w = 1 case diverges logarithmically at r = 0. |
| Coltman, Li, Padilla [1903.02829](https://arxiv.org/abs/1903.02829) (passages) | "Omnia Sequestra", a different local model. | Bounds the residual only. | Regulated minimal scale factor; power-law cut-off dependence in finite universes, removed in infinite ones. |
| Lombriser [1805.05918](https://arxiv.org/abs/1805.05918) (intro, sec. 2) | Changes the average to collapsing patches. | Claims Omega_Lambda = 0.697, but not with the original closure. He states the global version gives too small a residual unless the universe collapses soon or extra fields are added. | Patch collapse. |

Two points for F04.

- The 1508.00631 negative result covers one potential, one data window (2015) and its own cutoff. It does not rule out other potentials or histories.
- Its curvature window abs(Omega_k) < 5e-3 is wider than the closed side allowed below (about 0.003).

**Queries (WebSearch, standard).**

1. `vacuum energy sequestering future collapse transient dark energy cosmology historic average curvature observational fit Kaloper Padilla`
2. `vacuum energy sequestering black holes historic average singularity contribution spacetime integral divergence kinetic collapse`
3. `arXiv sequestering vacuum energy quintessence linear potential collapse fit observational data constraints curvature "historic average" 2023 2024 2025 DESI`
4. `sequestering cosmology constraints spatial curvature closed universe turnaround "vacuum energy sequestering" observational test supernovae BAO fit`
5. `Padilla sequestering "kinetic" big crunch historic average divergence black hole interior contribution later paper global sequester`

**Not found, not done.** No paper with a global-closure history matched to current data (DESI era or earlier). No full citation list was walked (no INSPIRE or ADS citation crawl). 2505.10662 (linear potential against DESI) came up; a keyword scan showed no mention of sequestering or curvature, so it says nothing on the closure.

## F03 · Today's numbers

Sign: Omega_K > 0 is open, Omega_K < 0 is closed. Errors are 68%.

**Planck 2018**, [1807.06209](https://arxiv.org/abs/1807.06209) (abstract, sec. 7.3, BAO tables).

| Data | Omega_K | Omega_m | H0 (km/s/Mpc) |
|---|---|---|---|
| TT,TE,EE+lowE, curved | -0.044 +0.018 -0.015 | - | - |
| TT,TE,EE+lowE+lensing | -0.0106 ± 0.0065 | - | - |
| TT,TE,EE+lowE+lensing+BAO | +0.0007 ± 0.0019 | - | - |
| base flat LambdaCDM | 0 (assumed) | 0.315 ± 0.007 | 67.4 ± 0.5 |
| flat, with BAO | 0 (assumed) | 0.3111 ± 0.0056 | 67.66 ± 0.42 |

**DESI DR2**, [2503.14738](https://arxiv.org/abs/2503.14738), Table V.

| Data, model | Omega_m | H0 | 1000 Omega_K | w0 | wa |
|---|---|---|---|---|---|
| DESI+CMB, LambdaCDM | 0.3027 ± 0.0036 | 68.17 ± 0.28 | 0 | -1 | 0 |
| DESI+CMB, LambdaCDM+Omega_K | 0.3034 ± 0.0037 | 68.50 ± 0.33 | 2.3 ± 1.1 | -1 | 0 |
| DESI+CMB+Pantheon+, w0wa | 0.3114 ± 0.0057 | 67.51 ± 0.59 | 0 | -0.838 ± 0.055 | -0.62 +0.22 -0.19 |
| DESI+CMB+Union3, w0wa | 0.3275 ± 0.0086 | 65.91 ± 0.84 | 0 | -0.667 ± 0.088 | -1.09 +0.31 |
| DESI+CMB+DESY5, w0wa | 0.3191 ± 0.0056 | 66.74 ± 0.56 | 0 | -0.752 ± 0.057 | -0.86 +0.23 |
| DESI+CMB+Pantheon+, w0wa+Omega_K | 0.3117 ± 0.0056 | 67.62 ± 0.60 | 1.1 ± 1.3 | -0.853 ± 0.057 | -0.54 ± 0.22 |
| DESI+CMB+Union3, w0wa+Omega_K | 0.3273 ± 0.0086 | 65.98 ± 0.86 | 0.6 ± 1.3 | -0.678 ± 0.092 | -1.03 +0.33 |
| DESI+CMB+DESY5, w0wa+Omega_K | 0.3193 ± 0.0056 | 66.82 ± 0.58 | 0.8 ± 1.3 | -0.762 ± 0.060 | -0.81 ± 0.24 |

### Proposed reference set (a choice made here, not a published combination)

- **Central point:** DESI DR2 + CMB, LambdaCDM+Omega_K: Omega_m = 0.3034, H0 = 68.50, Omega_K = +0.0023, so Omega_DE = 1 - Omega_m - Omega_K = 0.6943 (radiation neglected).
- **Omega_K window:** [-0.0031, +0.0045]. This is the union of the two-sigma intervals of Planck+BAO and the curved DESI rows above. A closed history therefore needs abs(Omega_K) <= 0.0031.
- **Omega_m window:** [0.29, 0.345]. **H0 window:** [64, 69.5]. Both are rounded two-sigma envelopes of the rows above.
- **Dark energy:** allow both w = -1 and the w0wa region (w0 in [-0.95, -0.49]; wa fitted jointly, strongly correlated with w0, so do not vary them independently). A history passes only if it matches one full row within its errors, not a mix of rows.

**Caution.** The central point is open. In DESI+CMB LambdaCDM+Omega_K, the two-sigma interval is [+0.0001, +0.0045], so it does not include a closed universe. A closed history relies on Planck+BAO or on the free-dark-energy rows. F04 should say this before the boxes are run.

**Not found, not done.** No joint Planck+DESI ellipse or chains were used; windows come from one-dimensional errors. No SH0ES or other direct H0 value was opened. Radiation density was not looked up.

## Corrections after review

- Ferreira and Avelino: the claim is for a field that drives both the present acceleration and the collapse. It does not cover a collapse caused by something else, such as a negative constant in the potential. Radiation is not included. The argument is an estimate with numerics, not a proof.
- The lower error of w_a in the Pantheon+ row is 0.19.
- "Radiation as measured" has no opened source here. The value used in R325 is kept.
