# R611 part 1 and 2: slopes d ln H0 / d ln m_e

2026-12-27. [Plan](PLAN.md), [script](slopes_check.py), [run record](SLOPES-RUN.md). Not blind. No fit, no Boltzmann code, no novelty claim. delta = fractional excess of m_e at recombination, constant through recombination.

## Verdict

1. **Slope (i), CMB direction, flat LambdaCDM: 3.18** (3.19 with a 0.06 eV neutrino counted as matter). Control: published 3.23 (arXiv:2007.03381, eq. 8). Difference 1.5 %, inside the plan's 20 %.
2. **Slope (ii), BAO direction: +1.** d ln r_d / d ln m_e = -1.000 under the same scaling, so keeping H0 r_d fixed (with Omega_m fixed) gives h ∝ m_e.
3. **Empirical slopes, flat LambdaCDM** (13 rows): 1.53 to 2.71, median 1.83. The rows with DESI data are 1.53 to 2.48; 2.71 is the one SDSS BAO row.
4. **Empirical slopes, free curvature** (8 usable rows): 1.48 to 2.07 against the flat LambdaCDM baseline, median 1.79. The same-background baseline (LambdaCDM + curvature) exists for only one usable row: 1.40.
5. All flat and curved ratios differ by at most a factor 1.84, so the plan's "factor of three" failure condition is not met. The published slopes are all between (ii) = 1 and (i) = 3.2.
6. A slope of 3.2 is **not** the right number for CMB + BAO in flat LambdaCDM. It applies to the CMB alone.

## Derivation

Baseline: omega_m = 0.1424, h = 0.6736, z* = 1089.9, omega_r = 4.18e-5, omega_b = 0.02237, z_d = 1059.9 (round Planck-like inputs, typed in, not fitted).

1. Atomic energies scale as m_e and T0 is fixed, so recombination happens at a* ∝ 1/m_e (and a_d ∝ 1/m_e).
2. Baryon loading R(a) = 3 omega_b a / (4 omega_gamma) is unchanged at fixed x = a/a* if omega_b ∝ m_e.
3. a^2 H ∝ sqrt(omega_m a* x + omega_r) is unchanged at fixed x if omega_m ∝ m_e.
4. Then r_s = ∫ c_s da / (a^2 H) ∝ a* ∝ 1/m_e, and the same for r_d and the equality scale. With sigma_T ∝ m_e^-2 the damping length also scales as a* (2007.03381, eqs. 6, 7, 10).
5. The acoustic angle stays fixed only if D_M(z*) ∝ 1/m_e. In flat LambdaCDM, h is the one remaining unknown:
   D_M = (c/100) ∫0^z* dz / sqrt(omega_r(1+z)^4 + omega_m(1+z)^3 + h^2 - omega_m - omega_r).
6. Solving this numerically with omega_m ∝ m_e and 1+z* ∝ m_e gives **d ln h / d ln m_e = 3.183** (3.183 at a 1 % shift, 3.184 at 2 %).
7. Along this direction d ln Omega_m / d ln m_e = 1 - 2 × 3.18 = **-5.37** (2407.16845, eq. 2.10, prints -5.46).
8. BAO measure D_M(z)/r_d and c/(H(z) r_d). At low z these fix Omega_m and h r_d. With r_d ∝ 1/m_e (computed: -1.0000), **h ∝ m_e**.
9. **Why (i) and (ii) cannot both hold in flat LambdaCDM.** (i) needs h ∝ m_e^3.2 and hence Omega_m ∝ m_e^-5.4, while BAO needs an unchanged Omega_m and h ∝ m_e; flat LambdaCDM has only h left to set both the low-redshift distances and D_M(z*). Free curvature adds a second handle on D_M(z*), so h and Omega_m can follow BAO: the script finds omega_k change per unit delta of -0.139 at h slope 1 and -0.107 at slope 1.5 (2007.03381, eq. 12, prints -0.125 at 1.5).

Caveat on step 8: holding Omega_m fixed with h ∝ m_e means omega_m ∝ m_e^2, not m_e. Then d ln r_d / d ln m_e = -1.25, not -1. So (ii) = 1 is the statement "r_d scales as under the CMB scaling"; the two scalings are not exactly compatible, which is the content of step 9.

Negative control: with omega_b and omega_m held fixed in the distance integral, the slope is 5.24 and the 20 % control rejects it.

## Published rows

delta in per cent; H0 in km/s/Mpc; asymmetric errors averaged. F = flat LambdaCDM, K = free curvature, W = w0wa. "Slope" = ln(H0/H0_base) / ln(1+delta), H0_base = flat LambdaCDM without a varying m_e. "Width" = sqrt(sigma_H^2 - sigma_base^2) / (H0 sigma_delta): the degeneracy slope implied by the growth of the error bar (our Gaussian estimate, using a same-named baseline; not a published number). † = baseline taken from a different paper.

