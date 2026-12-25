# R490: how much of the matter may the ultralight field be?

E-445 · 2026-12-25 · [Plan](PLAN.md), [check](check.py) (ends `PASS R490`). Not blind. Worker notes, not reviewed. No new physics claim and no novelty claim. The plan's fail test does not trigger: the papers cover these masses (at 10⁻³⁰ and 10⁻²⁹ eV).

## Verdict

**The 3 % is out of date. For a field that also shifts the electron mass the limit is about 0.85 % of all matter (95 %), so δv = 1 % needs C ≥ about 1.0 at the lower edge and 1.2 at the upper, not 0.25.**

- Every data set below excludes C = 0.25 with δv = 1 %. At C = 0.25 the largest frozen δv is 0.26 % to 0.20 %.
- The hope that the coupling relaxes the limit (Fung et al.) is not borne out at the size needed. With Planck alone the limit loosens by about 20 %; with BAO it stays near 1 % of cold dark matter. A factor of about 4 would be needed.
- The strongest uncoupled analyses (with DESI DR1 full shape) reach 0.27 to 0.33 % of matter, which would mean C ≥ 2.6 to 3.9. They do not include the electron-mass shift, so they are not adopted as the limit here.

## Adopted limit and least C (δv = 1 %, frozen)

| m [eV] | Ω_φ/Ω_m at C = 0.25 | x max | Ω_φ max today | least C | largest δv at C = 0.25 |
|---|---|---|---|---|---|
| 7.4×10⁻³⁰ | 3.35 % | 0.86 % | 0.0027 | 0.97 | 0.26 % |
| 10⁻²⁹ | 3.42 % | 0.85 % | 0.0027 | 1.01 | 0.25 % |
| 2×10⁻²⁹ | 3.65 % | 0.85 % | 0.0027 | 1.08 | 0.23 % |
| 3×10⁻²⁹ | 3.84 % | 0.85 % | 0.0027 | 1.13 | 0.22 % |
| 5.08×10⁻²⁹ | 4.15 % | 0.85 % | 0.0027 | 1.23 | 0.20 % |

Source: Baryakhtar, Simon, Weiner (arXiv:2405.10358), Planck 2018 + SDSS BAO, electron-coupled scalar. Values above 10⁻²⁹ eV hold the 10⁻²⁹ value (extrapolation; the uncoupled limits are flat to within 50 % up to 10⁻²⁸ eV). Programs: `x_limit(m, name)` in the check.

## What the papers give

F = share relative to cold dark matter or all dark matter; x = share of all matter. Ω_a h² is as printed.

| paper, data | 1e-30 | 1e-29 | read from | prior, detection | electron coupling |
|---|---|---|---|---|---|
| Baryakhtar et al. 2024, Planck 2018 + SDSS BAO | F_cdm < 1.12 % | < 1.01 % | text | F flat on 0 to 0.3; none | yes, m_e free |
| same, Planck 2018 alone (1e-30 only) | F_cdm < 1.52 % (1.27 % without coupling) | not given | text | same | yes / no |
| Rogers et al. 2023, Planck 2018 | Ω_a h² < 0.00145 | < 0.00136 | Table 2 | Ω_a h² flat; none at these masses | no |
| same, + BOSS | < 0.00099 | < 0.00097 | Table 2 | same | no |
| Laguë et al. 2022, Planck 2015 + BOSS | < 0.002 | < 0.002 | Table 3 | Ω_a flat; none | no |
| Verdiani et al. 2026, Planck + DESI DR1 full shape | < 0.00044 (0.31 %) | < 0.00038 (0.27 %) | Table I | wide flat; preference only near 1e-26 | no |
| same, + ACT | < 0.00045 (0.32 %) | < 0.00047 (0.33 %) | Table I | same | no |
| Liu et al. 2025, Planck + DESI DR2 BAO | F_dm about 0.72 % | about 0.71 % | Fig. 2, by eye | F flat; none | no |
| Ghosh et al. 2025, Planck + BAO + SPT-3G, uncoupled | F_dm about 0.62 % | about 0.63 % | Fig. 9, by eye | log F flat (pulls limits down) | no |
| same, quadratic m_e coupling | about 0.51 % | about 0.54 % | Fig. 9, by eye | coupling also marginalised | yes, amplitude free |
| Hložek et al. 2018, Planck 2015 | Ω_a h² < 0.004 (0.003 with isocurvature) | < 0.003 | Table 3 | flat Ω_a h²; none | no |

