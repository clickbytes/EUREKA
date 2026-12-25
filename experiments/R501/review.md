# R501: review of the STO text on nucleosynthesis

2026-12-25. Reviewed: STO branch `research/n12-helium`, commit 2eb842911e, against R498 "After review" at EUREKA 1b8363be73. Same reviewer as R500 part A. No new physics claim.

## Verdict

**The main statement holds: a frozen 1 % is disfavoured, not excluded.** Three sentences of the N12 note are too strong or incomplete. Fix them before merging.

## Marginal cases, recomputed

Own network ([R500 check](../R500/check.py), standard value rescaled as there). Its time-temperature relation follows from a(T) at conserved entropy of the changing-mass plasma, so the dm_e/dt term is included. Frozen 1 %; pulls; D/H with NACRE II (PRIMAT).

| c, C | Q slope | case | He LBT | He PDG | D/H | reads as |
|---|---|---|---|---|---|---|
| 0, 0.92 | 1.71 | K_D 0.75 | -1.15 | -0.24 | -1.19 (-3.95) | passes, as windows |
| 0, 0.92 | 1.71 | K_D 1.2 | -0.19 | +0.18 | -1.79 (-5.30) | passes, as windows |
| 0, 0.92 | 1.87 | K_D 0.75 | -2.95 | -1.03 | -1.31 (-4.21) | fails LBT, as windows |
| 0, 0.92 | 1.87 | K_D 1.2 | -1.98 | -0.60 | -1.91 (-5.55) | LBT marginal; window +1.18 to +1.23 |
| 0, 1.16 | 1.71 | K_D 0.9 | -1.52 | -0.40 | -1.67 (-5.03) | passes, as windows |
| 0, 0.92 | 1.71 | CH | -4.63 | -1.77 | +0.75 (+0.43) | passes PDG |
| 0, 1.16 | 1.71 | CH | -6.12 | **-2.42** | +0.86 (+0.67) | **fails PDG** |
| 2/7, 0.68 | 1.71 | CH | -3.45 | -1.25 | +0.94 (+0.85) | passes PDG |
| 2/7, 0.68 | 1.71 | K_D 1.2 | +0.85 | +0.64 | -1.55 (-4.76) | passes LBT |
| 2/7, 0.68 | 1.87 | K_D 1.2 | -0.85 | -0.11 | -1.66 (-5.00) | passes LBT |

Yp agrees with the stored runs to about 0.0002 where compared. **The windows hold at these points.**

## MUST

**M1. "a fit needs ... between about -0.2 and +1.5" leaves out the rate set.** With the PRIMAT deuterium rates there is no LBT window for c = 0, and only narrow ones for c = 2/7 (-0.15 to +0.26; +0.19 to +0.22). The quoted range exists with NACRE II only. For c = 0 it is +0.36 to +1.32: the lower end -0.2 belongs to c = 2/7.

**M2. "where no opened paper puts it" is false.** R499 table 1 has Coc et al. (astro-ph/0610733) with u and d quarks alone at +0.08 to -0.20, inside the range for c = 2/7. Burns et al. give a positive value that was not read off. R498 "After review" verdict 3 ("No opened paper reports K_D between 0 and +4.6") has the same fault.

**M3. "With the PDG value one of the three sets fits" is too strong.** At the upper mass edge for c = 0 (C = 1.16) none fits (table above; R498 windows agree). R498 states "at C = 0.92"; the STO note dropped it.

Corrected wording (replaces the text from "With the helium value of arXiv:2601.22238" to "for wide ranges of the inputs."):

> With the helium value of arXiv:2601.22238 (0.2458 ± 0.0013) none of the three published sets of nuclear responses tried fits. Scanning the deuteron binding response d ln B_D/d ln m_q alone, a fit needs the NACRE II deuterium rates (with the PRIMAT rates there is none for c = 0 and only a narrow one for c = 2/7), a neutron-proton mass response mostly below the lowest published central value, and a deuteron response of about +0.4 to +1.3 for c = 0 (+0.7 to +1.1 at the upper mass edge) or -0.2 to +1.5 for c = 2/7. The main published estimates lie outside; one older one without the strange quark reaches the lower end for c = 2/7, and one positive value was not read off. With the Particle Data Group value (0.245 ± 0.003) one of the three sets fits, for a low neutron-proton input, except at the upper mass edge for c = 0. A frozen 0.5 % fits all three helium values for some computed inputs, over wide ranges with the older averages.

## SHOULD

- **0.5 %:** "fits for wide ranges" is too broad for LBT helium: with PRIMAT the window is about -1 to +0.4, and of the three sets mostly only CH fits. The wording above covers it.
- **STO-CORR-06, statement (2):** "turns on the response of the deuteron" also turns on the helium value, the neutron-proton input and the deuterium rate set. Add them.
- **STO-CORR-06, assumptions:** name the two rate sets and the neutron-proton inputs, and say that 1.71 is the dispersive 1.87 minus its error.
- **what-would-refute.md:** "It needs two things to decide" omits the deuterium rates. Say: "It needs at least three: ... , a second helium measurement ... , and agreement between the deuterium reaction-rate sets."
- **c = 2/7:** "1 % in ln(v/Λ_QCD)" is 1.29 % in v at fixed Planck mass. Say so once.

## Holds

- "A network was run in EUREKA, not here; it replaces the linear estimate for helium."
- "Disfavoured by helium and deuterium but not excluded, for c = 0 and for c = 2/7."
- With LBT helium none of the three sets fits.
- "Narrower for c = 0 and at the upper mass edge."
- "The published deuteron responses differ in sign, so nucleosynthesis cannot decide this row until that response is known."
- The table row in what-would-refute.md.
- STO-CORR-06: the rest of the statement; the source commit exists and contains the four linked files; "a few per cent" agreement with the separate network.

## Not checked

The full window tables; the 0.5 % runs; EMPRESS; the STO tests and links. Coc's figure was taken from R499, not reopened.
