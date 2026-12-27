# R611: a frozen shift of the Higgs value can carry part of the Hubble tension, not all of it

E-567, 2026-12-27. [Plan](PLAN.md) · [slopes](SLOPES.md) ([script](slopes_check.py), [run](SLOPES-RUN.md)) · [ceiling script](check.py) (`.venv/bin/python -B experiments/R611/check.py`, standard library, ends `PASS R611`) · [run](RUN-001.md). Inputs: [R507](../R507/NOTES.md), [R509](../R509/NOTES.md), re-derived in [R609](../R609/NOTES.md) and cross-checked in [R610](../R610/NOTES.md). **Not blind**: the coordinator had told the owner "about one of the missing five to six" before the plan. No fit, no network run, no novelty claim.

**Words.** The *Hubble tension* is the disagreement between two ways of measuring today's expansion rate H0: a local one (73.17 ± 0.86 km/s/Mpc, SH0ES) and one inferred from the microwave background with galaxy distances in the standard model (68.17 ± 0.28, DESI DR2 with the microwave background). The *gap* is their difference, 5.00 ± 0.90. A heavier electron at recombination raises the inferred value. A *shift of v* is a change of the Higgs value with the strong scale, the fine-structure constant and the Yukawa couplings fixed; it moves the electron mass by the same fraction and the quark masses too. *Frozen* means present, unchanged, from the first minutes (nucleosynthesis) to recombination.

## Verdict

1. **With the 2026 helium value (LBT) every scanned case has a ceiling, and the ceiling carries 5 % to 34 % of the gap.** The allowed shift is at most 0.36 to 1.00 % (95 %, joint helium and deuterium). That raises H0 by 0.25 to 1.70 km/s/Mpc. The middle case, 0.70 % at the median published slope, gives 0.88 km/s/Mpc, 18 % of the gap.
2. **With the older helium average (PDG) and the most favourable neutron-proton input, the scan ends before a limit is reached.** Three of sixteen cases run into the scan edge at 1.20 %. At that edge the share is 16 % to 41 %. For these cases this study gives no ceiling.
3. **Nothing scanned reaches the whole gap.** The whole gap needs a shift of 2.9 % at the largest published slope and 3.9 % at the median one. That is more than twice the scan edge. No run exists there, so this is a statement about the scan, not an exclusion.
4. **The plan's third fail condition is not met where a ceiling exists** (34 % is below one half). For the three cases without a ceiling it cannot be evaluated. So "a small part" holds for the LBT helium value and is not shown for the PDG one.
5. **For the quadratic field of STO N12**, a frozen 1 % fails at the central lattice response (R507), and the shift at recombination is 0.58 to 0.96 of the frozen one (R509). The recombination shift then stays below 0.96 %, H0 rises by less than 1.63 km/s/Mpc, 33 % of the gap. At a frozen 0.5 %, which fits for some inputs, it is 0.20 to 0.81 km/s/Mpc, 4 % to 16 %.

## The chain

ΔH0 = H0_base · [(1 + f·d_max)^s − 1], share = ΔH0 / gap.

| Symbol | Meaning | Value | From |
|---|---|---|---|
| d_max | largest allowed constant shift of v, 95 %, helium and deuterium jointly | 0.36 to 1.00 % with LBT helium; 0.76 to 0.92 % with PDG helium and all four inputs; not bounded below 1.20 % in three PDG cases | [R509](../R509/NOTES.md), table "Constant shift", baryon density following the electron mass |
| f | shift at recombination divided by the frozen shift | 1 for a constant shift; 0.58 to 0.96 for the quadratic field | R509 (from R496) |
| s | d ln H0 / d ln m_e along the direction the data allow | 1.0 (galaxy distance scale fixed, derived); 1.83 (median of 13 published flat fits); 2.48 (largest published fit with DESI) | [SLOPES.md](SLOPES.md) |
| H0_base | fit without a shift | 68.17 ± 0.28 km/s/Mpc | arXiv:2503.14738, table V |
| gap | local minus base | 5.00 ± 0.90 km/s/Mpc | SH0ES 73.17 ± 0.86 as used in arXiv:2503.14454 and 2506.20707 |

| Shift | s = 1.0 | s = 1.83 | s = 2.48 |
|---|---|---|---|
| 0.36 % | 0.25 km/s/Mpc, 5 % | 0.45, 9 % | 0.61, 12 % |
| 0.43 % | 0.29, 6 % | 0.54, 11 % | 0.73, 15 % |
| 0.70 % | 0.48, 10 % | 0.88, 18 % | 1.19, 24 % |
| 1.00 % | 0.68, 14 % | 1.25, 25 % | 1.70, 34 % |
| 1.20 % (scan edge, not a ceiling) | 0.82, 16 % | 1.50, 30 % | 2.05, 41 % |

The slope 3.18 that leaves the microwave background alone unchanged is not used: galaxy distances do not allow that direction in flat space ([SLOPES.md](SLOPES.md), verdict 6). With it the top LBT entry would read 44 %.

## What the earlier steps contribute

- [R609](../R609/NOTES.md): a second worker, told not to look at the first conversion, got K_D = −1.74 ± 0.30 and −0.77 ± 0.58, K_as = −3.24 ± 0.50 and −7.06 ± 1.25 (Weinberg, KSW). R506 has −1.72 ± 0.30, −0.76 ± 0.57, −3.20 ± 0.49, −6.96 ± 1.23. The largest difference is 0.08 of an R506 error. The plan's fail condition is not met.
- [R610](../R610/NOTES.md): at the neutron-proton input 2.05 MeV a helium estimate without a network gives d ln Y_p / d ln v = −1.67 + 0.60 K_D, and a published sensitivity table gives −1.80 + 0.68 K_D. The network of R507 corresponds to −1.76 + 0.70 K_D (its totals −2.99 and −2.35 minus its K_D and K_as terms give −1.76 in both scenarios). For deuterium the published table gives −0.66 − 2.8 K_D against the network's about −1.0 − 4.1 K_D: same signs, a factor 1.5. The plan's fail conditions are not met.

## What the fits themselves ask for

Published fits with DESI DR2 in flat space prefer a shift of 0.56 to 1.74 % with errors of 0.5 to 0.7, and reach H0 of 69.1 to 70.5 ([SLOPES.md](SLOPES.md), table). So a heavier electron alone does not close the gap in those fits either. The ceiling with LBT helium (0.36 to 1.00 %) overlaps the lower part of what they prefer.

## Limits

- Every condition of R507 and R509 is inherited: one lattice analysis with two power countings that are not averaged, one lattice spacing for its new ensembles, four neutron-proton inputs, two rate sets, per-observable cuts instead of a joint likelihood, a scan that stops at ±1.20 %.
- The ceiling is a product of two things measured separately. No fit of a frozen shift of v to the microwave background and galaxy distances was run. A shift of v also moves quark masses at recombination; its effect there is taken to be the electron's alone.
- The slope from posterior means is not a likelihood. The slope relevant under a prior that caps the shift is the regression of H0 on the shift; the "width" column of SLOPES.md estimates it at 1.3 to 2.5, the same range.
- "Frozen" is a premise. A field that grows between nucleosynthesis and recombination is not covered. For a quadratic coupling the amplitude cannot grow after the field starts to move, and before that it is constant apart from the effect of matter on it (R486); a different coupling is outside this note.
- The gap uses one local measurement. With H0DN (73.50 ± 0.81) every share falls by about a tenth of itself.
- Whether this application of the lattice result is already in print was searched on 25 December ([R508](../R508/search.md)) and again on 27 December (session 79); neither search found it. A search shows presence, not absence.
