# R473: an attempt to rescue STO's linear scenario

2026-12-25. One worker (defence side), not reviewed. [Plan](PLAN.md), [check](check.py). STO read only, by `git show`/`grep` at `1e99ddb4889c7d97223ec4f6ae617697d73b9d93`. No new physics claim, no novelty claim. **Reviewed once ([R478](../R478/review.md)): the fit and the headline hold; one row downgraded. See the end.**

## Verdict

**No rescue stated in STO works. The finding of session 65 is not narrowed.** For a linear coupling with STO's premises (N1) and no screening, the two parameters (d_g, d_h) together allow |Δu/Δφ| up to **5.4×10⁻⁵** per reduced Planck mass (each limit taken as |central| + 2σ), or **3.1×10⁻⁵** in a joint χ² fit (Δχ² = 4). N4 takes 2×10⁻², N10 needs at least 2.6×10⁻². The one thing not decidable from the text is an interaction of the field with a hidden medium that STO does not specify.

## Rescues

| Rescue | Verdict | What STO says | Number |
|---|---|---|---|
| R1. The field decays, so nothing is left today | **Fails** | N9: "A field that also decays can carry a shift of 10⁻² … if its lifetime lies between about 3.7×10⁵ and 8.2×10⁸ years". `core_numbers.py`: the *amplitude* falls as `exp(-Gamma (t - t_rec)/2)` | Decay empties the cosmic oscillation. The force between Sun and test body is exchange of the field and depends on the coupling, not on the amplitude. A linear coupling has the same slope at every field value |
| R1b. Settled at a minimum with du/dφ = 0 | **Fails** (leaves the scenario) | N8: "N9 to N11 hold for a linear coupling only" | A vanishing slope is the quadratic case N12 |
| R1c. The decay channel screens the force | **Fails** | N11: "an invisible decay into a hidden sector with a coupling not suppressed by M_Pl" | Assuming a (μ/2)φχ² coupling (ours), the loop changes the mass at momentum 1/AU by δm²AU² ≤ 10⁻²⁰, even for Γ = m |
| R2. A heavier field, range below 1 AU | **Fails** | N9: "(m = H_rec)". N11 covers masses from H_rec to 0.1 per year | H_rec = 3.4×10⁻²⁹ eV (range 4×10¹⁰ AU). The top mass, 2.1×10⁻²⁴ eV, has range 6×10⁵ AU. A range below 1 AU needs 6×10⁵ times more. At that mass N10's floor gives d > 10⁹ and MICROSCOPE (Earth) needs \|α_E\| < 2×10⁻²¹ |
| R2b. The "lifetimes" pin or free the mass | **Fails** | They are decay times 1/Γ (5.6×10⁻²⁹ to 2.5×10⁻³² eV), not 1/m. The mass is set separately, m ≥ H_rec | — |
| R3. Environment-dependent mass or screening by the hidden sector | **Not decidable from the text**; no rescue is stated | No screening, chameleon or environment dependence is given for this field in the files searched. The one "screened" (theory.md, limits of E8) concerns the universal scale share and light. N11 gives no particle, coupling or density | It would need m_eff ≥ 1.3×10⁻¹⁸ eV in interplanetary space |
| R3b. The hidden-sector energy changes α_Sun | **Fails** | N10: the products are "something invisible" | α_Sun = d ln m_Sun/dφ is a property of the matter couplings. No coupling of the products to matter is given |
| R3c. The scalar λ, which "escapes N2 to N5" (G2) | **Fails** (another field) | G2: "λ has no composition-dependent charge" | A common factor of all masses does not move v/Λ |
| R4. A further coupling gives room to tune both sources | **Fails** | N1: "α fixed and every fermion mass following v" | d_me = d_m̂ = d_δm = d_h, d_e = 0. Two parameters, two sources with different charge. N1's induced α (1.9×10⁻³ of the change of v) is too small to matter (our order-of-magnitude estimate, not in check.py) |
| R5. The Sun-potential clock test is already in the text, and passed | **Fails**; it excludes too | bridges.md N5 table: "Yb⁺ against Cs clocks, coupling to potential \| < 1.0 × 10⁻⁶ per unit potential"; used in L9, not applied to N4 or N9 | With the Sun's charge and the text's TC2 formula: 2.2×10⁻⁵ at the N4 point, 22 times over |
| R6. STO already flags the scenario as closed | **Fails** | review.md: "It is allowed only for a field that decays invisibly within a window of lifetimes, with a minimum coupling, a tuned universal coupling and a hidden sector (N9 to N11)." theory.md table: "allowed for lifetimes 0.37 Myr to 0.8 Gyr" | — |

