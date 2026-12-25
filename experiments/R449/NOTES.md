# R449: the drift ceiling for a quadratic coupling and an oscillating field

[Plan](PLAN.md), [check](check.py). Units ħ = c = 1, M = reduced Planck mass, u = ln(v/Λ_QCD). Worker notes, reviewed once ([review](review.md)); corrections at the end, not read again. No simulation, no literature search, no novelty claim.

## Verdict

- **A ceiling exists in both cases. The plan's fail test does not trigger.** For any u(φ) of one canonical field
  |du/dt| = |du/dφ|·|φ̇| ≤ β_max H₀ √(6 Ω_φ),
  with β = M du/dφ taken at today's field value, which is what free fall bounds. It does not depend on m or C. For β_max = 1.92×10⁻⁶ it is 5.6×10⁻¹⁷ per year at Ω_φ = 0.03 (0.54 of N5) and 1.0×10⁻¹⁷ at Ω_φ = 10⁻³ (0.10 of N5).
- The premises are the same kind as for a rolling field: a free-fall bound, a density bound Ω_φ, the local field equal to the cosmic one, and no screening.
- **STO N12.** The two clock numbers are reproduced. The free-fall remark is only partly reproduced: the excess depends on m, from about 6 at the lower edge to about 1 at the upper edge.
- With free fall added, the drift inside the N12 window is at most about 0.31 of N5. So the lower edge does not saturate the clock bound at any phase that free fall allows.

## Premises

1. One real scalar, ρ_φ = φ̇²/2 + V with V ≥ 0, hence φ̇² ≤ 2ρ_φ = 6 Ω_φ H₀² M².
2. α and Yukawas fixed. Composition pattern and N2 as in [R348](../R348/NOTES.md): |d| < 3.5×10⁻⁶, d = d ln v/d(κφ), κ² = 4πG. Then u = (7/9) ln v and κφ = φ/(√2 M), so β = 7d/(9√2) and β_max = 1.92×10⁻⁶. This is R432's δ sin θ = 4.93×10⁻⁶ times 7/18.
3. du/dΦ = 2 f_E β² (f_E = d ln m_Earth/du). N2 = 2.5×10⁻¹² and β_max give f_E = 0.337.
4. The field near the Earth and its rate equal the cosmic values: no clustering (m ≪ 10⁻²³ eV), no screening.
5. H₀ = 67.4 km/s/Mpc = 6.89×10⁻¹¹ per year = 1.44×10⁻³³ eV; Ω_m = 0.315. N5 = 1.04×10⁻¹⁶ per year.
6. N12 only: δv_rec = 1 %, ξ = 3/2, share x ≤ 3 % (imported by STO), hence C ≥ 0.25 and Ω_φ ≤ 0.0095.

## A. Quadratic coupling u = Cφ²/(2M²)

### Drift

With φ = A cos(mt + δ), θ = mt + δ and ū = CA²/(4M²):

- u = ū (1 + cos 2θ), du/dt = −2mū sin 2θ.
- A²/M² = 6 Ω_φ H₀²/m², so ū = (3/2) C Ω_φ H₀²/m² = C ρ_φ/(2m²M²).
- Drift amplitude 2mū = **3 C Ω_φ H₀²/m**. The field period is 2π/m; the period of u is π/m.
- From the onset in the matter era, Ω_φ = Ω_m ξ² δv_rec/(3C). So the amplitude is Ω_m ξ² H₀² δv_rec/m, free of C. This is N12's (1+z_osc)³ rule.

