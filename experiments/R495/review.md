# R495: review of R490, R491 and the revised proposals

E-450 · 2026-12-25 · [Plan](PLAN.md), [check](check.py) (`.venv/bin/python -B experiments/R495/check.py`, ends `PASS R495`). One AI reader who wrote none of the reviewed text. No git writes, no edits of reviewed files.

**Plan's fail test.** Does not trigger: the 0.85 % limit and the main numbers of R491 were read correctly. No rerun of R492 is forced; a sensitivity run is needed (A1).

Opened (PDF to text; passages and listed tables and figures, not whole papers): arXiv 2405.10358 (sec. III, IV, figs. 14, 15), 2502.04432 (sec. IV B, IV C, V, app. B1), 2607.11876 (eq. 3, table I), 2301.08361 (priors, table 2), 2511.14532 (start), 2503.14454 (sec. 5.2.1, 5.2.2), 2609.18168 (figs. 4, 5, table II, conclusion), 2601.22238, 2601.22239 (Yp), 2403.09325 (eq. 6.1).

## A. R490

### Holds

- 2405.10358: F_cdm < 1.12 % (1e-30) and < 1.01 % (1e-29), 95th percentile, Planck 2018 + SDSS BAO; F = present density over cold dark matter; flat prior on F from 0 to 0.3; adiabatic. As share of all matter 0.94 % and 0.85 %.
- The fit is neither linear nor quadratic: the early electron mass is a free constant of either sign, beside a free abundance. It applies to a quadratic coupling while the field is frozen through recombination (2502.04432, sec. IV B). The limit on F comes from gravity, so other fermion masses moving should hardly change it (our inference).
- Marginal over m_e, but in fig. 15 the 95 % contour at m_e,i/m_e,0 = 1.01 still ends near F = 0.012. Conditioning does not rescue C = 0.25.
- 2607.11876: Ω_a h² < 0.00044 / 0.00038 (0.31 / 0.27 %, share of all matter, baryons included), 95 %, uncoupled. 2301.08361: the four table 2 values are correct.
- Conversion: an independent integration in cosmic time gives shares at C = 0.25 of 3.35 % (7.4e-30), 3.42 % (1e-29), 4.14 % (5e-29), 4.15 % (5.08e-29). Least C with x_max = 0.85 to 0.86 %: 0.97 to 1.23, as R490.
- "C = 0.25 is excluded": it needs 3.35 % or more; the loosest per-mass value used here is 2.8 % (Hložek 2015 data) and the coupled ones are 0.94 to 1.7 %.

### MUST

**A1. "C ≥ about 1.0" is one data choice, and the directly relevant paper was not opened.** Baryakhtar, Simon, Weiner, arXiv:2502.04432, treats quadratic couplings to the electron and to the photon and states that over 1e-31 to 1e-29 eV the 95th percentile is F ≈ 1 to 2 %. 2405.10358 gives 1.52 % with Planck alone and the coupling. So the least C is 1.0 with Planck + SDSS, 0.66 with Planck alone, 0.50 at F = 2 %.

Corrected verdict: "For a field that also shifts the electron mass the 95 % limit on its share is about 0.85 % of all matter with Planck 2018 + SDSS BAO, 1.3 % with Planck alone, and F ≈ 1 to 2 % of cold dark matter in the authors' summary (arXiv:2502.04432). A frozen 1 % then needs C ≥ about 1.0 with Planck + SDSS and C ≥ 0.5 to 0.7 on the loosest reading. C = 0.25 is excluded in every case."

Also replace "No paper uses this field's exact model" by "2502.04432 treats a quadratic coupling to the electron or the photon alone; none moves all masses as this field does". The log-uniform prior on the field in its app. B1 tightens F, so the flat-prior value is the lenient one of the two.

### SHOULD

- **A2. The upper mass.** At 5.08e-29 eV the field is not frozen: u(z = 1100) is 0.74 of the initial value (0.99 at 1e-29). The constant-shift analyses do not cover it (2502.04432 limits its treatment to about 1e-29 eV). If 1 % is meant at z = 1100, the least C there is about 1.23 / 0.74 = 1.7. Label that row "extrapolation, frozen value only".
- "Every data set below excludes" should read "every data set in the check". The overall 1410.2896 bound (5 %, no per-mass value) would not exclude 3.4 to 4.2 %.
- "A factor of about 4 would be needed": against F = 2 % the factor is 2 to 2.5.

