# R611: a frozen shift of the Higgs value raises the Hubble constant by at most 1.7 km/s/Mpc in the cases that have a ceiling

E-567, 2026-12-27, revised the same day after review. [Plan](PLAN.md) · [slopes](SLOPES.md) ([script](slopes_check.py), [run](SLOPES-RUN.md)) · [ceiling script](check.py) (`.venv/bin/python -B experiments/R611/check.py`, standard library, ends `PASS R611`) · [run](RUN-001.md) · [review](review.md): five required changes, all made; [what changed](#corrections-after-review). Inputs: [R507](../R507/NOTES.md), [R509](../R509/NOTES.md), re-derived in [R609](../R609/NOTES.md) and cross-checked in [R610](../R610/NOTES.md). **Not blind**: the coordinator had told the owner "about one of the missing five to six" before the plan. No fit, no network run, no novelty claim.

**Words.** The *Hubble tension* is the disagreement between two ways of measuring today's expansion rate H0: a local one (73.17 ± 0.86 km/s/Mpc, SH0ES) and one inferred from the microwave background with galaxy distances in the standard model (68.17 ± 0.28, DESI DR2 with the microwave background). The *gap* is their difference, 5.00 ± 0.90. A heavier electron at recombination raises the inferred value. A *shift of v* is a change of the Higgs value with the strong scale, the fine-structure constant and the Yukawa couplings fixed; it moves the electron mass by the same fraction and the quark masses too. *Frozen* means: present at nucleosynthesis and not larger at recombination. For the quadratic field it is the value after electron-positron annihilation; during nucleosynthesis the shift is larger than that (R486).

## Verdict

1. **With the 2026 helium value (LBT) and the central lattice response, the largest allowed constant shift is 1.00 %.** This is the largest entry over two power countings, two rate sets and whichever of the four neutron-proton inputs allows most. The cuts are 1.96 errors on helium and on deuterium separately, not a joint likelihood. With the largest published slope from a fit with DESI data, H0 rises by at most **1.70 km/s/Mpc**, from 68.17 to 69.87. That is 34 % of the SH0ES gap; 25 % at the median published slope; 21 % at the slope derived here for a fixed galaxy distance scale.
2. **Outside those conditions the scan gives no ceiling.** Within one error of the lattice response, the KSW power counting reaches the scan edge at 1.20 % even with LBT helium. With the older helium average (PDG), three of the sixteen central entries reach the edge, taking whichever input allows most. At the edge the rise is 1.2 to 2.1 km/s/Mpc; how much further the limit lies is not known.
3. **No shift inside the scan reaches the whole SH0ES gap.** The whole gap needs 2.90 % at the largest published slope with DESI (2.65 % at the largest published slope of all, 3.94 % at the median). That is more than twice the scan edge. No run exists there. This is a statement about the scan, not an exclusion.
4. **The plan's third fail condition is not met at the central response with LBT helium** (34 % is below one half; half would need 1.46 %). It cannot be evaluated for the three PDG entries or for KSW within one error of the response. "A small part" is therefore shown for one stated case only.
5. **For the quadratic field of STO N12**: with LBT helium a frozen 1 % fails at the central response; with PDG helium one threshold case passes (R509). The shift at recombination is at most the frozen one for a positive coupling (ratio 0.58 to 0.96 in the cases run), so below a frozen 1 % the rise of H0 is below 1.70 km/s/Mpc. At a frozen 0.5 %, which fits for some inputs, it is 0.30 to 0.81.
6. **The share depends on which local value is used; the rise in km/s/Mpc does not.** 1.70 is 34 % of the gap to SH0ES, 32 % of the gap to H0DN (73.50 ± 0.81) and 77 % of the gap to CCHP (70.39 ± 1.94). After the largest rise SH0ES is still 3.7 standard errors away with unchanged errors (5.5 before).

## The chain

ΔH0 = H0_base · [(1 + f·d_max)^s − 1].

| Symbol | Meaning | Value | From |
|---|---|---|---|
| d_max | largest allowed constant shift of v; helium and deuterium each within 1.96 errors | 0.68 to 1.00 % with LBT helium, central response, over "any" input; no ceiling below 1.20 % for KSW within one response error, and for three PDG entries | [R509](../R509/NOTES.md), table "Constant shift", baryon density following the electron mass; [R507](../R507/NOTES.md), "Response errors" |
| f | shift at recombination divided by the frozen shift | 1 for a constant shift; at most 1 for the quadratic field with a positive coupling | R509 (from R496); review |
| s | d ln H0 / d ln m_e along the direction the data allow | 1.50 (Ω_m and H0·r_d fixed, derived in check.py); 1.83 (median of 13 published flat fits); 2.48 (largest published fit with DESI; its baseline is from another paper; 1.98 without such rows); 2.71 (largest of all, before DESI) | [SLOPES.md](SLOPES.md); check.py |
| H0_base | fit without a shift | 68.17 ± 0.28 km/s/Mpc | arXiv:2503.14738, table V |

| Shift | s = 1.50 | s = 1.83 | s = 2.48 |
|---|---|---|---|
| 0.68 % (smallest LBT ceiling: Weinberg, NACRE II) | 0.70 km/s/Mpc | 0.85 | 1.16 |
| 1.00 % (largest LBT ceiling: KSW, PRIMAT) | 1.03 | 1.25 | 1.70 |
| 1.20 % (scan edge, not a ceiling) | 1.23 | 1.50 | 2.05 |

The slope 3.18 that leaves the microwave background alone unchanged is not used: galaxy distances do not allow that direction in flat space. With it the 1.00 % entry would read 2.19 km/s/Mpc.

**The lowest slope.** The sound horizon at the drag epoch obeys d ln r_d = −(1 − γ) d ln m_e − γ d ln ω_m with γ = 0.249 (computed). Galaxy distances fix Ω_m and H0·r_d, and ω_m = Ω_m h², so d ln h / d ln m_e = (1 − γ)/(1 − 2γ) = 1.50. Two published curved fits lie slightly below it (1.40, 1.48).

## What the earlier steps contribute

- [R609](../R609/NOTES.md): a second worker, told not to look at the first conversion, got K_D = −1.74 ± 0.30 and −0.77 ± 0.58, K_as = −3.24 ± 0.50 and −7.06 ± 1.25 (Weinberg, KSW). R506 has −1.72 ± 0.30, −0.76 ± 0.57, −3.20 ± 0.49, −6.96 ± 1.23. The largest difference is 0.08 of an R506 error. A referee recomputed all four.
- [R610](../R610/NOTES.md): at the neutron-proton input 2.05 MeV a helium estimate without a network gives d ln Y_p / d ln v = −1.67 + 0.60 K_D, and a published sensitivity table gives −1.80 + 0.68 K_D. The network of R507 corresponds to −1.76 + 0.70 K_D. For deuterium only the signs and the order of magnitude agree, as the plan expected.

## What the fits themselves ask for

Published fits with DESI DR2 in flat space prefer a shift of 0.56 to 1.74 % with errors of 0.5 to 0.7, and reach H0 of 69.1 to 70.5 ([SLOPES.md](SLOPES.md), table). A heavier electron alone does not close the SH0ES gap in those fits either. The 1.00 % ceiling lies inside the range they prefer.

## Limits

- Every condition of R507 and R509 is inherited: one lattice analysis with two power countings that are not averaged, one lattice spacing for its new ensembles, four neutron-proton inputs, two rate sets, per-observable cuts, a scan that stops at ±1.20 %, the exponent of the singlet scattering length in the n + p rate (it moves the KSW edge to 1.01).
- Helium: two values were used. The EMPRESS value, which is lower, was not evaluated; a lower helium value favours a positive shift and would raise d_max.
- The ceiling is a product of two things measured separately. No fit of a frozen shift of v to the microwave background and galaxy distances was run. A shift of v also moves the quark masses and the helium fraction at recombination; the referee's estimate of the largest such effect is 0.1 to 0.2 km/s/Mpc, not computed here.
- A slope read from posterior means stands in for the regression of H0 on the shift. The 95 % edge of the shift paired with the largest slope is generous; it is not a 95 % limit on H0.
- Rows of SLOPES.md with a shift below 0.5 % were left out of the slopes. That cut was chosen after the plan.
- "Frozen" and a positive coupling are premises. For a negative coupling the field grows, and a field that is not there at nucleosynthesis is not covered.
- Whether this use of the lattice result is already in print was searched on 25 December ([R508](../R508/search.md)) and again on 27 December (session 79); neither search found it. A search shows presence, not absence.

## Corrections after review

The first version of this note is in commit e68dea3. The [review](review.md) required five changes.

1. "Every scanned case has a ceiling" was wrong. It held at the central lattice response only. Within one response error KSW has no ceiling with LBT helium. Verdicts 1, 2 and 4 now say so.
2. The lower end "5 %" paired an intersection over the four neutron-proton inputs with a slope of 1.0. The input is one unknown number, so the ceiling is the largest entry over inputs. The range 5 to 34 % is withdrawn; the ceiling is one number per slope.
3. The slope for a fixed galaxy distance scale is 1.50, not 1.0. With Ω_m fixed, ω_m moves with h², and r_d must be solved together with h. check.py now derives it; the referee's own quadrature gave 1.50.
4. "A frozen 1 % fails" needed its condition: LBT helium. With PDG helium one case passes. The factor 0.96 was a sampled value, not a limit; the limit is 1.
5. With H0DN the shares fall by 6 %, not by a tenth.

Also added from the review: the dependence on the local value (verdict 6), the definition of "frozen", the EMPRESS limit, the cut on small shifts, and the size of correlated effects at recombination.

## After the review of the paper (2026-12-27)

Added by the coordinator. A second referee read [P190](../../papers/P190/paper.pdf) and required six changes ([report](review-paper.md)). All were made in the paper before it was committed. Three of them change what this note says above.

1. **The ceiling has a third condition: the neutron-proton input.** The four inputs are 1.71, 1.87, 2.05 and 2.49 MeV for the quark-mass part of the neutron-proton mass difference. Every "any input" entry with LBT helium is set by the lowest, 1.71 MeV, which is the value 1.87 less its error 0.16. Per input, the upper edges in per cent (Weinberg PRIMAT, Weinberg NACRE II, KSW PRIMAT, KSW NACRE II) are 0.70, 0.68, 1.00, 0.97 at 1.71; 0.59, 0.57, 0.79, 0.77 at 1.87; 0.50, 0.49, 0.64, 0.62 at 2.05; 0.37, 0.36, 0.43, 0.42 at 2.49 (the referee's re-analysis of R509/results.json). At 2.05 MeV the ceiling would be 0.64 % and 1.09 km/s/Mpc. An input below 1.71 MeV was not run and would allow more. So the headline reads: **with LBT helium, the central lattice response and an input not below 1.71 MeV**, at most 1.00 % and, at slopes up to 2.48, at most 1.70 km/s/Mpc.
2. **The whole gap needs 2.90 to 4.83 %** at the three slopes carried (2.48, 1.83, 1.50), and 2.65 % at the largest slope ever published, 2.71. "2.65 to 3.94 %" left out the lowest slope. A scan that settles it should reach 5 %.
3. **Curved fits.** The eight fits with free curvature give 1.48 to 2.07 against the flat baseline; 1.40 is one of them with a curved baseline. The slope 1.50 assumes flat space and is not a lower bound.

Also added: only the KSW counting loses its ceiling within one response error (Weinberg keeps 0.76 and 0.74 %), and with PDG helium Weinberg with PRIMAT keeps 0.93 %. With the error on H0 of fits that leave the electron mass free (0.69 to 0.86) the distance left to the local value is 3.0 to 2.7 standard errors, against 3.7 with unchanged errors. The scan used the first lattice conversion (R506); R609 and R610 check it and do not enter the table. check.py gained five checks for these statements and now also runs slopes_check.py ([RUN-001.md](RUN-001.md), third run).
