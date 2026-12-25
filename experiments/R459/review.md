# R459: independent review of R454

2026-12-25. Reviews [R454 notes](../R454/NOTES.md) and [check](../R454/check.py). Own script: [check.py](check.py) (pure Python, about 20 s, ends `PASS R459`). STO text read at 1e99ddb4889c7d97223ec4f6ae617697d73b9d93. Authors' files not edited.

## Verdict

The free-field numbers at C = 0.25 all reproduce, and the phase argument holds. One MUST: the field is not free once its coupling gives baryons the charge that free fall uses, and this breaks the note's statements about larger C.

## MUST

**M1. The mass induced by cosmic baryons.** The same u = Cφ²/2M² that sources the Earth term adds m_x² = 3qCH₀²Ω_b/a³ to the field, with q = c + f (f = 0.048 for free nucleons, Ω_b = 0.049). The note lists this as not checked and cites "about 2 % at recombination". At z = 1100 and C = 0.25 (portal) the extra m² is 62 % of m² at the lower edge and 1.3 % at the upper (it is about 3 % of H², which may be what the 2 % meant). Own integration with the term, at fixed frozen value 1 %:

| case | u today / free | D/N5 (lower, upper) | phases passing (lower, upper) | largest drift after free fall, /N5 |
|---|---|---|---|---|
| portal, C = 0.25 | 0.88, 0.93 | 0.89, 0.170 (free 1.02, 0.184) | 10.3 %, 84 % (free 9.7, 76) | 0.28, 0.17 |
| c = 0, C = 0.25 | 0.98, 0.99 | 1.00, 0.182 | 21 %, 100 % | 0.61, 0.18 |
| portal, C = 1 | 0.58, 0.73 | 0.59, 0.135 | 6.3 %, 37 % (note: 4.8, 31) | 0.12, 0.12 |
| portal, C = 10 | 0.004, 0.036 | 0.004, 0.007 | 24 %, 56 % (note: 1.5, 9.4) | 0.003, 0.007 |
| c = 0, C = 10 | 0.46, 0.64 | 0.46, 0.118 | 4.8 %, 26 % (note: 3.2, 20) | 0.07, 0.085 |

So "u, ū and D do not depend on C", "D is unchanged", the larger-C table and the C^(-1/2) rule hold only if the induced mass is neglected. At C = 10 (portal) the field oscillates from this mass before recombination and u(z_rec) is 4 % of the frozen value, so the 1 % premise fails as stated. Dark matter is not included; if the portal's c also applies to it, the effect is several times larger.

Corrected wording: "For a free field, D does not depend on C. The coupling also gives the field a mass from cosmic baryons, neglected here. At C = 0.25 it lowers u today by 12 % (portal; 2 % for c = 0), moving the portal fractions to 10 % and 84 % and D at the lower edge to 0.89 N5. At C = 1 and above (portal) it is not negligible and the free-field scaling with C must not be used."

It follows that for the portal the lower edge does not saturate N5 even as an envelope (0.89).

## SHOULD

- **S1. The N12 sentence.** N12 says: "The lower edge saturates the clock drift bound; inside the window the drift today is 0.18 of the bound at the upper edge". It also says the equivalence-principle bound is "**Not computed, and not shown to pass**", and "A trend bound b on the drift excludes only the phases with |sin 2θ| > b/A". `quadratic_field.py` says the bound is on the envelope. So STO's sentence is an envelope statement, not an error. Suggested: "STO's 'the lower edge saturates the clock drift bound' is a statement about the envelope, as its code says. With free fall added (which N12 marks as not computed), no allowed phase reaches the bound."
- **S2. The proposed sentence** should carry its premises: "for a free field with the induced mass neglected, no screening, c = 2/7 or 0, C ≥ 0.25". "Clocks remove nothing" depends on c: at the lower edge the drift after free fall would reach N5 if |c + f_E| < 0.031.
- **S3. Meaning of "fraction".** At fixed cosmology the passing masses form bands repeating every Δm = π/t₀ = 4.75×10⁻³³ eV. The fraction is the share of mass values in any interval much wider than Δm that pass. It becomes a probability only with a smooth prior. This is stronger than "ignorance of the phase" and worth saying.
- **S4. Superseded numbers.** R449 gave about 93 % at the upper edge and 0.77 N5 for c = 0. R454 gives 76 % and 0.62 (f_E = 0.081 and the exact envelope). Say that these replace R449's.

## Holds

- **Phase.** t₀ = 13.79 Gyr, m t₀ = 4.89×10³ to 3.36×10⁴, 1 % is 49 to 336 rad. Even a 0.2 % age error is over π, so a wrapped phase is uniform to high accuracy. The 1 % condition fixes the amplitude, not the phase. Only a measurement of the oscillation itself (or far better t₀, m and back-reaction) would fix it.
- **Envelope (free).** ū = 1.49e-10, 8.4e-11, 2.23e-11, 1.04e-11, 3.9e-12; D/N5 = 1.02, 0.77, 0.41, 0.29, 0.18.
- **Free fall.** β_eff = Cφ/M, β_amp = √(2C u_pk), fraction (2/π) arcsin(1/r), drift D sin 2θ with the stated maximum. Portal r = 6.62, 4.95, 2.56, 1.75, 1.07; fractions 9.7, 12.9, 25.6, 38.8, 76 %; drift 0.30, 0.31, 0.30, 0.27, 0.18. c = 0: r = 3.11, 2.33, 1.20, 0.82, 0.50; fractions 21, 28, 63, 100, 100 %; drift 0.62, 0.60, 0.41, 0.29, 0.18.
- **Static profile.** Linear in φ₀ is sound: δφ/φ₀ is of order CqΦ_Earth, about 10⁻⁹ C.
- **Same phase.** MICROSCOPE and the clock data are a few years apart; the period of u exceeds 10⁶ yr.
- **No combined lower edge.** Field zeros pass both at every mass. Within the window the largest drift after free fall is below N5 for both c, so clocks remove nothing more (brute force over θ at the lower edge).
- **Window averages.** 0.298 and 0.390 (portal), 0.648 and 0.801 (c = 0), from interpolating r between the five masses.
- **u(z = 1100) = 1 %.** Lower edge changes by under 1 %. Upper edge: D = 0.25, portal fraction 59 %, c = 0 all pass.

## Not checked

Ω_φ column, the low-mass table and quasar mass (only the scaling), the RK4-against-WKB comparison, N2, N5, composition charges, He binding in q for cosmic baryons, screening, Oklo.
