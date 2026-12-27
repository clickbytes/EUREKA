# P190 referee report (2026-12-27)

Referee did not write P190. Read: `paper.tex`, `final-equations.tex`, `registry.json`, `README.md`, the PDF text (6 pages), and the R611, R609, R610, R509, R507 notes. Ran `R611/check.py`, `R609/check.py`, `R610/check.py` (all PASS). Own quadratures and a per-input re-analysis of the stored R509 runs are in the session scratchpad, `review-e/`. No network run, no fit, no web access.

The arithmetic is right. The problems are in conditions left out, in one range, and in two attributions.

## MUST

**M1. Abstract: the sentence on where no ceiling exists is too broad.** Within one response error only KSW reaches the edge; Weinberg keeps a ceiling (0.76 / 0.74 %). With PDG helium, Weinberg/PRIMAT keeps one (0.93 %). Replace "Within one error of the lattice response, or with the older helium average, the scan ends before a limit is reached." with:

> Within one error of the lattice response one of its two power countings (KSW) has no limit inside the scan, and with the older helium average three of the four cases have none.

**M2. The ceiling has a third condition that is never stated: the lowest neutron-proton input.** The four inputs are 1.71, 1.87, 2.05 and 2.49 MeV; the paper lists none of them. I recomputed the upper edges per input from `R509/results.json` (LBT, moving density):

| Input (MeV) | W PRIMAT | W NACRE II | KSW PRIMAT | KSW NACRE II |
|---|---|---|---|---|
| 1.71 | 0.70 | 0.68 | **1.00** | 0.97 |
| 1.87 | 0.59 | 0.57 | 0.79 | 0.77 |
| 2.05 | 0.50 | 0.49 | 0.64 | 0.62 |
| 2.49 | 0.37 | 0.36 | 0.43 | 0.42 |

Every Table 1 LBT entry is set by 1.71, which R498 defines as "1.87 - 0.16", the smallest central value used minus 0.16. A smaller input would allow a larger shift. Eq. (6) quotes slopes at 2.05, not at the input that sets the ceiling.

- A04: replace "four neutron-proton inputs" with "four values of the quark-mass part of the neutron-proton mass difference (1.71, 1.87, 2.05 and 2.49 MeV)".
- A04, add: "Deuterium is D/H = (2.513 +/- 0.028) x 10^-5."
- Section 2: replace "The neutron-proton input is one unknown number, so the ceiling is the largest entry over the four inputs." with: "The neutron-proton input is one unknown number, so each entry is the largest shift that any of the four inputs allows. All LBT entries are set by the lowest, 1.71 MeV (the value 1.87 less 0.16); at 2.05 MeV they would be 0.49 to 0.64 per cent, and a value below 1.71 MeV would raise them."
- F06 (sheet and registry domain), add: "neutron-proton input not below 1.71 MeV".

**M3. "At most 1.70" omits the slope condition.** 1.70 holds for s <= 2.48. The paper itself prints 2.71 -> 1.86.

- Abstract: replace "the Hubble constant rises by at most $1.70\kms$, from $68.17$ to $69.87$." with "with the largest slope published for a fit with DESI data the Hubble constant rises by at most $1.70\kms$, from $68.17$ to $69.87$."
- Result panel: replace "$d_{\max}=1.00\,\%$ and $\Delta H_0\le1.70\kms$: $34\,\%$ of the gap to the local value of [5], $25\,\%$ at the median slope, $21\,\%$ at the derived slope." with "$d_{\max}=1.00\,\%$. At the largest published slope with DESI data, $2.48$, $\Delta H_0\le1.70\kms$, which is $34\,\%$ of the gap to the local value of [5]; at the median slope it is $25\,\%$ and at the derived slope $21\,\%$."

**M4. The shift needed for the whole gap is given as 2.65 to 3.94 %, but one of the three carried slopes needs 4.83 %.** For s = 1.50, (73.17/68.17)^(1/1.5) - 1 = 4.83 % (`check.py` prints it).

- Eq. (8): replace the right side with "$2.90\,\%\ (s=2.48),\quad 3.94\,\%\ (s=1.83),\quad 4.83\,\%\ (s=1.50)$", and add after it "(2.65 % at the largest published slope of all, 2.71)".
- F07 sheet: "needs d = 2.90 to 4.83 % at the three slopes (2.65 % at 2.71); never run".
- F07 registry: "the whole gap needs d = (73.17/68.17)^(1/s) - 1 = 2.90 to 4.83 per cent for s from 2.48 to 1.50 (2.65 at 2.71), which was never run".
- Open questions: "A scan to $+4\,\%$" -> "A scan to $+5\,\%$".
- Sheet status: "a scan to about $4\,\%$" -> "a scan to about $5\,\%$".

**M5. "Eight fits with free curvature give 1.40 to 2.07" is wrong.** The eight usable curved rows give 1.48 to 2.07 against the flat baseline. 1.40 is one of those rows recomputed with a curved baseline.

