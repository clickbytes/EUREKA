# R500 part A: review of the R498 calculation

2026-12-25. Reviewer wrote none of the work under review. [Check](check.py) (`python3 experiments/R500/check.py`, about 25 s, ends `PASS R500`). Observations and wording of claims in general are part B. No new physics claim.

## Verdict

- **The calculation holds.** An independent network reproduces the constant-shift slopes, u(T) and the pulls. The code changes I read are consistent. The plan's fail test is not triggered: the tabulated 95 % shift edges change by a few per cent, far below one third.
- **The headline does not hold "for any deuteron response".** R498 scanned no K_D between 0 and +4.6. Around K_D = +0.75 to +1.25 a frozen 1 % passes the 2026 helium value and deuterium together when the neutron-proton slope is 1.71 (the dispersive 1.87 minus its 0.16) and the NACRE II rates are used. The unmodified R498 driver gives the same. It survives for K_D <= 0 (helium), for K_D of about +2 and above (deuterium), and everywhere with the PRIMAT deuterium rates.
- **The disagreement with Meyer and Meissner and with Burns et al. has a probable cause:** their totals are reproduced if the reverse rate of n + p -> d + gamma keeps the standard binding energy.

## Method and standard values

Own code: n, p, d, t, 3He, 4He; photons, e+-, instantaneously decoupled neutrinos with entropy conserved for a changing electron mass; own weak integrals (Born plus Fermi factor, normalised once to 878.4 s); Smith-Kawano-Malaney and Caughlan-Fowler rate forms typed from memory; detailed balance with changed Q values. AlterBBN was not used. No radiative, finite-mass or finite-temperature weak corrections; no change of neutrino decoupling with G_F or m_e.

| | this review | R498 (PRIMAT) |
|---|---|---|
| Yp | 0.24545 | 0.24689 (-0.6 %) |
| D/H x 1e5 | 2.63 (converged), 2.65 (check.py grid) | 2.454 (+7 %, old rate fits) |

Pulls below use the R498 standard value times my ratio to my standard run.

## Constant-shift slopes (d ln / d ln v; Yp, D/H)

| Case | review | R498 |
|---|---|---|
| Q alone (2.05) | -5.10, -2.94 | -5.08, -2.94 |
| m_e, weak | +0.48, +0.29 | +0.48, +0.30 |
| m_e, plasma | -0.08, +0.18 | -0.08, +0.26 |
| G_F | +2.93, +1.66 | +2.93, +1.63 |
| weak sum (1.87 / 2.05 / 2.49) | -1.32 / -1.77 / -2.86; -0.56 / -0.82 / -1.45 | -1.31 / -1.76 / -2.85; -0.58 / -0.84 / -1.35 |
| weak sum, lifetime held | +1.76, +1.18 | +1.76, +1.14 |
| total, K_D = -4 | -4.58, +15.3 | -4.56, +15.8 |
| total, K_D = -1.39 | -2.74, +4.8 | -2.73, +4.9 |
| total, K_D = 0 | -1.77, -0.82 | -1.76, -0.84 |
| total, K_D = +4.6 | +1.45, -19.3 | +1.45, -19.9 |
| FW / CH / LQ | -2.79, +8.5 / -2.35, +1.7 / +1.52, -21.9 | -2.77, +8.6 / -2.34, +1.7 / +1.53, -22.5 |

- **Lifetime:** consistent, no double counting. It follows from Q, m_e and G_F once (d ln tau / d ln v = -3.91, -4.81, -7.03).
- **Positive helium slope at K_D = +4.6 is right** for the stated inputs: weak -1.77 plus deuteron binding +3.22.

## Why Meyer and Meissner print -1.20 (probable cause)

PRyMordial's reverse rates use stored constants; `PRyM_init.py` has `gamma_npdg = -25.815`, the standard 2.22 MeV. A change of B_D in the forward rate alone leaves the reverse rate's exp(-Q/T) unchanged. R498 multiplies by exp(-dQ/T) and is right. With Meyer and Meissner's inputs as I read arXiv:2403.09325 (Q = 1.87, m_e, G_F, B_D +5.78 per ln v, other rates ~ Lambda^0.25):

| | reverse rate with new B_D | with old B_D | printed or implied by the paper |
|---|---|---|---|
| full: Yp, D/H | +2.8, -27 | **-1.18**, -6.8 | -1.20, -11.17 |
| n+p scaled as Lambda: Yp, D/H | +2.7, -21 | **-1.32**, **-1.0** | about -1.3, -1.0 (from their table 1) |
| Burns-like (Q = 2.49, n+p as Lambda): Yp, D/H | +1.1, -22 | **-2.87**, -1.9 | -2.6, -2.0 (read from figures) |

Limits: inference from printed numbers; their code was not seen. My n+p formula for the full case (B^2.5 a_s^2) is not their pionless expression, so D/H there is only rough. The Burns row assumes their B_D response resembles the lattice one, as Meyer and Meissner state; with old B_D it hardly matters.

## Changes in the reviewed driver

Holds:

- Q values: every reaction that carries d, t, 3He, 4He gets exp(-dQ/T) on the reverse rate, with the right signs for the reactions checked against my own list; initial equilibrium abundances use the changed binding. No double counting with PRyMordial's constants.
- m_e in weak rates (with the m_e^5 factor) and in the plasma; G_F^-4 in the weak rates and neutrino collision terms (sign right). The G_F response itself matches without any decoupling change, so that term is small.
- u(T) is applied at photon temperature, equals the frozen value after annihilation, and is larger in the past (C > 0: the trace term drives the field toward zero).

