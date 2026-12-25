# R491: what current data allow for v at recombination and at nucleosynthesis

E-446, 2026-12-25. [Plan](PLAN.md), [check](check.py) (`python3 experiments/R491/check.py`, ends `PASS R491`). Not blind, not reviewed. No new physics claim, no novelty claim. STO read with `git show origin/main:` only (rows L13 to L17, N4, N7, N8, N9, N12). Shifts are delta = delta m_e/m_e = delta v/v in per cent, Lambda_QCD and alpha fixed unless said.

## Verdict

1. **1 % at recombination is still allowed.** No opened result that includes BAO excludes +1 % at 95 %. The plan's fail condition is not met.
2. Three results are more than 1.96 errors from +1 %: ACT DR6 P-ACT with CMB only (-14.4 +6.0/-7.3 %, which also rejects zero at 2.4 errors; the authors read it as a fluctuation in a degenerate direction), and Planck plus supernovae alone with DES5YR (-1.6 +/- 1.0 %) or Union3 (-2.0 +/- 1.4 %) in a model with a light scalar.
3. **A positive shift is preferred only mildly**, mainly because of DESI BAO: 1 to 2.7 errors in flat LambdaCDM. The largest is 3.6 (Planck + DESI DR1 + Pantheon+, curvature free); ACT-based fits with curvature do not reproduce a detection. The sign is the one that raises H0.
4. **At nucleosynthesis the answer depends on the helium measurement and on the group.** The window -0.48 to +0.86 % is an observation-only, roughly 1 sigma range. With the 2026 LBT helium value and the helium sensitivity of Feng et al. or Burns et al., a 1 % shift is 4 to 5 errors away (1.34 %: 6 to 7); with the sensitivity of Meyer and Meissner, 1.6 (2.4); with the EMPRESS helium value it is preferred. This is our one-observable linear arithmetic, not a published bound and not a network calculation.

## Recombination (68 %, delta in %)

All rows but the last three assume one constant value through recombination (a step at z about 50, or a constant).

| Source | Data | Free besides delta and LambdaCDM | delta |
|---|---|---|---|
| ACT DR6, arXiv:2503.14454 sec. 5.2 | P-ACT (CMB only) | none | -14.4 +6.0/-7.3 |
| same | + lensing, DESI DR1 (P-ACT-LB) | none | 0.96 +/- 0.60 |
| same | + Pantheon+ (P-ACT-LBS) | none | 0.63 +/- 0.56 |
| same | P-ACT-LB; P-ACT-LBS | curvature | 2.2 +/- 1.6; 0.4 +/- 1.3 |
| Schoneberg and Vacher, 2407.16845, table 1 | Planck 18 + DESI DR1 | none; curvature; w0wa | 1.21 +/- 0.63; 2.52 +/- 1.85; 1.53 +/- 0.63 |
| same | + Pantheon+ | curvature; w0wa | 1.88 +/- 0.52; 0.72 +/- 0.84 |
| same | Planck 18 + Pantheon+, no BAO | none | -1.00 +1.09/-1.04 |
| Toda and Seto, 2508.09025 | ACT + lensing, DESI DR2, SN; same with Planck cut | none | 1.74 +/- 0.65; 0.78 +/- 0.47 |
| SPT-3G D1, 2506.20707, table VIII | SPT+Planck+ACT + DESI DR2 | curvature | 1.9 +/- 1.0 (SPT + DESI: 1.5 +/- 1.1) |
| Smith et al., 2510.21931, table III | Planck+ACT + DESI + Pantheon+ | none; CPL dark energy | 1.07 +/- 0.50; 0.68 +/- 0.70 |
| H0 world cup II, 2607.13283, table XI | CMB (with ACT, SPT) + DESI DR2 + SN | none; curvature; w0wa; no ACT | 0.56 +/- 0.48; 0.08 +/- 0.72; 0.08 +0.69/-0.75; 1.05 +/- 0.61 |
| Luu, 2111.01347 (oscillating axion, 1e-29 eV; initial value) | Planck + BAO (before DESI); + weak lensing | axion density | 0.95 +0.77/-0.87; 1.35 +0.88/-1.2 |
| Baryakhtar, Simon, Weiner, 2405.10358, fig. 17 (scalar, 1e-30 eV) | Planck 18 + SDSS; + DESI DR1 | scalar abundance | 0.81 +0.76/-0.72; 1.70 +0.73/-0.68 |
| same | + DES5YR; + Union3 (no BAO) | scalar abundance | -1.6 +/- 1.0; -2.0 +/- 1.4 |

Curvature: no analysis above finds it non-zero together with delta. Curvature or w0wa mostly widens the error or moves delta toward zero.

**Range to use.** Flat, constant shift, ACT collaboration with all data: 0.63 +/- 0.56 %, that is -0.5 to +1.7 % at 95 % (Gaussian). Allowing curvature or w0wa (world cup II): -1.4 to +1.5 %. 1 % sits inside both; so does zero.

## Constant or time-dependent shift