- Section 1: "Eight fits with free curvature give $1.48$ to $2.07$ against the flat baseline; the one with a curved baseline of its own gives $1.40$. Flat space is assumed here, so $1.50$ is not a lower bound on the slope."
- Sheet: "$1.48$ to $2.07$ with free curvature ($1.40$ with a curved baseline)."

**M6. The sources of the fit numbers are cited wrongly.** "[5--9]" includes [9], a nucleosynthesis sensitivity table, and omits [11], which supplies 8 rows including the lower end 1.53. arXiv 2607.13283 supplies the lower ends d = 0.56 % and H0 = 69.1 in Section 4 and is not in the references.

- Section 1: "[5--9]" -> "[5--8,11,12]".
- Section 4: "[8,11]" -> "[8,11,12]".
- References, add: "[12] arXiv 2607.13283, tables XI--XIII."

## SHOULD

1. **f is never defined in the body and f <= 1 is only asserted there.** Replace "the factor $f$ between the shift in the first minutes and at recombination" with "the factor $f$, the shift at recombination divided by the shift left after the first minutes". After A02 add: "For the quadratic field with positive coupling $f\le1$ because the oscillation can only lose amplitude as the Universe expands (Section 5); for other models it is an assumption."
2. **"3.7 standard errors" reads too strongly.** Fits with a free electron mass have H0 errors of about 0.69 to 0.86 (Smith, Toda). With those, the same distance of 3.30 is 3.0 to 2.7 standard errors. Add: "In fits that leave the electron mass free the error on $H_0$ is $0.7$ to $0.9$; with such an error the remaining distance would be about $3$ standard errors. This illustrates the size of the effect and is not a fit."
3. **Strong scale and strange quark.** Add to A01: "Holding the strong scale fixed is a choice: if instead the strong coupling is fixed at high energy, a shift of $v$ also moves the strong scale through the heavy quark thresholds, and that case is not covered. The lattice response holds the strange-quark mass fixed, while a shift of $v$ moves it."
4. **Which inputs the scan used.** Eqs. (5) and (6) are checks; the scan used the R506 values. Add before "The scan (A04) then gives": "The scan was run with the first conversion (R506); Eqs. (5) and (6) check it and do not enter Table 1."
5. **Dynamical dark energy is not mentioned.** `SLOPES.md` has a w0wa row from 2607.13283 with d = 0.08 +/- 0.72 % and H0 = 67.6. Add to "What the fits ask for": "When dark energy is allowed to change in time, one published fit prefers almost no shift ($0.08\pm0.72\,\%$) [12]."
6. **Section 5, "So below a frozen 1 %" does not follow** from the sentence before it, which says one PDG case passes at 1 %. Replace with: "With LBT helium the frozen shift is therefore below $1\,\%$, and since $f\le1$ the rise is below $1.70\kms$ at slopes up to $2.48$."
7. **"No shift inside the scan reaches the local value"** is true of 73.17 and 73.50; for 70.39 +/- 1.94 the rise at 1.00 % ends within one error. Write "the SH0ES value $73.17$" (abstract).
8. **Table 1 mixes two density treatments.** Under the table add: "The last column is at fixed density; letting the density follow the electron mass widens edges slightly, so those entries are not smaller than shown."
9. **Registry parents.** F06 lists F04 and F05, which do not enter the ceiling, and 1.70 and 1.25 do not come from F03. Use `["F01", "F03", "A03", "A04", "A05"]`. F01 domain: "s between 1.50 and 2.48" -> "s = 1.50, 1.83, 2.48 (2.71 quoted)".
10. **Last page validity ranges.** F01 to F05 carry little. Add one line each: F01 "d_max <= 1.20 % (scan), s = 1.50 to 2.48"; F02/F03 "flat LambdaCDM, y = 3.21, omega_b proportional to m_e"; F04 "physical pion mass, strong scale and strange mass fixed"; F05 "small shifts, input 2.05 MeV".

### Missing physics a cosmologist would ask about

| # | Point | In the paper? | Sentence to add |
|---|---|---|---|
| 1 | Neutron-proton input: 2.05 or 2.49 would tighten the ceiling a lot | Inputs not listed | M2 |
| 2 | Curvature (the best-known electron-mass solution) | Only as slope ratios; no shift or H0 from curved fits | "With free curvature the published ratios do not exceed 2.07, so a given shift raises H0 by no more than at 2.48; curved fits prefer shifts of 0.5 to 2.5 per cent with errors of 1 or more [5,6,7,11], much of it above the ceiling." |
| 3 | Strong scale and strange quark | No | SHOULD 3 |
| 4 | Baseline DESI DR2 + CMB, without supernovae; dynamical dark energy | Baseline stated; the rest no | "With supernovae the baseline is 68.39 [12], which changes the gap to 4.8 and barely changes the rise." and SHOULD 5 |
| 5 | Proton mass and Y_p at recombination; per-observable cuts | Yes (open questions); proton mass not named | "The proton mass also moves, by about 0.05 per cent per per cent of v (referee's estimate)." |

