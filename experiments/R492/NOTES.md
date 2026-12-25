# R492: all tests of the quadratic field at once

E-447 · 2026-12-25 · [Plan](PLAN.md), [program](joint.py) (about 105 s), [check](check.py) (about 2 s, ends `PASS R492`). Not blind. Worker notes, not reviewed. No new physics claim and no novelty claim. Units ħ = c = 1, M = reduced Planck mass, u = ln(v/Λ_QCD) = Cφ²/(2M²).

## Verdict

**The plan's fail test does not trigger: some phases pass at every mass. But for a 1 % shift the row survives only for a part of the phases, and with the newer share limit it has a second problem at nucleosynthesis.** Base case: share x ≤ 0.85 % ([R490](../R490/NOTES.md), not yet reviewed), frozen δv = 1 %, f = 0.048, dark matter blind.

| plain number, N12 window 7.4×10⁻³⁰ to 5.08×10⁻²⁹ eV | c = 0 | c = 2/7 |
|---|---|---|
| passing fraction, lower to upper edge | 11 % to 79 % | 7 % to 38 % |
| a mass where all phases pass? | no (first at 5.5×10⁻²⁹, above the window) | no (none up to 10⁻²⁸) |
| masses where at least half pass | 3.6×10⁻²⁹ eV upward | none in the window (from 6.8×10⁻²⁹) |
| to leave under 5 % everywhere: free fall alone better by | 145× | 51× |
| same, clocks alone | 35× | 46× |
| same, share limit alone | not reached | not reached |
| largest drift after all tests, /1.04×10⁻¹⁶ per year | 0.33 | 0.15 |

Everything depends on x_max and δv. A smaller δv removes the pressure; a smaller x_max forces a larger C and lowers the passing fraction.

## Main table

Passing fraction of phases at C = C_min, masses 7.4×10⁻³⁰ / 2×10⁻²⁹ / 5.08×10⁻²⁹ eV. "Passing" means free fall, clocks, Oklo, quasars, methanol and the share together. Nucleosynthesis is not cut.

| c | x_max | δv 1 % | 0.3 % | 0.1 % | 0.01 % |
|---|---|---|---|---|---|
| 0 | 3 % (old) | 20 / 56 / 100 | 100 / 100 / 100 | 100 / 100 / 100 | all |
| 0 | **0.85 %** | **11 / 28 / 79** | 37 / 100 / 100 | 100 / 100 / 100 | all |
| 0 | 0.3 % | 7 / 18 / 42 | 22 / 63 / 100 | 88 / 100 / 100 | all |
| 2/7 | 3 % (old) | 10 / 26 / 67 | 33 / 100 / 100 | 100 / 100 / 100 | all |
| 2/7 | **0.85 %** | **7 / 17 / 38** | 19 / 50 / 100 | 59 / 100 / 100 | all |
| 2/7 | 0.3 % | 6 / 14 / 30 | 13 / 33 / 100 | 34 / 100 / 100 | all |

Least C at these masses (solved with the induced mass):

| c | x_max | δv 1 % | 0.3 % |
|---|---|---|---|
| 0 | 3 % | 0.27 / 0.30 / 0.34 | 0.083 / 0.091 / 0.103 |
| 0 | 0.85 % | 0.92 / 1.01 / 1.16 | 0.29 / 0.32 / 0.36 |
| 0 | 0.3 % | 2.34 / 2.61 / 3.03 | 0.79 / 0.87 / 0.99 |
| 2/7 | 3 % | 0.25 / 0.27 / 0.31 | 0.080 / 0.088 / 0.101 |
| 2/7 | 0.85 % | 0.68 / 0.78 / 0.92 | 0.26 / 0.29 / 0.33 |
| 2/7 | 0.3 % | 1.34 / 1.57 / 1.91 | 0.61 / 0.69 / 0.81 |

C_min for 0.1 % and 0.01 %, the whole mass range 10⁻³⁰ to 10⁻²⁸ eV, drifts, u(z = 1100) and nucleosynthesis values are printed by `joint.py`.

## Safe shift: the largest frozen δv for which every phase passes