| Source, data | Set | delta | H0 | H0_base | Slope | Width |
|---|---|---|---|---|---|---|
| Hart & Chluba 1912.03986 table 1; Planck 2018 + BAO (pre-DESI) | F | 0.78 ± 0.67 | 69.1 ± 1.2 | 67.66 ± 0.42 † (Planck 1807.06209 table 2) | 2.71 | 2.43 |
| Schöneberg & Vacher 2407.16845 table 1; P18 + DESI DR1 | F | 1.21 ± 0.63 | 70.03 ± 1.06 | 67.97 ± 0.38 † (DESI 2404.03002 table 3) | 2.48 | 2.24 |
| same | K | 2.52 ± 1.85 | 70.94 ± 1.23 | 67.97 † (with curvature: 68.51 ± 0.52, slope 1.40) | 1.72 | 0.89 |
| ACT 2503.14454 eq. 19; P-ACT-LB (DESI DR1) | F | 0.96 ± 0.60 | 69.8 ± 1.1 | 68.22 ± 0.36 † (2503.14452 eq. 40) | 2.40 | 2.48 |
| ACT 2503.14454 eq. 20; P-ACT-LB | K | 2.2 ± 1.6 | 71.0 ± 1.7 | same † | 1.84 | 1.46 |
| SPT-3G 2506.20707 tables VIII, VI; SPT + DESI DR2 | K | 1.5 ± 1.1 | 70.1 ± 1.2 | 68.21 ± 0.31 | 1.84 | 1.50 |
| same; CMB-SPA + DESI DR2 | K | 1.9 ± 1.0 | 70.8 ± 1.1 | 68.10 ± 0.24 | 2.07 | 1.52 |
| Toda & Seto 2508.09025 table II; ACT + DESI DR2 + SN | F | 1.74 ± 0.65 | 70.50 ± 0.86 | 68.36 ± 0.29 | 1.79 | 1.77 |
| same; P-ACT + DESI DR2 + SN | F | 0.78 ± 0.47 | 69.41 ± 0.68 | 68.35 ± 0.27 | 1.98 | 1.91 |
| Smith et al. 2510.21931 table III; CMB-A + DESI DR2 + Pantheon+ | F | 1.07 ± 0.50 | 69.62 ± 0.69 | 68.30 ± 0.28 | 1.80 | 1.81 |
| same; CMB-A + SDSS + Pantheon+ | F | 0.63 ± 0.57 | 68.61 ± 0.98 | 67.63 ± 0.39 | 2.29 | 2.30 |
| same; CMB-A + DESI DR2 | F | 1.16 ± 0.49 | 69.85 ± 0.69 | 68.39 ± 0.29 | 1.83 | 1.83 |
| World cup II 2607.13283 tables XI, XII; CMB + DESI DR2 + SN | F | 0.56 ± 0.48 | 69.10 ± 0.70 | 68.39 ± 0.28 | 1.85 | 1.93 |
| same, tables XI, XIII | K | 0.08 ± 0.72 | 68.66 ± 0.81 | 68.39 (with curvature: 68.56 ± 0.31) | not usable | 1.54 |
| same, tables XI, XIV | W | 0.08 ± 0.72 | 67.59 ± 0.84 | with w0wa: 67.53 ± 0.60 | not usable | - |
| Cheng et al. 2612.25042 tables 2, 4; CMB + DESI (mass sum free) | F | 1.19 ± 0.70 | 69.82 ± 0.80 | 68.57 ± 0.30 | 1.53 | 1.52 |
| same; CMB + DESI + SN | F | 1.08 ± 0.73 | 69.53 ± 0.79 | 68.40 ± 0.30 | 1.53 | 1.44 |
| same; SPA + DESI | F | 1.17 ± 0.58 | 69.84 ± 0.75 | 68.41 ± 0.27 | 1.78 | 1.73 |
| same; SPA + DESI + SN | F | 1.08 ± 0.57 | 69.58 ± 0.70 | 68.29 ± 0.26 | 1.74 | 1.64 |
| same, table 6; CMB + DESI | K | 1.8 ± 1.45 | 70.4 ± 1.35 | 68.57 | 1.48 | 1.29 |
| same; CMB + DESI + SN | K | 0.5 ± 1.25 | 69.0 ± 1.2 | 68.40 | 1.75 | 1.35 |
| same; SPA + DESI | K | 2.0 ± 1.4 | 70.6 ± 1.35 | 68.41 | 1.59 | 1.34 |
| same; SPA + DESI + SN | K | 0.64 ± 1.15 | 69.2 ± 1.1 | 68.29 | 2.07 | 1.34 |

Rows with |delta| < 0.5 % are marked not usable: the ratio is noise there.