### Plain language

| Sentence or term | Simpler wording |
|---|---|
| "frozen shift" (title, decision box) before A02 | At first use: "a frozen shift (one that was already there in the first minutes and did not grow afterwards)". |
| "Row N12 keeps a field with a quadratic coupling..." | "In the STO list, row N12, the one case left with a large early shift is a field whose effect on v grows with the square of the field." |
| "in its two power countings (Weinberg, KSW)" | "in two ways of organising the nuclear-force calculation, called Weinberg and KSW; they give different answers and are not averaged". |
| "two rate sets ... PRIMAT / NACRE II" | "two published tables of nuclear reaction speeds (PRIMAT and NACRE II)". |
| "at the neutron-proton input 2.05 MeV" | "taking 2.05 MeV for the part of the neutron-proton mass difference that comes from the quarks". |
| "a quadrature of the distance integral gives" | "computing the distance numerically gives". |
| "Within one response error ... no ceiling" | "If the lattice numbers are moved by their stated uncertainty, some cases still pass at the largest shift tried, 1.20 per cent, so no upper limit is found." |
| "the ceiling is the largest entry over..." and "an intersection over inputs" | "the limit is taken from whichever input is most forgiving"; "a limit that had to hold for all inputs at once". |

## Holds

- **Eq. (1).** My own quadrature: 3.181 (published 3.23).
- **Eqs. (2), (3).** Derived independently: a_d ~ 1/m_e and y = omega_m a_d/omega_r give d ln r_d = -(1-g) d ln m_e - g d ln omega_m. y = 3.211, g = 0.2492.
- **R_d** = 3 omega_b a_d/(4 omega_gamma) is unchanged for omega_b ~ m_e, since a_d ~ 1/m_e and T0 is fixed. R_d = 0.640.
- **Eq. (4).** omega_m = Omega_m h^2 and h r_d fixed give (1-g)/(1-2g) = 1.497. Correct.
- **1.50 as a "lower slope".** The paper does not call it that; `R611/NOTES.md` does, and the registry's "s between 1.50 and 2.48" suggests it. It is not a bound (curved 1.40, 1.48). It does not affect the ceiling, which uses the top slope.
- **Table 1.** All central entries match R509 "Constant shift", any input, moving density; the last column matches R507 "Response errors" (fixed density). My re-analysis reproduces the central entries.
- **Table 2 and eq. (7).** 0.70/0.85/1.16, 1.03/1.25/1.70, 1.23/1.50/2.05.
- **Eq. (5)** and the R506 values and 0.08: match R609. **Eq. (6)** and -4.9, +2.9: match R610 and R507 (-2.99 total for Weinberg).
- **Section 4.** 34, 32, 77 per cent; 2.19 at 3.18; 1.86 at 2.71; d 0.56 to 1.74, errors 0.47 to 0.73, H0 69.1 to 70.5 match the flat DESI DR2 rows.
- **Section 5.** 0.58 to 0.96; 0.30 to 0.81 at a frozen 0.5 %.
- **Fit counts.** 13 flat rows, median 1.83; DESI flat top 2.48, 1.98 without other-paper baselines.
- **Result panel.** 3.65 and 5.53 standard errors.
- **Claims of impossibility.** No sentence says the tension cannot be solved this way; "Counterexamples" says the opposite. The abstract, Result panel and F06 name LBT and the central response; the third condition is missing (M2).
- **Template.** References (page 5) precede the final page (page 6); boxed formulae, an obstruction table and checks not performed are present. Validity ranges are thin (SHOULD 10).
- **Registry.** Seven expressions match the boxed statements, with the M4 range to fix in F07.

## Earlier MUST items: fixed or not

| Item | Status |
|---|---|
| M1 ceiling only at central response | **Fixed** in Table 1, Result, Section 4 and the sheet. The abstract now overstates the opposite way (M1 here). |
| M2 lower end "5 %" | **Fixed.** Union over inputs used and the range withdrawn. |
| M3 slope 1 -> 1.50 | **Fixed.** The curved rows below 1.50 are not mentioned (M5 here). |
| M4 quadratic field, frozen 1 % | **Fixed** (LBT condition and PDG pass stated). Logic of the next sentence: SHOULD 6. |
| M5 "a tenth" | **Fixed.** 32 per cent is given. |

## Not checked

- The reaction network itself; no network run was repeated.
- Any arXiv source, including the lattice table II, the fit rows and the helium and D/H measurements. I compared with the lab's notes only.
- Reference titles and journal details.
- The referee's estimate of 0.1 to 0.2 km/s/Mpc for recombination effects.
- The figures (PNG, SVG), the atlas graph and `tools/check.py`.