| m [eV] | 10⁻³⁰ | 7.4×10⁻³⁰ | 10⁻²⁹ | 2×10⁻²⁹ | 3×10⁻²⁹ | 5.08×10⁻²⁹ | 10⁻²⁸ |
|---|---|---|---|---|---|---|---|
| c = 0, x 0.85 % | 0.024 % | 0.164 % | 0.22 % | 0.41 % | 0.59 % | 0.94 % | 1.7 % |
| c = 2/7, x 0.85 % | 0.011 % | 0.079 % | 0.11 % | 0.21 % | 0.30 % | 0.49 % | 0.93 % |
| c = 0, x 0.3 % | 0.014 % | 0.098 % | 0.13 % | 0.25 % | 0.36 % | 0.58 % | 1.05 % |
| c = 2/7, x 0.3 % | 0.007 % | 0.048 % | 0.065 % | 0.13 % | 0.19 % | 0.33 % | 0.66 % |

Roughly δv_safe ∝ m √x_max. Above 5×10⁻²⁹ eV the field has started before recombination (u(z = 1100) is about 0.26 of the frozen value at 10⁻²⁸), so those columns do not give the shift N12 wants.

## Variants

| change (x 0.85 %, δv 1 %, three window masses) | c = 0 | c = 2/7 |
|---|---|---|
| base | 11 / 28 / 79 | 7 / 17 / 38 |
| strange quark (f = 0.10, source charges + 0.052) | 9 / 23 / 56 | 7 / 16 / 36 |
| dark matter follows Λ | same as base | 14 / 33 / 100 (the field is damped more) |
| 1 % meant at z = 1100, not frozen | 11 / 26 / 47 | 6 / 14 / 22 |
| Oklo limit 30 times stronger | 4 / 28 / 79 | 3 / 17 / 38 |

- **Oklo** (limit 4×10⁻⁹ as it stands) removes phases only at 10⁻³⁰ and 2×10⁻³⁰ eV, below the window: with and without are identical inside it. With a 30 times stronger limit it cuts the lower edge. The strange-quark effect on Oklo is unknown in size and sign.
- **Quasars and methanol** remove nothing for m ≥ 10⁻³⁰ eV at these shifts.
- **C above C_min** (the data allow it): the fraction first falls (c = 0, lower edge: 11 %, 7 %, 5 % at 1, 3, 10 times C_min). It rises again only where the field has nearly died before recombination, so that 1 % frozen no longer means a shift there. So C = C_min is the favourable case among useful ones for c = 0; for c = 2/7 near the upper edge larger C gives more passing phases at the cost of u(z = 1100) (x10: 50 %, u(z = 1100) = 4 % of frozen).

## Nucleosynthesis (reported, not cut)

Distance in σ from the middle of the He + D window as STO quotes it, read as 1σ (R486), at deuterium / freeze-out.

| x_max, δv | c = 0, lower to upper edge | c = 2/7 |
|---|---|---|
| 3 %, 1 % | 1.4 / 1.7 to 1.9 | 1.4 to 1.5 / 1.9 to 2.1 |
| 0.85 %, 1 % | 2.1 to 2.6 / 4.5 to 6.7 | 2.0 to 2.6 / 4.2 to 6.9 |
| 0.3 %, 1 % | above 11 / above 200 | above 5 / above 20 |
| any x_max, 0.3 % or less | below 0.6 / below 1.5 | below 0.6 / below 1.5 |

At C of 1 and more, electron-positron annihilation removes most of the field, so a frozen 1 % needs a much larger value before it. The very large σ values are outside the small-shift treatment and mean only "badly in conflict, if the ideal-gas treatment holds". **This may be a stronger limit on N12 than anything in the main table. It is not a nucleosynthesis calculation.**

## Method