Printed degeneracy directions: CMB alone h ∝ m_e^3.23 (2007.03381 eq. 8; 2407.16845 eq. 2.9) or 3.18 (2607.13283, sec. II); CMB + BAO + SN with curvature Delta h = 1.5 Delta m_e (2007.03381 eq. 12); CMB with DESI, delta ≃ (1/2) Delta H0/H0, a slope of 2 (2508.09025 eq. 9, read off their figure 1). No printed correlation coefficient between m_e and H0 was found by text search.

Not used for a slope: 2007.03381 table I prints H0 = 68.7 ± 1.2 (flat) and 72.3 +2.7/-2.8 (curved) against 67.7 ± 0.4, but no m_e value was found in the Letter. ACT P-ACT-LBS (flat 0.63 ± 0.56, 69.1 ± 1.0; curved 0.4 ± 1.3, 68.9 ± 1.4) and SPT+ACT + DESI with curvature (1.6 ± 1.1, 70.5 ± 1.2): no LambdaCDM baseline found. World cup II "no ACT" (1.05 ± 0.61): matching H0 not identified.

## Local H0 values and baseline, for defining the gap

| Paper | Local value it compares with |
|---|---|
| 2503.14454 (sec. 2.4) | SH0ES 73.17 ± 0.86; also CCHP 70.39 ± 1.94 |
| 2506.20707 | SH0ES 73.17 ± 0.86 |
| 2612.25042 | Local Distance Network (H0DN) 73.50 ± 0.81 |
| 2510.21931; 2607.13283 (via an M_B prior) | SH0ES 73.04 ± 1.04 |
| 2007.03381 | 74.1 ± 1.3 (without SNe Ia) |
| 1912.03986 | R19 74.03 ± 1.42 |

The local values used in 2407.16845 (its ref. 58) and 2508.09025 were not read.

**Baseline CMB + BAO, flat LambdaCDM, DESI DR2:** H0 = 68.17 ± 0.28 (DESI 2503.14738, table V and eq. 21; its CMB is Planck primary with CamSpec at high l, plus Planck + ACT lensing). With supernovae and ACT/SPT: 68.39 ± 0.28 (2607.13283 table XII).

## What was opened

PDFs from arxiv.org converted to text. Read means the passages and tables found by search, not whole papers, except 2007.03381 (read in full). Opened: 2007.03381, 1912.03986 (abstract, tables 1 and 2), 2407.16845v3 (sec. 2, table 1), 2503.14454 (secs. 2.4, 5.2), 2503.14452 (eq. 40), 2506.20707 (tables VI, VIII, sec. VII D 5), 2508.09025 (eq. 9, table II), 2510.21931 (data section, table III), 2607.13283 (tables XI to XV, data section), 2612.25042 (tables 2, 4, 6, data section), 2503.14738, 2404.03002 (table 3), 1807.06209 (table 2). 1912.03986 was not found to state the 3.2 itself; the control value rests on 2007.03381.

## Limits

- The derivation is leading-order scaling. It ignores the non-equilibrium rates in recombination, the helium fraction, neutrino masses (except one check), and low-l effects.
- A ratio of posterior means from two separate fits is not a likelihood degeneracy. Part of each H0 difference comes from whatever moves H0 when delta is zero. With delta of order its own error, a single ratio is very uncertain (roughly ± 0.5 or more); no error is quoted for it.
- The rows share data and are not independent. They were not combined.
- Baselines marked † come from other papers, whose likelihood choices may differ.
- Cheng et al. free the neutrino mass sum in both the baseline and the extended fits.
- All of this is for a constant shift. It says nothing about a rolling field, and no nucleosynthesis bound is used here.

## After review (2026-12-27)

Added by the coordinator. [Review](review.md). This section is in force where it differs from the text above.

- **Slope (ii) is 1.50, not 1.** Step 8 holds Ω_m and h·r_d fixed. Then ω_m = Ω_m h² moves with h, and r_d must be solved together with h: d ln r_d = −(1 − γ) d ln m_e − γ d ln ω_m with γ = 0.249, so d ln h / d ln m_e = (1 − γ)/(1 − 2γ) = 1.50 ([check.py](check.py); the referee's own quadrature gave 1.50, and 1.30 with ω_b held fixed). The value 1 needs ω_m ∝ m_e, which contradicts a fixed Ω_m. Verdict 5's "all between (ii) and (i)" then fails for two curved rows (1.40 and 1.48).
- The referee recomputed slope (i) as 3.183 and re-opened eleven rows of the table; all matched.
- Rows with a shift below 0.5 % were left out of the slopes. That cut is not in the plan; fail condition 2 was judged with it.
- Including the one row with a baseline of the same curved model, the largest ratio between slopes is 2.71/1.40 = 1.94, not 1.84. It is still below the plan's factor of three.
- The largest slope with DESI data, 2.48, uses a baseline from another paper. Without such rows the largest is 1.98.
- The "width" column goes down to 0.89 for curved fits, not 1.3.
