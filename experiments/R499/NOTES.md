# R499: how the inputs of nucleosynthesis respond to v

E-454, 2026-12-25. [Plan](PLAN.md), [check](check.py) (`python3 experiments/R499/check.py`, ends `PASS R499`). Follows [R491](../R491/NOTES.md). Not blind; reviewed in [R500](../R500/review-data.md). No new physics claim, no novelty claim. A literature table and linear arithmetic; no network was run here.

Notation: u = ln(v/Lambda_QCD), Yukawas fixed, alpha fixed. c = d ln Lambda_QCD / du at fixed Planck mass. K = d ln B / d ln m_q at fixed Lambda_QCD.

## After review (R500, 2026-12-25)

This section is in force where it differs from the text below.

- **Verdict 1 is qualified.** The five printed helium slopes are negative, but two independent codes (R498, R500) give a positive slope for a deuteron response near +4.6. The printed totals of Meyer and Meissner and of Burns et al. are reproduced if the reverse rate of n + p → d + γ keeps the standard binding energy. This is a probable cause inferred from printed numbers; their codes were not seen.
- The conversion of Meyer and Meissner's totals to a fixed strong scale (−1.8 and −15) goes the wrong way for the deuteron part and is unreliable; their raw values are closer.
- Berengut et al. 2013: the omission of the neutron-proton and electron-mass terms from their totals was confirmed by the review.

## Verdict

1. **Helium: every group agrees in sign.** d ln Yp / du is negative in all five sets, from -1.6 to -4.5. The magnitude is uncertain by a factor of about three.
2. **Deuterium: the groups disagree in sign.** From about -15 to +16 per unit u. The plan's fail condition is met. No average; D/H gives no group-independent constraint.
3. The cause is mainly the deuteron binding energy. K_D is -0.9 to -4 in chiral effective theory and potential models and about +4.6 in the lattice-based fit of Meyer and Meissner (and positive in the meson-exchange model of Burns et al.).
4. **c = 2/7 adds a small gravity term**: +0.21 to d ln Yp / du and +0.54 to d ln(D/H) / du. It is far smaller than the spread between groups.
5. c = 2/7 is what one-loop c, b, t thresholds give (Lambda_QCD proportional to v^(2/9), and (2/9)/(1 - 2/9) = 2/7). The two-loop value v^(0.25) used by Burns and by Meyer and Meissner would be c = 1/3.

## Table 1: inputs (per unit ln v at fixed Lambda_QCD)

| Input | Value | Source | Note |
|---|---|---|---|
| Q = mn - mp: quark-mass part; electromagnetic part (MeV) | 2.52(17)(24); -1.00(07)(14); total 1.51(16)(23) | BMW lattice 1406.4088, table | their ratio QCD/QED = -2.49(23)(29), with the measured total: 2.16 |
| same | 1.87(16); -0.58(16) | Gasser, Leutwyler, Rusetsky 2021, as quoted in 2403.09325 eq. 2.2 (not opened) | dispersive |
| same | 2.05; -0.76 | Gasser and Leutwyler 1982, as quoted by Coc, Dent, Feng | |
| same | 2.493; -1.2 | Burns et al. | uses the current quark mass difference directly |
| d ln Q / d ln v | 1.45, 1.59, 1.67, 1.93 | from the rows above | electromagnetic part fixed |
| G_F | -2 | all | from v |
| neutron lifetime | -4.88 (Dent), -4.8(1.5) (Berengut 2013), -4.8 (Coc) | | Meyer and Meissner and Burns recompute the phase space numerically |
| K_D (deuteron) | -4 (r/2, r from -10 to -6, so -5 to -3) | Dent, Stern, Wetterich 0705.0696 | effective theory |
| | -2.8 +/- 1.2 (earlier effective theory); -0.86 +0.45/-0.50 | Berengut et al. 1301.1738, eqs. 4.1, 4.2 | chiral effective theory |
| | -2.6 +/- 0.9 | Bedaque, Luu, Platter 1012.3840, eq. 1.1 converted | effective theory with lattice input |
| | -1.39 (AV18+UIX); -0.84 (AV14) | Flambaum, Wiringa 0709.0077 | potential models; Feng cites this paper |
| | **+4.6** (+5.8 per ln v with their Lambda running) | Meyer, Meissner 2403.09325, eq. 3.8 | cubic fit to heavy-pion lattice data, forced through the physical point |
| | positive (binding grows with v) | Burns et al. 2402.08626, fig. 2 | meson-exchange model; not read off numerically |
| | -17, strange quark included (u, d alone: +0.08 to -0.20) | Coc et al. astro-ph/0610733 | meson masses; all Yukawas; -13 with Lambda ~ v^(2/9) |
| np singlet (virtual) level, K | +11.4 (AV18); +2.3 +/- 1.9 for the scattering length (Berengut 2013) | | |
| dineutron | bound if pion mass falls about 15 % (Flambaum, Wiringa); judged unlikely to matter (Dent sec. 4.4) | | irrelevant at percent shifts; lattice status disputed |
| diproton | **no treatment found** in the opened papers | | |
| K(t), K(3He), K(4He) | -1.44, -1.55, -1.08 (FW); -2.1f, -2.3f, -0.94f (Dent, f of order 1, unknown); 3He -0.94 +/- 0.75, 4He -0.55 +/- 0.42 (Berengut 2013) | | models only |
| 8Be, mass 5 | K(5He) -1.24, K(8Be) -1.35 (FW); 8Be decay Q value: prefactor of unknown sign (Dent) | | |
| resonances in t(d,n), 3He(d,p) | K(5He*) -1.44 or -3.19; K(5Li*) -1.54 or -3.35 | Berengut, Flambaum, Dmitriev 0907.2288 | Feng runs three cases |

