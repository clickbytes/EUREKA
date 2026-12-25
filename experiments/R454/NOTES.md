# R454: STO's N12 window under free fall, computed

[Plan](PLAN.md), [check](check.py). Units ħ = c = 1, M = reduced Planck mass, u = ln(v/Λ_QCD). Worker notes, not reviewed. Not blind. No new physics claim and no novelty claim. STO read at 1e99ddb4889c7d97223ec4f6ae617697d73b9d93. **Reviewed once ([R459](../R459/review.md)): the free-field numbers at C = 0.25 hold; the scaling with C does not. See the correction at the end.**

## Verdict

- **The plan's fail test triggers: give a fraction, not bands.** The phase today is a definite function of (m, H₀, Ω_m), but m t₀ = 4.9×10³ to 3.4×10⁴. A 1 % change of H₀ moves the phase by 49 to 336 rad. No stated premise fixes it.
- **C = 0.25, portal (c = 2/7):** 10 % of phases pass free fall at the lower edge, 76 % at the upper edge. Averaged over the window: 30 % (uniform in log m), 39 % (uniform in m).
- **C = 0.25, c = 0:** 21 % at the lower edge, all phases from m = 2.5×10⁻²⁹ eV upward. Window average 65 % (log m), 80 % (m).
- **Where a phase passes free fall, the drift is at most 0.31 N5 (portal) or 0.62 N5 (c = 0).** The clock bound then removes nothing and does not set the lower edge.
- **Free fall and clocks together give no sharp lower edge.** Some phases pass both at every mass examined. The fraction falls roughly as m: 1.4 % (portal) and 2.9 % (c = 0) at 10⁻³⁰ eV.

## Premises

1. STO's N12 field: u = Cφ²/(2M²), V = m²φ²/2, frozen at φ_ini, then free in flat ΛCDM with radiation. H₀ = 67.4 km/s/Mpc, Ω_m = 0.315, Ω_r = 9.1×10⁻⁵, z_rec = 1100 (STO `core_numbers.py`). The field's own density (about 1 %) is not added to H separately.
2. **What "1 %" means.** As in `quadratic_field.py`, it is the frozen value, u_ini = Cφ_ini²/(2M²) = 0.01. It is not the envelope or the value at z = 1100. At z = 1100 the computed field gives u/u_ini = 0.99 (lower edge) and 0.74 (upper edge); see the sensitivity table.
3. Free fall: N2 = 2.5×10⁻¹², f_E = 0.081 (R448 correction), c = 2/7 or 0. No screening; the local field and its rate are the cosmic ones.
4. Clocks: N5 = 1.04×10⁻¹⁶ per year on |du/dt| today.
5. "Fraction" means a phase θ uniform on the circle. That is a way of stating ignorance of the phase, not a probability given by any theory.

## Derivation

**Field.** φ'' + 3Hφ' + m²φ = 0. With χ = a^(3/2) φ this is χ_tt + ω²χ = 0, ω² = m² − (9/4)H²(Ω_Λ(a) − Ω_r(a)/3), where Ω(a) are the shares at that time. WKB gives φ = A(a) cos θ with A ∝ a^(-3/2) and θ = ∫ω dt + phase. The check integrates the full equation to today (RK4) at the five table masses. WKB started at m = 150 H agrees to 0.012 rad in phase and 0.2 % in amplitude. The computed ξ, defined by (A/φ_ini)² = (1+z_osc)⁻³ and H(z_osc) = m/ξ, is 1.516 to 1.539, inside STO's 1.51 to 1.55.

**Phase.** dθ₀/dm = t₀ (t₀ = 13.79 Gyr), so cos²θ repeats every Δm = π/t₀ = 4.75×10⁻³³ eV. That is Δm/m = 6×10⁻⁴ at the lower edge and 9×10⁻⁵ at the upper.

| sensitivity of θ₀ | 7.4×10⁻³⁰ eV | 5.08×10⁻²⁹ eV |
|---|---|---|
| per unit ln H₀ | −4.9×10³ rad | −3.4×10⁴ rad |
| per unit ln Ω_m | −1.4×10³ rad | −9.4×10³ rad |
| 1 % in t₀ | 49 rad | 336 rad |

The allowed half-width in θ at the portal lower edge is 0.15 rad, so bands would need t₀ to about 3×10⁻⁵. Even a 0.2 % age error (roughly the ΛCDM fit, from memory) is 10 to 67 rad. The field's own 1 % of the density, not fed back into H, is another shift of this kind. The values θ₀(m) printed by the check belong to one fiducial cosmology and should not be quoted as bands.

