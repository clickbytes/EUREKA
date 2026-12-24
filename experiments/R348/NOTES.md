# R348 · Is there a known field theory behind STO's two-origin model? · notes

2026-12-24. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md) · [letter](letter-2.md). Author notes, corrected after [review](review.md) and [second review](review-2.md); the corrected text is not reviewed again. STO at `27f8d868`, read only. No novelty claim.

## Summary

A known theory, a very light scalar coupled to the Higgs mass term (Higgs portal), gives STO's model, except that the fine-structure constant α also moves, about 0.0024 times as fast as v/Λ_QCD; a scalar coupled to gluons is another example, with a shift of similar size and opposite sign. The ratio follows from two relations published in 2008, so neither theory nor link belongs to STO. The caesium comparison then limits the drift of v/Λ_QCD to 1.02 × 10⁻¹⁶ per year (portal) or 1.07 × 10⁻¹⁶ (gluons), against 1.04 × 10⁻¹⁶ with α fixed. For the portal, today's caesium result predicts an α drift of (0.8 ± 0.8) × 10⁻¹⁹ per year; a measured drift that disagrees with this by clearly more than the two errors combined would count against the link. In a rough estimate for the portal, a slow drift that clocks could see needs extreme fine-tuning.

One proton quark fraction is used throughout: s = 0.048, the number of STO's N5 and of R346.

## F01 · Published models

| Source (opened) | What it says | α | Λ_QCD | free fall, clocks |
|---|---|---|---|---|
| Piazza and Pospelov 2010 | scalar φ with A φ H†H; mixing with the Higgs; couplings are the Higgs ones times Av/m_h² | photon coupling from charged loops, eq. (11), about α/8π | heavy quarks give the gluon coupling | composition effect about α_univ² × (10⁻³ to 10⁻⁴) from the neutron-proton mass difference alone; binding energy "can easily reach a level comparable"; natural if A ≲ m_φ |
| Graham, Kaplan, Rajendran 2015 (relaxion) | the field as dark matter makes v oscillate, so "all scales connected to the Higgs, for example the electron mass" | not treated in the passage read | - | new force; "quite challenging" searches |
| Banerjee, Kim, Perez 2018 (relaxion dark matter) | Higgs mixing makes v oscillate, "time-variation of all coupling constants" | "could oscillate" | - | atomic clocks |
| Damour and Donoghue 2010, sec. 7.5 | cites Piazza and Pospelov: quark-mass couplings at tree level, gluon coupling d_g = 2 d_mq/9 from c, b, t | not given in that paragraph | included in d_g | (A/κm_h²)² < 4.0 × 10⁻¹⁰ |
| Dent, Stern, Wetterich 2008 (0808.0702, eqs. 39-41) | unified couplings; Yukawas constant; scenario 3, where "the variation arises solely from a change in the Higgs expectation value relative to the unified scale" (sec. 3.4) | d ln α = (43/27)(α/2π) d ln(v/M_X) | d ln(Λ/M_X) = (2/9) d ln(v/M_X) | used for clocks and WEP (0812.4130, scenario 3) |

