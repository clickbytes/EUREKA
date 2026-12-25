# R487: two remarks on thorium papers, checked again

E-442, 2026-12-25. Not blind. [Plan](PLAN.md), [check](check.py). Follows [R443](../R443/NOTES.md) and [R451](../R451/review.md).

## Verdict

1. **Both remarks hold for the latest arXiv versions. Neither could be checked against the journal text.** APS returned
   403 and Springer 503. No erratum was found, which does not show that none exists.
2. **The remarks must still be quoted as remarks on the arXiv versions**, not as errors in the published papers.
3. **"Neither sign nor size of the quark-mass sensitivity of 229Th is established" still holds.** Printed estimates
   mostly lie at 10^4 to 10^5, but none is a controlled calculation or a measurement.

Searched R440 to R479 by keyword and paper id: only these two remarks allege a sign, coefficient or misprint fault in a
thorium sensitivity paper. This was a keyword search, not a full reading.

## Remarks

| # | paper, place | what we said | verdict now |
|---|---|---|---|
| 1 | Flambaum, Wiringa, arXiv:0807.4943v2 (PRC 79, 034302), eqs. (2), (6), (7) | the sign conflicts with the paper's own inputs | confirmed in arXiv v1 and v2; not corrected in any later paper opened; journal and erratum: could not be checked |
| 2 | Flambaum, Mansour, arXiv:2508.07266v4 (JHEP 11 (2025) 086), eqs. (30), (35) | the Lambda and m_q coefficients sum to 6.4, not 1; do not use -7 K_alpha | confirmed in arXiv v4 (v1 has the same numbers, as eq. (21) for (30)); journal text and erratum: could not be checked |

### 1. Sign in 0807.4943

Printed (v2): eq. (1) w = E_b + E_so = 7.6 eV; "E_so ~ 1.22 V_ls ~ -1.04 MeV" with V_ls = -0.85 MeV; "E_b ~ -E_so ~ 1 MeV";
eq. (2) dw/w = (E_so/w)(dE_so/E_so - dE_b/E_b) "= 1.3 x 10^5 (...)"; coefficients -0.22 and -1.45; eq. (6)
"dw = 1.2 (dX_q/X_q) MeV"; eq. (7) "dw/w = 1.5 x 10^5 dX_q/X_q".

Algebra: E_so/w = -1.04 MeV / 7.6 eV = -1.37 x 10^5, not +1.3 x 10^5. Then
dw = E_so(-0.22) + E_b(-1.45) = +0.23 - 1.51 = **-1.28 MeV** per dX_q/X_q. With the printed inputs,
K_q = -1.7 x 10^5 (-1.5 x 10^5 at 8.36 eV). The printed size 1.5 x 10^5 matches to rounding.

Could the slip be in the input instead? The paper's E_so < 0 agrees with its V_ls < 0 and with the asymptotic Nilsson
values (<l.s> difference, excited minus ground, = +2). So the fault is most simply in the output sign (an absolute value
taken in eq. (2)). This is our reading, not an author statement.

It does not show that the true K_q is negative: it shows what this model gives. The 2006 estimate by one of the authors
(Walecka model, bulk coefficient +0.11 instead of -1.45) comes out positive with the same E_so sign. So the two models,
read consistently, disagree in sign. The 2009 text compares them by size only.

Later text opened: the review arXiv:0805.0462 (Flambaum, Dzuba), eqs. (16), (17), also prints a positive value
(10^5 (0.1 d alpha/alpha + dX_q/X_q), about +1 MeV). We read it as carrying the same or an earlier rough estimate; it
does not show a derivation.

### 2. Coefficients in 2508.07266

Printed (v4): eq. (30) dE_S/E_S = 7.9 dLambda/Lambda - 1.5 dm_q/m_q, with dm_s/m_s = dm_q/m_q; eq. (35)
dw/w = K_alpha (d alpha/alpha - 7 dLambda/Lambda + 1.5 dm_q/m_q).