**Free fall.** β_eff = Cφ₀/M, η = 2Δf (c + f_E) β_eff², so β_eff² ≤ N2/(2(c + f_E)). This gives β_max = 1.85×10⁻⁶ (portal) or 3.93×10⁻⁶ (c = 0). Define

- u_pk = u_ini (A/φ_ini)², the peak of u today (ū = u_pk/2);
- β_amp = CA/M = √(2C u_pk), r = β_amp/β_max.

A phase passes if |cos θ| ≤ 1/r. For θ uniform, the passing fraction is 4 arcsin(1/r)/2π = (2/π) arcsin(1/r), and 1 if r ≤ 1.

**Drift.** du/dt = −m u_pk sin 2θ, with a Hubble-friction term of relative order 3H/m ≤ 6×10⁻⁴. The unconstrained amplitude is D = m u_pk. After free fall the largest drift is D if r ≤ √2, and D (2/r)√(1 − 1/r²) if r > √2. For large r this tends to β_max H₀√(6Ω_φ) (the R449 ceiling).

**Scaling with C at fixed u_ini.** φ_ini ∝ C^(-1/2). Hence u_pk, ū and D do not depend on C; r ∝ √C; Ω_φ ∝ 1/C; the ceiling for large r ∝ C^(-1/2). Raising C above 0.25 makes free fall harder and the allowed drift smaller.

**Both bounds.** For small x = |cos θ|, sin 2θ ≈ 2x, so near a field zero both conditions hold. So no mass has an empty set of passing phases. More strongly, since the ceiling after free fall is below N5, every phase that passes free fall also passes the clocks (brute-force check at 7.4×10⁻³⁰, 3×10⁻³⁰ and 10⁻³⁰ eV).

## Tables (C = 0.25)

Common to both c:

| m [eV] | 7.4×10⁻³⁰ | 10⁻²⁹ | 2×10⁻²⁹ | 3×10⁻²⁹ | 5.08×10⁻²⁹ |
|---|---|---|---|---|---|
| ū today | 1.49×10⁻¹⁰ | 8.4×10⁻¹¹ | 2.2×10⁻¹¹ | 1.04×10⁻¹¹ | 3.9×10⁻¹² |
| drift amplitude D/N5, unconstrained | 1.02 | 0.77 | 0.41 | 0.29 | 0.18 |
| Ω_φ | 0.0105 | 0.0108 | 0.0115 | 0.0121 | 0.0131 |

Portal, c = 2/7:

| m [eV] | 7.4×10⁻³⁰ | 10⁻²⁹ | 2×10⁻²⁹ | 3×10⁻²⁹ | 5.08×10⁻²⁹ |
|---|---|---|---|---|---|
| r = β_amp/β_max | 6.62 | 4.95 | 2.56 | 1.75 | 1.07 |
| phases passing free fall | 9.7 % | 12.9 % | 25.6 % | 38.8 % | 76 % |
| largest drift after free fall, /N5 | 0.30 | 0.31 | 0.30 | 0.27 | 0.18 |

c = 0:

| m [eV] | 7.4×10⁻³⁰ | 10⁻²⁹ | 2×10⁻²⁹ | 3×10⁻²⁹ | 5.08×10⁻²⁹ |
|---|---|---|---|---|---|
| r | 3.11 | 2.33 | 1.20 | 0.82 | 0.50 |
| phases passing free fall | 21 % | 28 % | 63 % | 100 % | 100 % |
| largest drift after free fall, /N5 | 0.62 | 0.60 | 0.41 | 0.29 | 0.18 |

Larger C (D is unchanged):

| c, C | phases passing, five masses | largest drift, /N5 |
|---|---|---|
| portal, 1 | 4.8, 6.4, 12.5, 18.5, 31 % | 0.15 to 0.16 |
| portal, 10 | 1.5, 2.0, 3.9, 5.8, 9.4 % | 0.05 |
| 0, 1 | 10, 14, 27, 42, 92 % | 0.32 falling to 0.18 |
| 0, 10 | 3.2, 4.3, 8.4, 12, 20 % | 0.10 to 0.11 |

Sensitivity to the meaning of "1 %": if instead u(z = 1100) = 0.01 (same phases), the lower-edge numbers change by under 1 %. At 5.08×10⁻²⁹ eV, D becomes 0.25 N5, Ω_φ 0.018, the portal fraction 59 % and the drift ceiling 0.25 N5; at c = 0 all phases still pass.

The exact D = 1.02 N5 at 7.4×10⁻³⁰ eV reproduces STO's clock edge to 2 %.