So the answer to the letter's first question is yes. The Higgs portal is one field theory that gives STO's model, with α allowed its induced motion; its couplings are those of scenario 3 of Dent, Stern and Wetterich (M_X fixed against the Planck mass). It is not the only one: a scalar coupled to the gluon field (Damour and Donoghue's d_g) moves Λ_QCD with v, the Yukawas and the high-scale α fixed (the "gluonic channel" of Flambaum and Mansour, arXiv:2508.07266, opened by the second reviewer only). Damour and Donoghue's effective theory with d_e = 0 is itself a theory with α fixed at the scale where it is written; STO's N1 cites it.

## F02 · Match, derived here

**Premises.** V = -μ² H†H + λ(H†H)² + A φ H†H + m_φ²φ²/2. No coupling of φ to gauge fields, fermions or curvature. Held fixed: M_Pl; the three gauge couplings and all Yukawas at one high scale μ₀ tied to M_Pl; λ, A. One loop, matching constants dropped. φ changes slowly compared with all particle masses.

1. **Higgs value.** At the minimum v² = (μ² - Aφ)/λ, so δ ln v = -A δφ/(2λv²) = -A δφ/m_h². This agrees with Piazza and Pospelov's Av/m_h².
2. **Elementary masses.** m_f = y_f v, W and Z ∝ v. So d ln m_f = d ln v. Running of quark masses adds terms of order α_s/π, not included. For charm this is not small; it is part of the uncertainty.
3. **Strong scale.** With b(n_f) = 11 - 2n_f/3, matching at each heavy quark gives d ln Λ_3/d ln v = 2/9 (exact recursion in the check). Then x ≡ d ln(v/Λ) = (7/9) d ln v and d ln(Λ/M_Pl) = (2/7) x.
4. **α.** 1/α(0) = 1/α(μ₀) + (1/2π) Σ b_i ln(μ₀/m_i), with b = (4/3) N_c Q² for a fermion and -7 for the W. So d ln α/d ln v = (α/2π) Σ b_i r_i, r_i = d ln m_i/d ln v. Leptons give 4 and c, b, t give 4 (r = 1); W gives -7; u, d, s give (8/3) r_h.
5. **Light hadrons** have no sharp threshold. Their scale follows Λ (r = 2/9), partly pion masses (r = (1 + 2/9)/2 = 0.61), at the very most quark masses (r = 1). Sum = 1 + (8/3) r_h.

| r_h | d ln α/d ln v | c = d ln α/dx |
|---|---|---|
| 0 (no light hadrons) | α/2π = 1.16 × 10⁻³ | 1.49 × 10⁻³ |
| 2/9 (central) | 43α/54π = 1.84 × 10⁻³ | 2.38 × 10⁻³ |
| 0.61 | 3.1 × 10⁻³ | 3.9 × 10⁻³ |
| 1 (generous end) | 4.3 × 10⁻³ | 5.5 × 10⁻³ |

r_h = 0 is kept only to compare with Piazza and Pospelov; it is not a physical case, since Λ moves. r_h = 1 is also an extreme. The range is a judgement, not an error bar. A dispersive evaluation of the hadronic part was not done.

**Second way: low-energy theorem.** L = -F²α(μ₀)/(4α(v+h)) gives h F² (α/8πv) Σ b. Piazza and Pospelov's eq. (11), (α/6π)(3ΣQ_q² + ΣQ_l² - 21/4) with c, b, t and e, μ, τ, is (6 - 21/4)α/6π = α/8π. This is the row r_h = 0, exactly. They leave out u, d, s, saying these enter at two loops (at most 10 %). With a sharp stop the light sector is 16/43 of our total. Their two-loop argument holds for photon momentum well above the hadronic scale. For a static field (momentum far below Λ) dimensional analysis gives the light sector an order-one dependence on Λ, and Λ follows v with 2/9. So their 10 % estimate does not apply to the drift of α(0). This is our reading; the paper does not discuss it. For the decay of the 125 GeV Higgs only W and top count: -7 + 16/9 = -47/9, of the opposite sign (heavy-loop limit; the real loops at 125 GeV differ in size, not in sign). That is a different momentum and must not be used for clocks.

**Comparison with R301** (opened after steps 1 to 4; its number was in the order, so this is not blind): same, 43α/54π. It equals eq. (41) of Dent, Stern and Wetterich.

**Against STO.**

| STO | In the portal theory |
|---|---|
| S1 (common change of both mass scales) | an identity, still true. A portal change is not common: it has x ≠ 0 |
| S2 (m = aΛ + bv) | holds for the two-origin part. Electromagnetic mass parts add a small α term |
| S3 (free fall from ∂ ln m) | holds; α term to be added for Coulomb energy |
| S4 (one time iff same composition or v/Λ fixed) | holds in substance, since α is a function of the same field. "Composition" now includes electromagnetic content |
| N1 (α fixed, fermion masses follow v) | fermion part holds. **α fixed is not met**: d_e/(d_mq - d_g) = c ≈ 0.0024 |
| E7 (ratios constant iff v/Λ frozen) | holds: x = 0 forces δv = 0 and δα = 0 |

Also new relative to STO: each mass moves against the Planck mass, m_f/M_Pl ∝ v, and the nucleon as d ln(m_N/M_Pl) = (2/7 + 0.048) x = 0.33 x. STO leaves Λ/M_Pl open. The theory fixes it, which is an extra premise for STO.

To have α exactly fixed one must move the high-scale α against the thresholds, by a second coupling of φ, to photons or to gluons (d ln Λ = -(3/8) d ln v at one loop), tuned to cancel. No model found in this search does that for a reason.

### Gluon-coupled scalar (derived here, one loop, sharp stop)

v, Yukawas and the high-scale α fixed; φ changes the high-scale gluon coupling, so Λ moves and x = -d ln Λ. Charged elementary masses do not move (running quark-mass terms neglected). Only light hadrons move, d ln m_h = t d ln Λ:

d ln α = (α/2π)(8/3) t d ln Λ, so c = -(8/3)(α/2π) t.

t = 1 (hadrons follow Λ, central): **c = -3.1 × 10⁻³**. t = 1/2 (pion-like, m² ∝ m_q Λ): -1.55 × 10⁻³. So the size is uncertain by about a factor of two; the sign is not changed within this model. A dispersive evaluation was not done. The same t gives the portal's r_h = 2/9, 0.61, 1 for t = 1, 1/2, 0 (checked).

R = -(0.954 + 8.78 c) x = -0.927 x. Bound on x: **1.07 × 10⁻¹⁶** per year (1.05 at t = 1/2). R/a = **+299** (+610 at t = 1/2): a and R have the same sign, opposite to the portal. E3/Cs predicts a between -3.3 and +1.2 × 10⁻¹⁹ per year (2σ). α clocks alone give x < 2.2 × 10⁻¹⁶. The tuning of this higher-dimension coupling was not estimated.

## F03 · Consequence for clocks (slow drift only)

Premises: drift linear and slow; Yukawas fixed; f = 0.048 quark part of the proton mass; caesium quark coefficient 0.002; portal case (gluon case above); rule |central| + 2σ. With a = d ln α/dt = c x:

R ≡ d ln(E3/Cs)/dt = -8.78 a - 0.954 x = -0.975 x (central c).

| Input (per year) | x = d ln(v/Λ)/dt | bound |
|---|---|---|
| E3/Cs, -3.1(3.4) × 10⁻¹⁷ (Lange 2021) | (3.2 ± 3.5) × 10⁻¹⁷ | **1.02 × 10⁻¹⁶** |
| α, 1.8(2.5) × 10⁻¹⁹ (Filzinger 2023), through c | (7.6 ± 10.5) × 10⁻¹⁷ | 2.9 × 10⁻¹⁶ |
| both, errors taken independent | (3.6 ± 3.3) × 10⁻¹⁷ | 1.02 × 10⁻¹⁶ |

- With α fixed and the same s, R346 had 1.04 × 10⁻¹⁶ (asserted in the check). The portal's α term tightens it by about 2 %, the gluon one loosens it by about 3 %.
- s is an open input. With s = 0.093 the portal E3/Cs bound is 1.06 × 10⁻¹⁶ and R/a is about -390.
- Flambaum and Mansour 2025 give (3.2 ± 3.5) × 10⁻¹⁷ per year for Λ_QCD from the clock data, the same figure as the x row (as reported by the second review).
- Dent, Stern and Wetterich already give the tied ratio of two drifts for this case (μ against α, -325, eq. 58); R/a here is the same kind of statement for the E3/Cs ratio.
- **To win**, against today's E3/Cs result, an α measurement centred on zero needs an error below 1.2 × 10⁻¹⁹ per year, a factor 2.1; with today's central value the α bound is 2.8 times weaker. Over the range of r_h the α bound runs from 1.2 to 4.6 × 10⁻¹⁶; the winner does not change.
- **Prediction of the theory (not of STO).** If both drifts are detected: R/a = -410, range -180 to -650; a and R have opposite signs. Refuted by: same signs, or a size outside this range by more than the measurement errors. This sign and ratio belong to the portal only.
- **Already testable one way (portal).** E3/Cs with the link predicts d ln α/dt = (7.6 ± 8.3) × 10⁻²⁰ per year (1σ, central c). A measurement a ± σ_a is in 2σ tension if |a - 7.6 × 10⁻²⁰| > 2 √(σ_a² + (8.3 × 10⁻²⁰)²). Today's 1.8(2.5) × 10⁻¹⁹ agrees. For a very precise a, the allowed interval is -0.9 to +2.4 × 10⁻¹⁹; over r_h the upper end runs from 1.5 to 5.4 × 10⁻¹⁹ and the lower end from -0.6 to -2.0 × 10⁻¹⁹.
- The lunar clock (R342) gives x < 3.6 × 10⁻¹⁴, far weaker.

**Oscillating field (dark matter), kept apart.** For oscillation much slower than the particle masses, the same ratio holds between the amplitudes, δα/α = c δ ln(v/Λ), at each instant. None of the drift numbers above applies. Amplitude limits are frequency by frequency and were not recast here.

## F04 · Fifth force and naturalness

Set d = d ln v/d(κφ), κ² = 4πG, so |d| = A/(κ m_h²). Couplings in Damour and Donoghue's sense: d_mq = d, d_g = 2d/9, d_e = 0.0018 d.

- **Published (2010, older free-fall data):** d² < 4.0 × 10⁻¹⁰ (their eq. 107, long range).
- **Newer data, converted, no new fit:** STO's N2, from MICROSCOPE, says v/Λ follows the potential at less than 2.5 × 10⁻¹² per unit. Here that rate is (7d/9) × 0.260 d (0.260 d = Earth's universal coupling, taken as the nucleon's with s = 0.048; with 0.093 it is 0.295 d and |d| < 3.3 × 10⁻⁶). So |d| < 3.5 × 10⁻⁶, or A < 1.6 × 10⁻¹¹ eV, for range much longer than the Earth. The α charge is neglected (d_e is tiny). N2 itself was not rechecked. The conversion assumes no screening (see Brax and Burrage 2021, arXiv:2101.10693, opened by the second reviewer; that reviewer's derivation finds the bare A-only potential quadratic, so screening would need further terms). MICROSCOPE final η(Ti,Pt) = [-1.5 ± 2.3 ± 1.5] × 10⁻¹⁵ was opened.
- **Drift ceiling (proved here from the premises).** For a canonical field with its energy in dark energy, κφ̇ = √(1.5 Ω (1+w)) H₀. With Ω = 0.7, H₀ = 70 and |d| at the limit: x < 2.0 × 10⁻¹⁶ √(1+w) per year. So a portal drift near the clock bound 10⁻¹⁶ is possible only for d near the free-fall limit and 1+w not small (about 0.25 or more).
- **Fine-tuning (portal).** Loops give the scalar a mass of order A (times a logarithm and a loop factor); Piazza and Pospelov call A ≲ m_φ natural, and note that with natural A ≃ m_φ the free-fall bounds "are easily evaded" (sec. III; they treat an oscillating field, not a slow drift). At tree level the minimum is stable only if the bare m_φ² exceeds A²/(2λ). A linear drift over about 7 years of data needs m_φ well below 3 × 10⁻²⁴ eV (about ħ/T). Natural then means |d| ≲ 7 × 10⁻¹⁹ and x ≲ 4 × 10⁻²⁹ per year: **invisible**. A drift near 10⁻¹⁶ needs A about 10⁻¹¹ eV (0.8 × 10⁻¹¹ for 1+w = 1, more for smaller 1+w), so A is at least 10¹² times the mass, and the bare mass squared must cancel A²/2λ to about one part in 10²⁵ to 10²⁶ or finer. Loops alone, of size about A²/16π², would still need a cancellation of about 10²² or more. This is a fine-tuned, not a natural, model. (Order-of-magnitude reading of the naturalness condition.) The Higgs mass tuning comes on top.

## F05 · What it means for STO

**The link is not STO's own.** By R345's counting rule, d ln α = c d ln(v/Λ) follows from fixed high-energy couplings plus Standard Model thresholds, a hand-set choice with no STO postulate; dropping any postulate leaves it. It was published in 2008. It counts against N1's "α fixed" at the 0.2 to 0.3 % level (central estimates), and that should be said in STO's text. Naming an example is choice C11 in [R347/LIST.md](../R347/LIST.md); P186 now names both examples.

**For the letter.** The question "is there a theory?" is answered: yes. The open question is whether the slow-drift version is worth anything given the tuning. New text: [letter-2.md](letter-2.md). Not sent.

**Verdict against the plan's fail condition.** The contradiction with N1 is stated; the link is not presented as STO's.

**Weakest steps.** (1) The light-hadron part of α, which also sets the whole gluon-case shift. (2) The tuning argument uses a naturalness estimate, not a loop calculation. (3) The free-fall conversion reuses STO's N2 number. A relaxion-type potential, which treats naturalness differently, was not tested for a slow drift. "No model with exactly fixed α" comes from a short search.