1. History from `quadratic_medium.evolve`: frozen after annihilation, induced mass² 3CH₀²Σ(c + f)Ω/a³, bare mass, ΛCDM with radiation. The check integrates two cases to today on its own (agreement 0.1 %).
2. Share x = Ω_φ/Ω_m today with Ω_φ = (m/H₀)² A² δv/(3C), A the computed amplitude. C_min is solved with A(C).
3. Today φ/φ_ini = A cos θ. Free fall: (Cφ/M)² ≤ β²_max. Earth (MICROSCOPE, du/dΦ ≤ 2.5×10⁻¹², charge c + 0.081) binds; the Sun (Be-Ti, Be-Al, charge c + 0.053) is 26 to 37 times weaker in β².
4. Clocks: |du/dt| ≤ 1.04×10⁻¹⁶ per year at the same θ.
5. Oklo: |u(now) − u(1.8 Gyr ago, a = 0.880)| < 4×10⁻⁹ with the amplitude larger by a^(-3/2) then. The phase advance is m × 1.8 Gyr, about 860 rad at 10⁻²⁹ eV, and repeats in m every 3.6×10⁻³² eV. Averaged over any wider mass range it is independent of θ (whose period in m is 4.75×10⁻³³ eV), so the two phases are taken independent. For one exact mass and cosmology both are fixed.
6. Quasars |Δu| ≤ 5×10⁻⁶ at z = 4.2 (the paper's figure; STO's 5.3×10⁻⁶ was not found there, R436) and methanol 4.2×10⁻⁷ at z = 0.886, phase at the absorber independent.

"Fraction" is the share of phases, uniform. It states ignorance. It is not a probability from any theory.

## Caveats

- **One phase for all present-day tests.** MICROSCOPE, the torsion balances and the clocks are within about 20 years; the field period is about 13 Myr at 10⁻²⁹ eV. A phase near a zero passes all of them together.
- **No screening.** (m_x R)² = 6(c + f)CΦ is 2×10⁻⁹ or less for the Earth and 6×10⁻⁶ or less for the Sun at C ≤ 2.3. The source's own effect on the field is negligible.
- **Local field = cosmic field** is assumed (no clustering at these masses).
- **The vacuum-energy mass** of a field coupled to v is assumed cancelled. It would be many orders above the masses here (R469, R471).
- α fixed. Free-fall charges are Damour-Donoghue light-quark charges; strange binding effects on differences are not included.
- x_max is an input from R490, which is not reviewed, applies to a field that shifts m_e (not this exact model, and without the induced mass), and holds its 10⁻²⁹ eV value above that mass. The share here is the late-time a⁻³ density; how a fit would see the earlier, matter-shaped history is not computed.
- The field's own density is not fed back into H. This moves the phase (not the fractions) and amplitudes by about a per cent.
- The allowed δv from nucleosynthesis and CMB data is an input here (the δv columns), not decided.
- The improvement factors change one measurement at a time; combined improvements were not computed.

## After review (coordinator, 2026-12-25)

[R496](../R496/review.md) wrote a separate program and reproduced the fractions, the least C and the safe shifts. Three corrections to the wording, in force:

1. The plan's fail test does not trigger **when nucleosynthesis is left out**. Nucleosynthesis was in the plan's question but not in the fractions, and it does not depend on today's phase. For c = 0 an ideal-gas estimate gives at least 1.6 % between 1 and 0.07 MeV, which disfavours the 1 % case for every phase with the 2026 helium value; other helium values or nuclear inputs allow it.
2. The σ values for c = 2/7 are not a comparison with data: the published windows hold Λ_QCD fixed.
3. Some phases always pass the local tests, by construction. Passing is not support for the row, and the fail test could hardly trigger.

The clocks-only factor at c = 0 is 37, not 35 (a grid effect). The σ values above about 10 are outside the small-shift range and mean nothing as numbers.

**Looser share limits** (coordinator, with `joint.py`; masses 7.4×10⁻³⁰, 2×10⁻²⁹, 5.08×10⁻²⁹ eV, shift 1 %):

| share of matter | c = 0 | c = 2/7 |
|---|---|---|
| 1.27 % (Planck alone) | 13 / 34 / 100 % | 8 / 19 / 44 % |
| 1.7 % (2 % of cold dark matter) | 15 / 40 / 100 % | 8 / 21 / 49 % |