## Low masses (no edge from these two tests)

| m [eV] | portal fraction | c = 0 fraction | D/N5 | u envelope at z = 4.2 (quasar bound 5.3×10⁻⁶) |
|---|---|---|---|---|
| 7.4×10⁻³⁰ | 9.7 % | 21 % | 1.02 | 4.2×10⁻⁸ |
| 3×10⁻³⁰ | 4.0 % | 8.5 % | 2.4 | 2.4×10⁻⁷ |
| 10⁻³⁰ | 1.4 % | 2.9 % | 7.0 | 2.1×10⁻⁶ |

What else limits low masses:

- **1 % at recombination:** no limit; a lighter field is even better frozen then.
- **Density share:** Ω_φ ≈ Ω_m ξ² u_ini/(3C) does not depend on m while the onset is in the matter era, so it sets C ≥ 0.25, not a mass. STO imports the 3 % figure for 10⁻³⁰ to 10⁻²⁹ eV only; its form below that is not checked here.
- **Quasars:** the envelope grows as 1/m² and reaches 5.3×10⁻⁶ near 6×10⁻³¹ eV. This is the first other limit seen here (envelope level; the absorbers' phases are not treated).
- **Oklo** may remove more phases near 10⁻³⁰ eV (R449 quotes 4×10⁻⁹; not evaluated here).

## What to say about N12

"In the N12 window the field's phase today cannot be predicted from the stated premises, so free fall removes a fraction of cases, not a definite set of masses. For the minimal C = 0.25 with a Higgs-portal common-scale coupling (c = 2/7), about 10 % of phases pass at the lower edge and 76 % at the upper edge (with c = 0: 21 % and all). Where a phase passes, the drift today is at most 0.31 (c = 0: 0.62) of the clock bound, so the clock bound does not set the lower edge; free fall restricts it first, and only statistically: neither test, alone or together, gives a sharp lower edge."

STO's sentence "The lower edge saturates the clock drift bound" holds for the envelope (D = 1.02 N5) but not for any phase that free fall allows.

## Not checked

- N2, N5, the composition charges, c, the 3 % share and the quasar bound are taken from the repository and STO, not from papers.
- Screening, a local field different from the cosmic one, perturbations, big bang nucleosynthesis, the CMB with an oscillating field near the upper edge.
- Back-reaction of the field's density on H (it would shift the phase; amplitudes by about a per cent).
- The quadratic coupling's effect on m² from cosmic matter (R449: about 2 % at recombination for C = 0.25).
- Oklo and quasar limits with the actual phases.
- No literature search.

## Correction after review (coordinator, 2026-12-25)

The [review](../R459/review.md) reproduced every free-field number at C = 0.25 with its own integration ([check](../R459/check.py)) and confirmed the phase argument. It found one thing that must change:

**The field is not free.** The coupling u = Cφ²/(2M²) that lets the Earth source the field also gives the field a mass from the cosmic baryons, m_x² = 3qCH₀²Ω_b/a³ with q = c + 0.048. This note left it out.

| Case | Effect |
|---|---|
| C = 0.25, portal | u today is 0.88 to 0.93 of the free value. The envelope of the drift at the lower edge is 0.89 of the clock bound, not 1.02. Phases passing free fall: 10 % and 84 % (free: 10 % and 76 %). |
| C = 0.25, c = 0 | changes of about 2 % |
| C = 1, portal | envelope 0.59 of the clock bound at the lower edge; fractions 6 % and 37 % |
| C = 10, portal | the field's value at recombination is 4 % of the frozen one, so the 1 % premise fails as stated |

**In force.** For a free field the drift envelope does not depend on C. With the baryon term this fails for the portal at C = 1 and above, and the larger-C table of this note must not be used. Dark matter is not included; if the same coupling applies to it the effect is several times larger.

**Other accepted points.** STO's "the lower edge saturates the clock drift bound" is a statement about the envelope and is not an error. "Fraction" means the share of mass values that pass in any interval much wider than 4.75 × 10⁻³³ eV at fixed cosmology. "Clocks remove nothing that free fall allows" needs |c + f_E| above 0.031. R454 replaces two numbers of [R449](../R449/NOTES.md): 93 % becomes 76 % and 0.77 becomes 0.62.

**Consequence for STO's N12.** STO's own script treats the field as free. Whether the baryon term matters for STO depends on c, which STO does not fix: for c = 0 it is a 2 % effect at C = 0.25, for the portal it is 12 %. This is a point for the owner's list, not yet a proposal.
