# R496: independent review of R492

E-451, 2026-12-25. Reviewer wrote none of R492. Own program: [check](check.py) (`.venv/bin/python -B experiments/R496/check.py`, about 15 s, ends `PASS R496`; imports nothing from the repository). The input limits of R490 and R491 are left to R495. Comparisons with `R492/joint.py` were made separately, after the own numbers existed.

**Result.** The main numbers reproduce. The verdict does not change, but its wording must.

## MUST

1. **Nucleosynthesis is in the question and not in the fractions.** The plan asks for free fall, clocks, Oklo, quasars, nucleosynthesis and the share together. The 11 to 79 % and 7 to 38 % leave nucleosynthesis out. Its value does not depend on today's phase, so a hard cut would take all phases or none. Corrected wording for the verdict: "The plan's fail test does not trigger when nucleosynthesis is left out. Without it, at the smallest C the share allows, a frozen 1 % shift passes for 11 to 79 % of phases (c = 0) and 7 to 38 % (c = 2/7). Nucleosynthesis is not cut: for c = 0 an ideal-gas estimate gives at least 1.6 % between 1 and 0.07 MeV, which disfavours the 1 % case for every phase with the 2026 helium value; other helium values or nuclear inputs allow it."
2. **The nucleosynthesis window is applied to c = 2/7.** The window holds Lambda_QCD fixed (R469, R491), and for the portal u is not delta v / v. Corrected wording: "The sigma values for c = 2/7 are not a comparison with data; the published windows hold Lambda_QCD fixed. Only the size of u during nucleosynthesis is reported for the portal."
3. **The fail test could hardly trigger.** Near a zero of the field, u and du/dt vanish together, so some phases always pass free fall and clocks. Add: "Some phases always pass the local tests, by construction. Passing is therefore not support for the row."

## SHOULD

1. Clocks-alone factor at c = 0 is 37, not 35. `window_max` uses 60 points across a sharp cut; with 600 points `joint.py` itself gives 36.8 (mine 37). The others hold: 146, 51, 46.
2. Put "share of phases, a statement of ignorance" and "at the smallest allowed C" into the verdict table, not only under Method.
3. Say "at recombination or frozen". The nucleosynthesis comparison is sharper if 1 % is meant at z = 1100, since the frozen value is then larger (by 1/0.96 to 1/0.58).
4. The sigma entries "above 200" are ideal-gas values far outside the small-shift range. Replace by "not meaningful".
5. Say that the near-C_min nucleosynthesis pressure also holds for larger C on average, not pointwise. From C of about 2 the field crosses zero during annihilation, so the value at one temperature can vanish. The average over ln T from 1 to 0.07 MeV, per 1 % at z = 1100, stays at or above 2.7 % (c = 0) for all sampled C from C_min to 40 (6 % steps).
6. Local field: add the estimate below to the caveats in place of the bare assumption.

## Holds

- **Field equation.** From the matter action, phi'' + 3H phi' + [m^2 + 3 C H0^2 sum(c + f) Omega / a^3] phi = 0. Sign and factor are right.
- **Least C, fractions, safe shifts** (table).
- **Free fall.** Test body against Earth gives eta = 2 (Delta f)(c + 0.081) (C phi / M)^2, hence du/dPhi = 2 (c + 0.081) beta^2. beta_max = 3.93e-6 and 1.85e-6. No factor is missing. With the final MICROSCOPE value as I recall it, (-1.5 +- 2.3 +- 1.5)e-15, central value plus two sigma over 2.833e-3 gives 2.47e-12. The predicted sign is fixed, so a two-sided limit is slightly loose or tight depending on the sign; not computed. The clock number 1.04e-16 per year was taken as given.
- **Uniform phase** as a statement of ignorance. The period is about 13 Myr at 1e-29 eV; over 20 years the phase moves by about 1e-5 rad. The reduced Compton length is about 0.9 Mpc at the lowest window mass, far above the solar system, so one phase serves all local tests.
- **Local field equals cosmic field.** The local induced mass is not zero: with about 0.1 solar masses of baryons per cubic parsec (from memory) it is 0.7 % (c = 0) and 2.3 % (c = 2/7) of the bare mass squared at the lowest mass and x 0.85 %. It acts only over scales far below the Compton length, so the field's static change is of order 6 q C Phi, about 1e-6 for the Galaxy. The Earth and Sun are likewise negligible. The field's own clustering is suppressed below the Jeans length, of order 100 Mpc or more (scaled from the fuzzy dark matter formula, from memory). Large-scale potentials of 1e-5 shift the local phase by far less than a radian and do not matter for a uniform phase. No perturbation calculation was done.
- **Earlier thresholds.** Muons added from 250 MeV change the smallest epoch shift by under 1 % at x 0.85 % (up to a factor 3 at x 0.3 %, c = 0, where the value is already far outside). Only the later history counts for the ratio. Pions and the quark-hadron transition were not rerun; their velocity is damped as 1/a before annihilation.