Nearest thing in STO to a warning: L15, "the charges of source and probe must be small"; README, a field with an independent scale "is a fifth force". Neither is applied to N4 or N9 to N11. N3 applies the Earth-source rate in the Sun's potential, which assumes equal source charges.

## The two-parameter fit

q = d_h − d_g, g = α_E = d_g + q Q_E, α_Sun = g + q (Q_Sun − Q_E), with Q_Sun − Q_E = −0.0278.

| Limit | Constrains |
|---|---|
| MICROSCOPE Ti–Pt, Earth source | g q ΔQ(Ti,Pt) |
| Eöt-Wash Be–Ti, Be–Al, Sun source | α_Sun q ΔQ |
| Lunar laser ranging, Sun source | α_Sun q (Q_E − Q_Moon) |

The first forces g ≈ 0, the others force α_Sun ≈ 0; both hold only if q ≈ 0. Four measurements, two parameters.

| Data | max \|d_q\| | max \|Δu/Δφ\| = \|d_q\|/√2 |
|---|---|---|
| all four, LLR of Viswanathan (joint χ²) | 4.5×10⁻⁵ | 3.1×10⁻⁵ |
| all four, LLR of Williams (joint χ²) | 4.5×10⁻⁵ | 3.2×10⁻⁵ |
| MICROSCOPE + Be–Ti | 5.9×10⁻⁵ | 4.1×10⁻⁵ |
| MICROSCOPE + LLR | 7.6×10⁻⁵ | 5.4×10⁻⁵ |
| hard limits \|central\| + 2σ | 7.6×10⁻⁵ | 5.4×10⁻⁵ |

At the edge of the joint region d_g ≈ −3.6×10⁻⁶ and d_h ≈ 4.1×10⁻⁵ (or the mirrored sign). This agrees with R468's "about 6×10⁻⁵".

## What remains open

- A field whose effective mass near the Sun is large. STO does not describe one. It would be a new assumption, and it would have to be rechecked at recombination too.
- With N10's energy floor at m = H_rec, a decaying field could still carry a shift of up to about 2×10⁻⁵ (hard limit; 1.2×10⁻⁵ joint). That is above N7's free-field 2.3×10⁻⁶ and far below 10⁻². The finding excludes the percent-level shift, not every decaying field. N9 alone, a statement about drift, is untouched.
- The quadratic case N12 is not covered. STO says its equivalence-principle bound is not shown to pass.
- Charges, compositions and binding coefficients are as in R468.
- "Not stated" rests on keyword searches of docs/ (without material-time), proofs/, README.md and FINDINGS.md, and on reading the passages found. SIRA and EUREKA notes cited by STO were not opened.

## After review (coordinator, 2026-12-25)

The [review](../R478/review.md) found every checked quote in place and reproduced the fit ([check](../R478/check.py)): 3.15 × 10⁻⁵ (joint) and 5.39 × 10⁻⁵ (hard limits). One change:

**Rescue R1c is "not decidable", not "fails".** The vacuum loop of an assumed coupling to decay products is negligible, but the effect of the decay products as a medium was not computed, and perturbation theory does not apply at the needed amplitude. It joins R3: a hidden sector that STO does not specify, including the field's own decay products, is not covered.

Also: "a shift up to about 2 × 10⁻⁵ survives" should read "these limits do not exclude a shift up to about 2 × 10⁻⁵"; no consistent model of it is shown. The headline is unchanged.