## B. R491

### Holds

- 2503.14454: m_e/m_e,0 = 1.0063 ± 0.0056 (68 %, P-ACT-LBS), a constant at z > 50; +1 % is 0.66 errors away. The other ACT rows are correct.
- "No opened result with BAO excludes +1 % at 95 %": the typed rows support it. One further search found nothing against it; that is not proof of absence.
- Window: Feng, Luo, Kajino, Sun, Shima, arXiv:2609.18168v2 (the text gives PRD 114, 083017), −0.48 to +0.86 %. It is the source in the theory's row L17, with the same numbers. Table II's 1.0019 ± 0.0067 is the same interval; no confidence level is stated.
- Yp = 0.2458 ± 0.0013 and standard 0.2467 are correct. The slope −2.9 matches Feng's fig. 4 and −1.20 is eq. (6.1) of 2403.09325. Helium only: −0.23 to +0.48 % (95 %), 1 % at 4.8 errors; Meyer slope 1.6.

### MUST

None.

### SHOULD

- Add 2502.04432 to the recombination part: a quadratic-coupling reading of the same fits; with DESI DR1 it reports a 2σ preference for a positive electron coupling that other data sets do not share.
- Say that the constant-shift rows do not apply at the upper mass (A2).
- Feng's own standard Yp on fig. 4 is about 0.2462, not 0.2467; with it 1 % is about 5.2 errors away. "4 to 5" stands.

## C. Revised proposals

### #11, proposal-frame.md

Rederived and true: with constant μ*, the logarithm ln(φ/(Ω^α μ*)) compares loop mass φ (Jordan) with μ* Ω^α, or φ/Ω (Einstein) with μ* Ω^(α−1). So α = 1 is a scale constant in the Einstein frame, ρ = μ*/M̄, and α = 0 one constant in the Jordan frame, ρ = μ*/(ΩM̄). A regulator following the Planck mass gives α = 1, given loop masses proportional to φ. The units argument of the old text is gone, and the notes it cites (c; N4, N10, N12) exist on the theory's main.

MUST: none. SHOULD:
- "α says in which frame the fixed reference scale is constant" holds for 0 and 1 only. Corrected: "α says how the reference scale depends on Ω: constant in the Einstein frame for α = 1, in the Jordan frame for α = 0, in neither for an intermediate α."
- End of section 3, "a logarithm of μ that is constant in one frame is field-dependent in the other": μ now means AVED's running point, not the regulator. Write "a reference scale that is constant in one frame is field-dependent in the other".
- Section 6 asks for "one of the following", section 7 for "A and B". Choose one.

**Recommendation: accept after the two sentence fixes.**

### #15, material-evolution.md

Checked: 6 years; 3, 6, 9, 12, 18; ratio 5/3; relaxation difference 2(1 − 1/e)²; Twins net dilation 8.5 ms (kinematic 3.3e-10 less gravity 0.4e-10, 340 days). The E9 premise matches row E9 and the O2 scope matches row O2. No old H or R label remains in the file.

MUST: none. SHOULD:
- T01–T15 sit close to the theory's registered T1–T5 (theory.md), the same kind of clash the edit removed. Use K01–K15.
- "immune to ageing ... a rate that departs from the normal one": immunity is more than a departure. Write "a rate near zero".
- "Static hydrostatic equilibrium ... for a static perfect fluid": drop the first "Static".
- O2: "covers classical isolated bodies of bounded size in flat spacetime".

**Recommendation: accept; the label change is advised before merge.**

## For a joint calculation

x_max as a share of all matter, 95 %:

| use | 7.4e-30 | 1e-29 to 5e-29 |
|---|---|---|
| base (Planck + SDSS, coupled) | 0.0086 | 0.0085 |
| lenient (Planck alone; only 1e-30 published) | 0.0127 | 0.0127 |
| loosest reading (F = 2 %) | 0.017 | 0.017 |
| strict (DESI full shape, uncoupled) | 0.0031 | 0.0027 |

Above 1e-29 eV all are extrapolations. Uncoupled Planck values rise by about 20 % toward 1e-28 eV (2301.08361), so 0.0097 at 5e-29 is a defensible variant. Report base and lenient together; 0.03 is out of date.

## Limits

One reader, one pass. Figure readings are good to about 15 %. The recombination table of R491 was spot-checked only (ACT). The baryon-induced mass was not recomputed. The theory's other rows and the tests on merged trees were not run.