Lattice two-nucleon status: Bulava et al. 2505.05547 (2025/2026) find **no** bound deuteron or dineutron at heavy pion mass, against earlier NPLQCD results. The data set behind the positive K_D includes NPLQCD results (their refs. 34, 35). Which data points fix the sign was not checked.

## Table 2: totals printed or read, and what each holds fixed

| Paper | d ln Yp / d ln v | d ln(D/H) / d ln v | Held fixed; Lambda_QCD | How obtained |
|---|---|---|---|---|
| Dent et al. 2007 | -4.5 (-5.2 to -3.8 over r) | +16 (12 to 20) | Lambda, G_N fixed; strange quark omitted; f = 1 | our product of their tables; equals the sum of their table 5 |
| Coc et al. 2007 | no fixed-Yukawa v slope printed | same | Yukawas, v, Lambda, alpha tied (R = 36, S = 160) | inputs only used |
| Berengut, Flambaum, Dmitriev 2010 | not tabulated ("low sensitivity") | not tabulated | Lambda fixed; quark mass only, no lifetime | not used |
| Bedaque et al. 2011 | not printed; bound -1 % to +0.7 % on the quark mass | not useful (baryon density) | mu/md fixed | not used |
| Berengut et al. 2013 | -4.0 +/- 0.3 | +1.9 +/- 3.4 | Lambda fixed | printed, eq. 7.7 |
| Feng et al. 2026 | -2.9 | +14 (resonance cases 1, 2); +9 (case 3) | no Lambda running mentioned | read from fig. 4 (about 10 %) |
| Burns et al. 2024 | -2.6 (R491, fig. 3) | -2.0 (+/- 0.3, fig. 4) | Planck fixed; Lambda ~ v^0.25 | read from figures |
| Meyer, Meissner 2024 | -1.20 | -11.17 | Planck fixed; Lambda ~ v^0.25; PRIMAT rates | printed, eq. 6.1 |

Berengut 2013's table VII has no rows for Q or m_e, and eq. 7.7 adds only the lifetime to the binding terms. Adding Dent's two entries would give Yp -2.25 and D/H +3.1. This is our observation, not checked with the authors; the printed values are used below.

## Translation

**c = 0** (Lambda_QCD and Planck mass fixed): d ln v = du. The slopes at fixed Lambda apply directly. Burns and Meyer and Meissner include running, so they are converted back.

**The gravity term.** In units of Lambda_QCD, H/Lambda is proportional to sqrt(g*) (T/Lambda)^2 (Lambda/M_Planck). If d ln Lambda = c du at fixed M_Planck, then at a given nuclear temperature d ln H = c du. That is d ln(G_N Lambda^2) = 2c du: the same as Delta N_eff = 3.5 per unit u for c = 2/7. So