Almost all published limits assume a constant. Exceptions opened:
- Fung et al. 2102.11257 (axi-Higgs): works with a constant delta_rec in a linearised estimate and sets it equal to delta_BBN (about 1 %).
- Luu 2111.01347: full field evolution in a Boltzmann code, mass about 1e-29 eV; result in the table.
- Baryakhtar et al.: a scalar with its own dynamics and perturbations; limits nearly independent of mass from 1e-31 to 1e-29 eV.
- Ghosh, Boddy, Yu 2511.14532: **quadratic** coupling, oscillating field, effect on helium included; strong limits from CMB on coupling and field fraction, constant-like limits at low mass, no appreciable effect on H0. Their limits are on couplings and were not converted to delta.
- Lee and Zhou 2606.06495: free function m_e(z), not a field; with DESI DR2 it cannot fully remove the H0 tension.

So the numbers above are not limits on the shift at z = 1100 of a rolling field.

## Nucleosynthesis

| Source | Input | delta at BBN | Level | Nuclear side |
|---|---|---|---|---|
| Feng et al., 2609.18168, table II | Aver 2015 He 0.2449(40), Cooke D/H 2.527(30) | 0.19 +/- 0.67 (-0.48 to +0.86) | not stated; see below | own network; D reactions and three resonance cases; no rate errors; no QCD scale change mentioned |
| same | + Planck 2018 + BAO on baryon density | 0.10 +/- 0.27 | not stated | same |
| same | EMPRESS He 0.2370 + D + Li | 1.58 +/- 0.22 | not stated | baryon density 4 sigma from CMB |
| Burns et al., 2402.08626 | PDG He; D/H | He: -0.1 to +0.8 (2 sigma); \|delta\| about 1 overall | 2 sigma | PRyMordial; QCD scale as v^0.25; positive delta worsens D |
| Meyer and Meissner, 2403.09325 | PDG He; D/H | He: -1.4 to +2.6; D: -0.5 to -0.1 | 2 sigma | PRyMordial with PRIMAT rates; new pion-mass inputs; D range excludes 0 and +1 % |

**The confidence level.** The paper states none. Its figure 5 draws bands of width equal to the quoted error of each measurement, and the quoted window is the full extent of the overlap of the He band and the D band. So it is **the overlap of two 1 sigma observational bands: about 1 sigma, not a fitted 68 % interval, with no theory or nuclear error**. Our earlier reading as 1 sigma stands, with this wording. The 1 sigma nature of the two input errors is the usual convention, not re-opened.

**Disagreement between groups.** d ln Yp / d ln v: -2.9 (Feng, read from fig. 4), -2.6 (Burns, read from fig. 3), -1.2 (Meyer and Meissner, printed). For D/H, Feng has it rising with v and Meyer and Meissner falling. So deuterium does not give a group-independent bound.

**Newer helium** (our arithmetic; Yp standard = 0.2467, linear, helium only):

| Yp | delta, 95 %, Feng slope | Meyer slope |
|---|---|---|
| LBT 2026, 0.2458(13), 2601.22238 | -0.23 to +0.48 | -0.56 to +1.16 |
| Aver 2015, 0.2449(40) | -0.85 to +1.35 | -2.0 to +3.3 |
| EMPRESS XV, 0.2402(40), 2506.24050 v3 | -0.19 to +2.0 | -0.45 to +4.8 |

**Range to use.** Keep -0.48 to +0.86 % (Feng) labelled "about 1 sigma, observation only", and state that LBT 2026 would narrow the helium constraint to about -0.2 to +0.5 % (95 %, Feng or Burns slope) or -0.6 to +1.2 % (Meyer and Meissner). With the factors of R469 (1.13 to 1.34 times the later value) a frozen 1 % is then in clear tension on two of the three sensitivities. This needs a network calculation and review before any row is changed.

## What was opened

PDFs from arXiv, converted to text; "read" means the passages found by search, plus the listed tables and figures, not whole papers: 2503.14454v2 (sec. 5.2), 2506.20707v2 (sec. on m_e + curvature), 2508.09025v2, 2407.16845v3 (table 1), 2510.21931v2 (table III, data description), 2606.06495v1 (abstract), 2607.13283v1 (table XI, data), 2102.11257v3 (searched lines only), 2111.01347v2 (abstract, tables III, IV), 2405.10358v2 (abstract, fig. 17), 2511.14532v1 (abstract, conclusion), 2609.18168v2 (figs. 4, 5, table II, conclusion), 2402.08626v2 (results, fig. 3), 2403.09325v3 (abstract, sec. 6 excerpt, fig. 12), 2601.22238 (Yp value), 2601.22239 (standard Yp, D/H), 2506.24050v3 (abstract value). Web search summaries were used only to find papers.

## Limits

- Pulls use symmetric or one-sided Gaussian errors; posteriors were not reconstructed.
- Data combinations overlap; the rows are not independent and were not combined.
- Slopes of Feng and Burns are read from figures (about 10 %). The helium arithmetic ignores deuterium, baryon density shifts, N_eff and nuclear errors, and extrapolates linearly.
- Burns lets Lambda_QCD move with v; then u is about 0.75 delta v / v. Not corrected for.
- Curvature values themselves were not all extracted. The SPT flat m_e fit and several dark-energy variants were not looked up.
- Aver 2015, Cooke 2018, Hart and Chluba 2020 were not opened.
- The search was short (about a dozen queries); absence of a result is not proof of absence.
