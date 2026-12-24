# R341 · Review of F04 before freezing

2026-12-24. Independent reviewer. I read PLAN, NOTES (with F04), literature, limits, R310/F02 and R332/F02 to F04 first, then derived. So this is not derive-first. No novelty claim.

**Verdict.** F04: **ERROR**, do not freeze. Both gates are answered by a few lines from F01 to F03. K1 comes out "limited" and the number is half the published Ġ/G, which F04 itself says is not a success. K2 comes out "yes". F01: **OK** with two wording additions. Numbers spot-checked: **OK**.

## 1. K1 is already answered (ERROR)

Planck units. a = d ln(m_N/M)/dt = y + f x, with f about 0.09. Clock rate c. A material orbit has period P ∝ m_N^-5 (R332/F02), so counted in ticks n'/n = 5a - c.

Caesium: c = y + (2 - f) x + k A = a - 2u + k A, where u = d ln(m_p/m_e)/dt = a - d ln(m_e/M)/dt. So

**n'/n = 4a + 2u - k A.**

A and u are of order 1e-18 and 1e-17 (limits C1, C4), against 1e-14 for the Moon. With n'/n = 2 Ġ/G: **a = Ġ/(2G) = (-2.5 ± 4.8)e-15 per year**, |a| < 1.2e-14 as |central| + 2 errors. x = -u/(1 - f) is negligible, so y = a.

- Three data (alpha, u, Moon) for three unknowns. No direction is free.
- "Limited" is certain before B1. The number is the known G bound divided by two.
- "Not limited" cannot be reached.

## 2. K2 is already answered (ERROR)

A scalar with universal coupling: d ln m/d(phi/M_red) = beta. With gamma - 1 = -2 al²/(1 + al²) and beta = al/sqrt(2). STO E8b gives al² <= 1.25e-5 (2 sigma), so beta <= 2.5e-3. Canonical field: (dphi/dt)²/2 <= (1 + w) rho_DE/2, so |dphi/dt|/M_red <= sqrt(3 Omega (1 + w)) H0. With Omega = 0.7 and H0 = 7.2e-11 per year (standard values, sources not opened):

**|y| <= 2.6e-13 sqrt(1 + w) per year** from the force limit.

The Moon gives 1.2e-14. It is stronger by more than two when 1 + w > about 0.009. At 1 + w = 0.1 it is stronger by about 7. (With |gamma - 1| = 2e-5 the threshold is 0.011.)

- "Yes" follows. "There is a case" asks only for one example.
- "No" cannot be reached: a force limit bounds beta, not y. Without an energy ceiling it bounds no drift at all.
- With x = 0 the coupling is the same for all matter (alpha fixed), so MICROSCOPE says nothing. Only light bending (and beta - 1) applies.

## 3. Hidden premises

| Item | Effect | Action |
|---|---|---|
| Yukawas fixed | If the electron Yukawa moves, x is no longer the electron-nucleon variable. The formula n'/n = 4a + 2u still holds with measured u, so the Moon limits m_N/M anyway. Splitting a into y and f x then needs x bounded elsewhere; f is small. | State that the robust quantity is a = d ln(m_N/M)/dt. That is G m_N², already known (F02). |
| Caesium as reference | Lunar timing is Cs-based time (standard, not opened). Nucleon bodies against an electron-nucleon clock: handled above. Period and range fits differ only if x is not 0 (R310/F02); here x is negligible. | Name the clock and the period observable. |
| Solar mass loss | Planetary ephemerides measure G M_sun. Sun's loss is about 9e-14 per year (memory), larger than the lunar error. The Moon's period depends mainly on G(M_Earth + M_Moon), but the fit also uses solar perturbations. The opened Biskupek text has no "mass loss" hit. | Premise: how G M_sun is treated is not verified. |
| Linear drift | LLR fits G0(1 + Ġ t/G0) over decades. An oscillating field is not covered. A G̈ fit together is weaker (G1b). | Premise: y constant over the data span. |
| Screening, finite range | A screened (chameleon, symmetron) or short-range field escapes Cassini, so the clock wins trivially. | Exclude: field mass below H0, no screening, coupling linear. |
| Yukawa (finite-range) forces | Same. Short-range tests are a different window. | Covered by the range premise. |
| Field energy | A field carrying dark matter, not dark energy, has another kinetic ceiling. | Name which density bounds phi. |
| Neutron stars | Self-gravity makes M_NS not follow m_N (s_p = 0.16; R332/F04). Pulsar numbers do not give a without that correction. They are about 100 times weaker than the Moon anyway. | Keep pulsars out of the K1 number. |
| Lunar and Earth self-gravity, binding | Of order 1e-9 or composition terms (R310); negligible. | None. |