## Numbers

Masses 7.4e-30 / 2e-29 / 5.08e-29 eV, frozen 1 %.

| quantity | mine | R492 |
|---|---|---|
| C_min, c = 0, x 0.85 % | 0.92 / 1.01 / 1.16 | 0.92 / 1.01 / 1.16 |
| C_min, c = 2/7, x 0.85 % | 0.68 / 0.78 / 0.92 | 0.68 / 0.78 / 0.92 |
| C_min, c = 0, x 0.3 % | 2.34 / 2.61 / 3.03 | 2.34 / 2.61 / 3.03 |
| C_min, c = 2/7, x 0.3 % | 1.34 / 1.57 / 1.91 | 1.34 / 1.57 / 1.91 |
| pass %, c = 0, x 0.85 % | 11.1 / 28.0 / 78.5 | 11 / 28 / 79 |
| pass %, c = 2/7, x 0.85 % | 7.0 / 16.8 / 37.8 | 7 / 17 / 38 |
| pass %, c = 0, x 0.3 % | 7.3 / 17.9 / 41.7 | 7 / 18 / 42 |
| pass %, c = 2/7, x 0.3 % | 6.0 / 13.9 / 30.0 | 6 / 14 / 30 |
| safe shift %, c = 0 | 0.164 / 0.41 / 0.94 | 0.16 / 0.41 / 0.94 |
| safe shift %, c = 2/7 | 0.079 / 0.205 / 0.49 | 0.08 / 0.21 / 0.49 |
| factors: free fall, clocks (c = 0) | 146, 37 | 145, 35 |
| factors: free fall, clocks (c = 2/7) | 51, 46 | 51, 46 |

Mine counts free fall and clocks only; agreement confirms that Oklo, quasars and methanol remove nothing in the window.

## Nucleosynthesis

u(T) / u(after annihilation), electrons and positrons, at C_min.

| case | 1 MeV | 0.7 MeV | 0.07 MeV | lowest, 1 to 0.07 MeV |
|---|---|---|---|---|
| c = 0, x 0.85 % | 3.2 to 4.6 | 3.1 to 4.6 | 1.6 to 1.9 | 1.60 to 1.92 |
| c = 2/7, x 0.85 % | 3.0 to 4.8 | 3.0 to 4.8 | 1.55 to 1.95 | 1.56 to 1.96 |
| c = 0, x 0.3 % | 148 to 6300 | 144 to 6200 | 7.7 to 580 | 6.3 to 590 (lower of with and without muons) |
| c = 2/7, x 0.3 % | 15 to 370 | 14 to 360 | 3.6 to 41 | 3.6 to 42 |

The x 0.3 % ratios are very sensitive (the final value sits near a zero) and their large values are outside the small-shift treatment.

Lowest shift per frozen 1 %, c = 0, against the windows:

- x at most 0.85 %: at least 1.6 %. Above Feng's +0.86 % (observation bands, about 1 sigma; 2.1 sigma or more from the middle). Above the helium-only 95 % upper edges with Yp = 0.2458 +- 0.0013: +0.48, +0.54, +1.17 % for slopes -2.9, -2.6, -1.2. Inside the EMPRESS range quoted in R491. **Disfavoured, not excluded.**
- x at most 0.3 %: at least 6 % at C_min. **Strongly in conflict within this treatment; not excluded**, since it is no network calculation and larger C behaves non-monotonically (SHOULD 5).
- c = 2/7: **open**; no window applies.

Largest shift at recombination allowed, c = 0, solved with C = C_min for that shift, masses as above. Frozen clocks, free fall and other tests are not included here.

| upper edge used | x 0.85 % | x 0.3 % |
|---|---|---|
| helium, slope -2.9 | 0.40 / 0.38 / 0.29 % | 0.32 / 0.30 / 0.22 % |
| helium, slope -2.6 | 0.44 / 0.42 / 0.31 % | 0.34 / 0.32 / 0.23 % |
| helium, slope -1.2 | 0.79 / 0.73 / 0.54 % | 0.52 / 0.47 / 0.33 % |
| Feng +0.86 % (about 1 sigma, not 95 %) | 0.63 / 0.59 / 0.44 % | 0.45 / 0.41 / 0.29 % |

## Note proposed for row N12

2026-12-25, our estimate, not a nucleosynthesis calculation. Assume a uniform field, frozen early, positive C, uncoupled dark matter, c = 0 (QCD scale fixed) or 2/7 (Higgs portal), and a field share of at most 0.85 % of matter (borrowed from an electron-mass model). At the smallest allowed C, a 1 % shift then passes present free-fall and clock tests for 11 to 79 % (c = 0) or 7 to 38 % (c = 2/7) of the unknown phases, between 7.4e-30 and 5.08e-29 eV. For c = 0 the shift during nucleosynthesis is at least 1.6 %, which the newest helium value disfavours but other inputs allow.