In the window m/H₀ = 5×10³ to 3.5×10⁴, and the period of u is 8.9×10⁶ to 1.3×10⁶ years. (The task's estimate of 10⁵ to 10⁶ years was low.) Over a clock campaign or MICROSCOPE the field is a snapshot at one phase θ. There is no average over the oscillation.

### Free fall

A body has d ln m_A/dφ = f_A Cφ/M². The Earth sources δφ = −f_E Cφ M_E/(4πM² r) for mr ≪ 1. Hence a_A/g = 2 β_A β_E with β_i = f_i Cφ/M, and

    η = 2 Δf f_E β_eff²,   β_eff = Cφ/M,   β_eff² = 2C u(t_now),   du/dΦ = 4 f_E C u(t_now).

It uses u at today's phase, not ū.

### Ceiling

du/dt = β_eff φ̇/M. Free fall gives |β_eff| ≤ β_max and premise 1 gives the rest. In terms of ū: (du/dt)² = 4m² u_now (2ū − u_now) ≤ 8m² ū u_now, and u_now ≤ β_max²/(2C). C and m cancel.

The task suggested du/dt ≤ 2m η/(C …), which depends on m and C. That form puts ū into η. It is not right for a snapshot: at a given phase du/dt = 2m u_now |tan θ|, and u_now alone does not bound it.

### N12 window, C = 0.25 (the most lenient allowed C)

Onset from H(z) = m/1.5 with radiation, as STO does. β_amp = CA/M.

| m [eV] | m/H₀ | period of u [yr] | peak u today | drift amplitude [/yr] | /N5 | β_amp/β_max (rms) | peak du/dΦ / N2 | largest drift allowed by free fall, /N5 |
|---|---|---|---|---|---|---|---|---|
| 7.40×10⁻³⁰ | 5149 | 8.9×10⁶ | 2.9×10⁻¹⁰ | 1.04×10⁻¹⁶ | 1.00 | 6.3 (4.4) | 39 | 0.31 |
| 1×10⁻²⁹ | 6955 | 6.6×10⁶ | 1.6×10⁻¹⁰ | 7.8×10⁻¹⁷ | 0.75 | 4.7 (3.3) | 22 | 0.31 |
| 3×10⁻²⁹ | 20866 | 2.2×10⁶ | 2.0×10⁻¹¹ | 2.9×10⁻¹⁷ | 0.28 | 1.6 (1.2) | 2.7 | 0.27 |
| 5.08×10⁻²⁹ | 35310 | 1.3×10⁶ | 7.5×10⁻¹² | 1.8×10⁻¹⁷ | 0.18 | 1.01 (0.71) | 1.01 | 0.18 |

For r = β_amp/β_max > √2 the largest allowed drift is β_max H₀√(6Ω_φ) · √(1 − 1/r²). The last column is about 4 % above 0.30 because STO's onset with radiation gives Ω_φ = 0.0103 to 0.0125 rather than the nominal 0.0095.

Larger C makes free fall harder: β_amp ∝ √C at fixed δv_rec.

### The three N12 statements

| Statement | Result |
|---|---|
| "The lower edge saturates the clock drift bound" | Reproduced as envelope arithmetic (7.4×10⁻³⁰ eV). Not attainable once free fall is applied: the drift there is then ≤ 0.31 N5. |
| "0.18 of the bound at the upper edge" | Reproduced (0.176) with STO's switch including radiation. The pure matter formula gives 0.13. |
| "free fall 3 to 6 times above N2, uncertain by a factor of a few" | Partly. As a ratio of **couplings** at the lower edge it is 4.4 (rms) to 6.3 (peak). In N2's own unit (du/dΦ ∝ coupling²) that is 20 to 39. The ratio falls as 1/m and is about 1 at the upper edge. It is not one number for the window. |

### What free fall does to the window

It does not close it. At mass m only phases with |cos θ| ≤ 1/r pass: 10 % of uniformly spread phases at the lower edge, all of them at the upper edge (marginally, r = 1.01). θ is fixed by m, so near the lower edge the allowed masses form narrow bands. The phase was not computed. In the allowed bands the drift is below the ceiling, so the clock bound no longer sets the lower edge.

## B. Linear coupling, oscillating field u = β φ/M

u = u_a cos θ, u_a = β√(6Ω_φ) H₀/m = β√(2ρ_φ)/(mM). du/dt = −m u_a sin θ, so |du/dt| ≤ β_max H₀√(6Ω_φ). The mean over a period is zero; over much less than a period it looks steady.

| Ω_φ | ceiling [/yr] | /N5 |
|---|---|---|
| 0.03 | 5.6×10⁻¹⁷ | 0.54 |
| 0.0095 | 3.2×10⁻¹⁷ | 0.30 |
| 10⁻³ | 1.0×10⁻¹⁷ | 0.10 |

The ceiling is below N5 for Ω_φ < 0.10.

Amplitudes at β_max and Ω_φ = 0.03, scaling as (1+z)^(3/2):

| m [eV] | period [yr] | u_a today | at z = 0.14 | at z = 2 | Oklo limit 4×10⁻⁹ |
|---|---|---|---|---|---|
| 10⁻³⁰ | 1.3×10⁸ | 1.2×10⁻⁹ | 1.4×10⁻⁹ | 6.1×10⁻⁹ | met at any phase |
| 10⁻²⁷ | 1.3×10⁵ | 1.2×10⁻¹² | 1.4×10⁻¹² | 6.1×10⁻¹² | met |
| 10⁻²⁴ | 131 | 1.2×10⁻¹⁵ | 1.4×10⁻¹⁵ | 6.1×10⁻¹⁵ | met |

Quasars (5.3×10⁻⁶, z to 4.2) are met by far. If the onset is after recombination, the frozen value is u_a (1+z_osc)^(3/2) ≈ 9.7×10⁻⁷, nearly independent of m: below the CMB limit 1.9×10⁻² and below the quasar limit.

### Which is stricter for the drift today

| m [eV] | stricter |
|---|---|
| ≲ H₀ (1.4×10⁻³³) | not oscillating; the rolling-field analysis (R448) applies |
| H₀ to about 6.5×10⁻³¹ | Oklo can be stricter than the ceiling, depending on the phase. Above 6.5×10⁻³¹ it cannot bite |
| 6.5×10⁻³¹ to about 1.3×10⁻²³ | free fall with density (the ceiling), for Ω_φ < 0.10. N5 is weaker |
| ≳ 1.3×10⁻²³ | period under 10 years: N5's linear-drift fit does not apply; oscillation searches are needed |

The density bounds for ultralight fields depend on m (from memory: per cent level around 10⁻³⁰ to 10⁻²⁵ eV, all of the dark matter allowed above about 10⁻²³ eV). The table assumes Ω_φ < 0.10 where it says "ceiling".

## Loopholes

- **Screening by matter** (quadratic coupling; Hees et al. 2018, from memory). δφ/φ ≈ −2 f_E C Φ_Earth, so it matters for C of order 2×10⁹, not for C near 0.25. For very large C the local field differs from the cosmic one, differently on the ground and in orbit. C < 0 gives anti-screening. Not solved.
- **Cosmic matter** shifts m²: at C = 0.25 by about 2 % at recombination. Larger C changes the onset.
- **Clustering** at m ≳ 10⁻²² eV raises the local density and so the local ceiling.
- **Other couplings** can cancel the composition dependence and lift β_max. A negative potential or a non-canonical field breaks φ̇² ≤ 2ρ_φ. A second field can separate free fall from the drift.
- R348's strange-quark range moves β_max by a few per cent (|d| < 3.3×10⁻⁶).

## Not checked

- N2, the composition charges and the 3 % share were taken from the repository and STO, not from papers.
- The exact late-time envelope and phase of the free field in ΛCDM with radiation (STO's ξ = 1.51 to 1.55).
- The reviewer's own free-fall estimate (SIRA V185, M187) was not read; its charge 0.083 is not reproduced here.
- Big bang nucleosynthesis, oscillation during recombination, perturbations.
- No literature search; prior art for this ceiling was not looked for.

## Corrections after review (coordinator, 2026-12-25)

The [review](review.md) confirmed the algebra and the portal numbers ([its check](review_check.py), with an exact free-field integration). Accepted changes:

1. **The label "f_E = 0.337" is the total charge c + f_E** for the portal (2/7 + 0.048). The note never stated c. STO's N12 leaves it open. Both cases, lower edge to upper edge of the window:

| Quantity | portal (c = 2/7) | Λ/M_Pl fixed (c = 0) |
|---|---|---|
| coupling over the free-fall limit, peak | 6.3, 4.7, 1.6, 1.0 | 2.4, 1.8, 0.62, 0.38 |
| du/dΦ over N2, peak | 39, 22, 2.7, 1.0 | 5.6, 3.1, 0.38, 0.14 |
| largest drift after free fall, in units of N5 | 0.31, 0.31, 0.27, 0.18 | 0.77, 0.70, 0.28, 0.18 |
| ceiling for a linear oscillating field, Ω_φ = 0.03 | 5.6 × 10⁻¹⁷ | 1.5 × 10⁻¹⁶ |

2. **Upper edge.** "Essentially all phases pass" should read "about 93 %".
3. **STO's "3 to 6 times above N2".** Not a like-for-like comparison: STO's reviewer used a charge of 0.083 and spoke of the coupling. Fair wording: STO marks the equivalence-principle bound "not computed, and not shown to pass". Our estimate, for the portal: the coupling is up to 6 times over the limit at the lower edge (du/dΦ up to 39 times N2), falling to about 1 at the upper edge; with Λ/M_Pl fixed the factors are 2.4 and 0.38. Phases near a zero of the field pass.
4. **H₀.** This note uses 67.4 and R448 uses 70; the numbers differ by about 4 %. The Earth-charge correction of R448 (0.081 with binding) was not propagated here.
5. "For any u(φ)" needs V ≥ 0 and a stated c.

*Note from the second ledger (2026-12-25, [LEDGER-2](../R453/LEDGER-2.md)):* [R454](../R454/NOTES.md) replaces 0.77 by 0.62 and "about 93 %" by 76 % (84 % with the induced mass, [R459](../R459/review.md)).