## 4. Words (WORDING)

- "a field that drives y": say whether x = 0 and A = 0.
- "a gravity clock": say the Moon period in caesium time.
- "limits on its force": say Cassini gamma and name the value used.
- "there is a case": existential, so the gate is one-sided.
- "today's dark energy data": no data set or value of 1 + w is named.
- "stronger limit on y than the limits on its force": forces limit beta, not y.
- "two standard deviations": define as |central| + 2 errors.
- "changes the number by more than a factor of three": relative to which alternative is not said.
- "O6 is silent about y by its own words": replace by "O6 speaks only of time carried by matter, so it makes no statement about y. STO treats a universal variation separately, as a scalar in gravity (E2, E8b)."
- Class item 4, "cause left open", must not apply to K2, which needs the field.

## 5. Proposed replacement

I found no honest pass or fail gate that these data leave open. I propose to say so instead of dressing a known answer as a test. Replace the text from "Gate K1, rewritten" to the end of F04 by:

> **No open gate.** Before B1 the reviewer showed two results in a few lines ([review](review.md)).
> R1. With A, x, y free and Yukawas fixed, the Moon, caesium time and the atomic limits give d ln(m_N/M)/dt = Ġ/(2G) = (-2.5 ± 4.8)e-15 per year, and y equals it to this accuracy. This is the known limit on G m_N² in other words.
> R2. For an unscreened field, lighter than H0, with one linear universal coupling and energy taken from dark energy, Cassini gives |y| <= 2.6e-13 sqrt(1 + w) per year. The Moon is stronger by more than two when 1 + w > 0.009. Data allowing that value do not show that such a field exists.
> **Consequence.** The roadmap's failure line "repeating a known limit on G under a new name" applies to R1. R2 is a conditional comparison, not evidence for the field. B1 to B3 may only check R1 and R2 and their premises. Then D1.

If the coordinator wants one real question for a later roadmap, this is a candidate (not tested by me, and it may be unreachable): "Refit or published fit: what does lunar ranging give for a drift of m_N/M that oscillates with a period shorter than the data span, and is it still stronger than Cassini plus the energy ceiling?" It needs a published time-dependent fit or raw data. Without one it is "blocked".

## 6. F01: fairness on O6 and E7

- Quotations of O6 and E7 agree with theory.md lines 57 and 111. **OK.**
- O6 (empty reading 2) is fair. Add: "STO does not claim this wider reading. E2 and E8b treat a universal variation as visible to gravity and bound it with light." E8b is STO's own force limit and matters for K2; it should be named in F01 with its value.
- E7 (empty reading 4) is fair but incomplete. Add: "In STO's GR sector both ratios are frozen (Q33), and then a gravity clock is constant too under Einstein gravity. Only the 'exactly when v/Λ frozen' sentence fails to cover it."

## 7. Spot checks (arXiv PDF, text extracted, passages read)

| Source | Number in limits.md | Found | Result |
|---|---|---|---|
| 2012.12032 | Ġ/G (-5.0 ± 9.6)e-15; earlier (7.1 ± 7.6)e-14 | Table 1 and text; separate fit, core rotation fixed | **OK** |
| 2010.06620 | alpha 1.0(1.1)e-18; E3/Cs -3.1(3.4)e-17; mu -8(36)e-18 | Table II and text | **OK** |
| 1802.09206 | Ġ/G (-0.1 ± 0.9)e-12; kappa_D (-0.7 ± 2.2)e-4; s_p = 0.16 | eqs. (7), (10), (11) | **OK** |

**Not checked.** Other limits, the literature list, STO's numbers, the solar-mass-loss effect inside the LLR fit. The arithmetic in sections 1 and 2 was done by hand, not by script.