No value at 5×10⁻²⁹ eV is tabulated anywhere opened; the grids are by decade.

## Conversion

1. Matter density ω_m = Ω_m h² = 0.315 × 0.674² = 0.1431 (includes baryons and the field).
2. x = Ω_a h²/ω_m. A share F of cold dark matter or dark matter: x = F × 0.120/ω_m. Verdiani's f is already a share of all matter (their c means cold dark matter plus baryons).
3. Today Ω_φ = x Ω_m.
4. The field's share at C = 0.25, u frozen = 0.01, is integrated in the check (H₀ = 67.4, Ω_r = 9.1×10⁻⁵). It agrees with R454 within 2 %. Ω_φ ∝ δv/C, so least C = 0.25 × (share at 0.25)/x max.
5. The closed form x = ξ²δv/(3C) with ξ = 1.51 to 1.55 gives 3.0 to 3.2 % at C = 0.25. The integration gives 3.35 to 4.15 %, more at high mass because the onset is near equality. The integrated values are used, so the least C is higher than the closed form gives (0.90 to 0.94).

## Coupling, initial conditions

- Fung et al. (arXiv:2102.11257): "x ≲ (2.2 − 3.0)% for ma ∼ 10⁻³⁰ − 10⁻²⁹ eV at 95% C.L [91, 92], this bound could be relaxed in the axi-Higgs model due to the presence of δv > 0", and a full analysis with both "is required before more precise statements can be made".
- That analysis now exists. Baryakhtar et al. vary m_e and the scalar together. Their Planck + SDSS posterior is m_e,i/m_e,0 = 1.0081 ± 0.0076 (assignment of the three printed values to data sets read from the legend order), so a 1 % shift is inside it. The share limit quoted is marginalised over m_e, not conditioned on exactly 1 %.
- Ghosh et al. find that the coupling tightens the limit at low mass. Their thermal mass is neglected in the fits.
- All analyses take a misaligned field at rest and adiabatic perturbations. Hložek 2018 finds that adding isocurvature leaves the limits at these masses unchanged within rounding. An isocurvature spectrum for a quadratically coupled field was not treated here.

## Opened

arXiv 2102.11257, 2104.07802, 2301.08361, 2405.10358, 2511.14532, 2511.18917, 2607.11876: tables, text or figures as listed. 1708.05681: Table 3. 1410.2896: abstract only (overall Ω_a/Ω_d ≤ 0.05, Ω_a h² ≤ 0.006; no per-mass value taken). 2503.14454 (ACT DR6 extensions): axion section starts at 10⁻²⁸ eV. 2606.06410 (CMB lensing, 2026): only 10⁻²⁶ eV and above; its mild preference near 10⁻²⁴·⁵ eV does not concern these masses. 2003.09655: a forecast, not used.

## Limits

- One search pass; other 2024 to 2026 analyses may exist. Several of the newest are preprints. Journal status was not checked.
- Figure readings are good to about 15 %.
- No paper uses this field's exact model. The baryon-induced mass (R454 correction) is in none of them; at C ≥ 1 with a Higgs-portal coupling it is large (envelope 0.59 of the clock bound at C = 1), and the free-field densities above then need recomputing. The least-C values are free-field values.
- α is fixed here; the quark-mass and Λ_QCD changes of this field are in none of the fits.
- "1 %" means the frozen value. If it is meant at z = 1100, the field at the upper mass must start higher and the least C rises further.
- Planck PR4 and ACT DR6 or SPT-3G D1 combined with a coupled scalar at these masses: not found.

## After review (coordinator, 2026-12-25)

[R495](../R495/review.md) confirmed the readings and the conversion. One correction, replacing the headline and the sentence "No paper uses this field's exact model":

The 95 % limit is about 0.85 % of all matter with Planck and SDSS, 1.3 % with Planck alone, and about 1 to 2 % of cold dark matter in the authors' own summary (arXiv:2502.04432, a quadratic coupling to the electron or photon alone; no paper moves all masses). A frozen 1 % needs C of at least about 1.0 with Planck and SDSS and at least 0.5 to 0.7 on the loosest reading. C = 0.25 is excluded in every case. If 1 % is meant at z = 1100, the least C at the upper mass is about 1.7.