Algebra: 12 x eq. (12) - 6 x eq. (13) reproduces 7.9 and -1.5. At fixed alpha the only scales are Lambda and the quark
masses, so an energy needs coefficients summing to 1; these sum to 6.4 (mass-difference term, 3 x 10^-4, aside). Eq. (35)
follows from (30) with E_C proportional to alpha Lambda, and its coefficients sum to -5.4 K_alpha. The same cause shows
in eq. (14), d ln r0 = -3.5 dLambda + 0.3 dm_q: a length needs a sum of -1, this gives -3.2. The paper states that it
omits the vector-meson and Delta terms (footnote 2) as not clearly improving accuracy. So this is a truncation that
breaks dimensional consistency, not a typing error.

## Published values (newest first)

K_q is for X_q = m_q/Lambda, u and d, unless stated. "Quoted" means no new calculation.

| source, version opened | K_q (quark mass) | K_alpha | method |
|---|---|---|---|
| Kirk et al., 2611.21807v1, 2026 | none | not reliably determined in their model (R443; not reread) | shape expansion beyond quadratic |
| Minkov, Palffy, 2609.18696v1, 2026 | none | 10^3 to 10^4 (Coulomb difference about +170 keV) | Skyrme HFBCS with octupole |
| 2608.08133, 2026 | about 10^4, quoted; no sign discussion | about 10^4, quoted | cites earlier work |
| Lu, Zhao, Zhou, review 2606.26600v2, 2026 | 10^4 to 10^5, quoted; sign not given | enhanced, order estimate | K_q about dV_N/w |
| Derevianko et al., colloquium 2606.11048v2, 2026 | none; cancellation estimate 10^4 to 10^5 "of alpha or strong-sector parameters" | quotes +5900(2300) and about 10^4 | quoted; "not a single exact value" |
| Clock with feedback loop, 2606.04997v2, 2026 | "precise values ... can currently not be calculated"; plot bands 10^4, 10^5 | same | convention, no calculation |
| 2602.16804v1, 2026 | size 10^5 "naive expectation" (also 10^4 shown) | says likely an order smaller | cancellation estimate |
| Beeks et al., Nat. Commun. 16, 9147 (2025), **published text** (Europe PMC) | none | **+5900(2300)** | measured quadrupole moments, prolate spheroid |
| Flambaum, Mansour, 2508.07266v4, 2025 | +1.5 K_alpha = +0.89 x 10^4 (includes strange tied to u,d); see remark 2 | 0.59(23) x 10^4 | hadron-mass derivatives of light nuclei |
| Fadeev, Berengut, Flambaum, 2112.13195, 2022 (R443, R451; not reread) | -1.19 x 10^4 (13%) | -0.82 x 10^4 | 1.45 (K_alpha - 1), constant density |
| von der Wense, Seiferle, review 2009.13633, 2020 | +0.5 x 10^5; strange -5 x 10^5 (rescaled, quoted) | 2 x 10^5 | the 2006 Walecka estimate at 8 eV |
| Flambaum, Wiringa, 0807.4943v2, 2009 | printed +1.5 x 10^5 at 7.6 eV; inputs give -1.7 x 10^5 (remark 1) | argues for enhancement | light-nucleus coefficients, spin-orbit split |
| Flambaum, physics/0604188v3, 2006 | +10^5 at 3.5 eV; strange -10^6 | 4 x 10^5 | Walecka model |

R443 lists further entries (Hayes, Friar and others; Caputo et al.; He and Ren through citations); not reopened here.

The newer alpha value is positive. Under the assumption K_q = 1.45 (K_alpha - 1) it would give +8.6 x 10^3; no paper
opened prints that.

## Limits

- **Opened:** arXiv PDFs as text: 0807.4943 v1, v2; 2508.07266 v1, v4; physics/0604188v3; 0805.0462; the sources in the
  table marked with a version. Beeks as published (full-text XML, value passage only). Crossref, INSPIRE (including the
  list of papers citing 0807.4943) and OSTI records.
- **Not opened:** PRC 79, 034302 and JHEP 11 (2025) 086 journal texts (403, 503); any erratum page at either publisher;
  most of the papers citing 0807.4943. No author was contacted.
- Most sources in the table were searched for the relevant passages, not read through. Web search was short, so a 2025 or
  2026 value may be missing.
- 2508.07266v4 is dated five days after the journal date in Crossref; that it equals the journal text is likely but not
  verified.