SHOULD:

- The temperature equation keeps only the T derivative of the plasma energy. For a time-dependent m_e the dm_e/dt term is missing, while a(T) uses the total entropy derivative. My runs differ from R498 by at most 0.0005 in Yp and 0.03 in D/H at C = 1.16 (constant shifts agree better). Not traced to this term; no verdict changes away from the margin.

## Time-dependent case and the jump

My own solution gives u(T)/u(frozen) = 3.18 and 1.60 (1 and 0.07 MeV, C = 0.92), 4.64 and 1.91 (C = 1.16): identical to R486. **The jump holds** for the stated model (ideal gas, uniform field, no bare mass).

Frozen 1 %, middle Q slope; Yp, D/H x 1e5 (review; R498):

| K_D | C = 0.92 | C = 1.16 |
|---|---|---|
| -1.39 | 0.23293, 2.624; 0.23277, 2.617 | 0.22881, 2.647; 0.22851, 2.644 |
| +4.6 | 0.24983, 1.803; 0.24969, 1.784 | 0.24929, 1.690; 0.24905, 1.661 |

95 % upper edges (per cent, range over the three Q slopes, C = 0.92 / 1.16):

| Case | review | R498 |
|---|---|---|
| -4, helium | .13-.20 / .10-.16 | .13-.19 / .10-.15 |
| -1.39, helium | .18-.33 / .13-.26 | .18-.32 / .13-.25 |
| 0, helium | .22-.51 / .16-.38 | .22-.50 / .16-.37 |
| +4.6, D/H NACRE II | .28-.30 / .23-.25 | .28-.29 / .23-.24 |

## MUST

**1. The gap in K_D.** Frozen 1 %, runs of the unmodified R498 driver (helium pull, D/H NACRE II pull; theory errors as in R498):

| K_D | Q slope | C = 0.92 | C = 1.16 |
|---|---|---|---|
| 0.75 | 1.71 | -1.34, -1.26 **passes** | -2.20, -1.58 |
| 1.00 | 1.71 | -0.81, -1.62 **passes** | -1.54, -2.01 |
| 1.25 | 1.71 | -0.27, -1.95 **passes** | -0.89, -2.37 |
| 1.25 | 1.87 | -2.06, -2.09 (marginal fail) | -3.34, -2.55 |
| 1.50 | 1.87 | -1.52, -2.41 | -2.69, -2.91 |

My network also passes C = 1.16 at K_D = 1.0, slope 1.71 (-1.26, -1.83), and C = 0.92 at K_D = 1.25, slope 1.87, if the B^(5/2) factor of the n+p rate is dropped. With PRIMAT deuterium rates all these fail (D/H -4 to -7). No group in R499's table gives K_D near +1; the meson-exchange and lattice values are near +4.6 and fail. So this is a hole in the statement, not a preferred model.

**2. A fair theory error does not close it.** Over K_D = -4 to +6 and Q slopes 1.87 to 2.49, the smallest "worst pull" at C = 0.92 is 1.97 with R498's errors (threshold 1.96) and 1.60 with helium theory 0.001 and D/H theory 0.15 (D/H centred between the rate sets). At C = 1.16 it is 2.75 and 2.15. With slope 1.71 it passes outright.

**3. Verdict 2 of R498** gives "6.7 to 20 standard errors" for K_D <= 0. That is the middle Q slope only; over the three slopes it is 4.7 to 27.

Corrected wording for verdict 1:

> A frozen 1 % shift fails the 2026 helium value for K_D <= 0, and fails deuterium for K_D of about +2 and above, including the published positive values (C = 0.92 to 1.16, c = 0). With the PRIMAT deuterium rates it fails for every K_D tried. With the NACRE II rates there is a narrow window near K_D = +1 where it passes or misses marginally, depending on the neutron-proton input; no calculation in R499's table puts K_D there.

## SHOULD

- **R499 and R498:** the helium slopes of Burns et al. and Meyer and Meissner should not be used to say that positive-K_D work disagrees with a positive slope until the reverse rate is checked. R499's verdict "every group agrees on the sign" probably rests on it. Say "probable cause", and ask nobody to be taken as wrong on this evidence alone.
- State in the verdict that the deuteron scan has six points and that other rate matrix elements are held fixed. Deuterium depends on them; helium hardly does.
- Verdict 4 (0.3 % at C = 0.3 passes): holds for K_D = -1.39, 0, +4.6 (pulls within 1.6).

## Not checked

c = 2/7; the lower (negative shift) edges; Aver and EMPRESS edges; lithium; the FW rate slopes against their source; the response of g_A, nucleon mass and matrix elements.

**Added 2026-12-25, after a literature survey.** Meyer and Meissner corrected their paper: erratum JHEP01(2025)033. Their review arXiv:2503.15162 (section III, eq. 1) says the effect concerns d + γ → n + p and its dependence on the deuteron binding. So the cause inferred in R500 agrees with the authors' own correction, which came first. The erratum itself could not be opened; the printed totals −1.20 and −11.17 used here are from before it. No erratum of Burns et al. (arXiv:2402.08626) was found; their text does not mention the reverse rate. R502 to R505 plan the comparison.