d ln Y / du = A_Y + 2c (d ln Y / d ln G_N), with d ln Yp / d ln G_N = 0.36 and d ln(D/H) / d ln G_N = 0.94 (Dent table 1),

where A_Y is the slope at fixed Lambda. Per unit ln v in this case, multiply by 7/9.

**Conversion for running codes.** P = A (1 - a) + 2a (d ln Y / d ln G_N), with a = 0.25. This assumes their code rescales every strong-interaction quantity with Lambda. It does not (for example the electromagnetic part of Q is held fixed), so the converted values carry an extra error, roughly the difference between raw and converted.

| Group | Yp, c = 0 | D/H, c = 0 | Yp, c = 2/7 | D/H, c = 2/7 |
|---|---|---|---|---|
| Dent | -4.5 (-5.2 to -3.8) | +16 (12 to 20) | -4.3 (-5.0 to -3.6) | +17 (13 to 21) |
| Berengut 2013 | -4.0 +/- 0.3 | +1.9 +/- 3.4 | -3.8 +/- 0.3 | +2.4 +/- 3.4 |
| Feng | -2.9 +/- 0.3 | +14 (case 3: +9) | -2.7 +/- 0.3 | +15 (case 3: +9.5) |
| Burns | -3.7 (raw -2.6) | -3.3 (raw -2.0) | -3.5 (raw -2.4) | -2.8 (raw -1.5) |
| Meyer, Meissner | -1.8 (raw -1.2) | -15 (raw -11) | -1.6 (raw -1.0) | -15 (raw -11) |

"Raw" means the printed slope used as if it were the fixed-Lambda slope. Errors shown are only those a paper gives or a figure-reading estimate; none includes nuclear rate errors. The d ln Y / d ln G_N values have no printed error.

## What dominates, what is unknown

- **Helium.** Lifetime (G_F, phase space): about -3.5. Q at fixed lifetime: about +2.5. m_e: -0.7. Deuteron binding: -2.7 (K_D = -4), about -0.6 (-0.86), about +3 (+4.6). The first three are well known; K_D sets the spread.
- **Deuterium.** K_D times -2.8 (Dent), plus the n + p -> d + gamma rate with the virtual level, plus A = 3 binding and resonances. Almost all of it is uncertain.
- **Unknown:** the sign of K_D; the strange quark (usually dropped, though v moves its mass too, and Coc et al. find it the largest term); how the reaction matrix elements depend on quark masses; A = 3, 4 binding beyond models; resonance positions.

## What was opened

arXiv PDFs converted to text; passages found by search and the listed equations, tables and figures, not whole papers: 2609.18168v2 (methods, table I, figs. 1 to 4), 2402.08626v2 (sec. II, figs. 3, 4, appendix A), 2403.09325v3 (secs. 2 to 6, table 1), 0705.0696v2 (secs. 3, 4, tables 1 to 5), astro-ph/0610733 (sec. II, III), 0907.2288 (sec. II, III, table I), 1012.3840v2 (sec. I, II), 1301.1738v2 (secs. IV to VII), 0709.0077 (sec. IV, table V), 1406.4088v2 (results table), 2505.05547v2 (title page; result from a search summary). Web search summaries for finding papers.

## Limits

- Linear response at the present values; several responses are strongly nonlinear (Meyer and Meissner, Feng).
- Baryon-to-photon ratio held at its standard value; D/H depends on it as about -1.6.
- Lithium not treated. alpha fixed. Neutrino and Planck-scale sectors untouched.
- Feng's and Burns's numbers are read from figures.
- The dispersive and 1982 values of Q were taken from citing papers.
- The gravity term covers expansion rate only; it assumes entropy and particle content are unchanged.

**Added 2026-12-25, after a literature survey.** Meyer and Meissner corrected their paper: erratum JHEP01(2025)033. Their review arXiv:2503.15162 (section III, eq. 1) says the effect concerns d + γ → n + p and its dependence on the deuteron binding. So the cause inferred in R500 agrees with the authors' own correction, which came first. The erratum itself could not be opened; the printed totals −1.20 and −11.17 used here are from before it. No erratum of Burns et al. (arXiv:2402.08626) was found; their text does not mention the reverse rate. R502 to R505 plan the comparison.
