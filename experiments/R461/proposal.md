# R461 · Proposal: two passages for STO

**This is a proposal only. Nothing has been applied to STO. The owner decides whether any of it is used.**

Target text: STO `docs/theory.md` at 7769ac93337df7f760710567a1872e1894dc2073, read only. Drafted 2026-12-25. No new physics claim, no novelty claim. Passage B rests on [R454](../R454/NOTES.md), which is **not yet reviewed** (review planned as [R459](../R459/PLAN.md)). Do not apply B before that review.

## A. The ceiling

### Passage

> **A ceiling from free fall and the expansion (known physics).** If the drift of ln(v/Λ_QCD) today is carried by one light canonical field, unscreened and with a range beyond the Earth's radius, N2 and the expansion together cap it at 2.3 × 10⁻¹⁶ √(Ω_φ(1 + w_φ)) per year for a Higgs-portal coupling (c = 2/7, where c says how Λ_QCD moves against M_Pl, which this text does not fix), and at 4.9 × 10⁻¹⁶ √(Ω_φ(1 + w_φ)) per year if the field moves v alone (c = 0). With the field as the dark energy (Ω_φ = 0.7), the cap allows a drift at N5's 1.04 × 10⁻¹⁶ per year only if 1 + w₀ > 0.30 (portal) or 0.065 (v alone). The method is in print: Wetterich 2002 (hep-ph/0203266) has the relation for α, and Dent, Stern and Wetterich 2008 (arXiv:0809.4628) give 3.3 × 10⁻¹⁶ per year for v against a unified scale, which is 2.6 × 10⁻¹⁶ for v/Λ_QCD (1σ, with the free-fall data of that time); the numbers here are from EUREKA R448 and R452, outside this repository. It gives no limit from the Earth if c is near −0.081 (minus the Earth's own charge), it says nothing about screened fields, and this text commits to no field.

### Placement

In "What the proofs change", bullet "O6 has measured bounds (N2, N5)", as a new indented paragraph before "**O6, the bounds in one table**". It follows this sentence:

> "A measurement above these numbers would not by itself end O6: it would be the effect O6 describes, and would replace the bound."

That sentence stays true for O6. The new passage adds that, under its premises, a drift above the cap would break one of those premises. The owner should check that the two read well together. It does not fit inside row N5, which is a table cell.

### Register line (STO `FINDINGS.md` style)

> **2026-12-25 · STO-CEIL-01 — A ceiling on the present drift of ln(v/Λ_QCD) from free fall and the expansion, for one light field. KNOWN PHYSICS, proposed, not externally reviewed.** Base 7769ac93337df7f760710567a1872e1894dc2073. Source records: EUREKA [R448](https://github.com/clickbytes/EUREKA/blob/main/experiments/R448/NOTES.md), [R450](https://github.com/clickbytes/EUREKA/blob/main/experiments/R450/NOTES.md), [R452](https://github.com/clickbytes/EUREKA/blob/main/experiments/R452/NOTES.md), reviewed in [R456](https://github.com/clickbytes/EUREKA/blob/main/experiments/R456/review.md). Statement: at most 2.3 × 10⁻¹⁶ (c = 2/7) or 4.9 × 10⁻¹⁶ (c = 0) times √(Ω_φ(1 + w_φ)) per year, if the field is unscreened and long-ranged; not computed in `proofs/`; no bound in N2 or N5 changes. Open: c is not fixed, and there is no limit from the Earth near c = −0.081.

The ID "STO-CEIL-01" is a placeholder.

### Premises a reader must accept

1. One real field with a canonical kinetic term carries the whole drift of ln(v/Λ_QCD).
2. No screening. The range is much longer than the Earth's radius (mass below about 3 × 10⁻¹⁴ eV). The local field and its rate are the cosmic ones.
3. α and Yukawa couplings are fixed.
4. d ln Λ_QCD/dφ against M_Pl is a stated multiple c of du/dφ, the same for all matter (u = ln(v/Λ_QCD)).
5. Flat FRW with general relativity. No other component has ρ + p < 0.
6. N2 holds as read, with the Earth's charge counted with nuclear binding and without the strange quark.
7. For the thresholds: the field is all of the dark energy, Ω_φ = 0.7, H₀ = 70 km/s/Mpc.

### Numbers and sources

| Number | Source |
|---|---|
| 2.3 × 10⁻¹⁶ (2.29), 4.9 × 10⁻¹⁶ (4.87) per year | [R448](../R448/NOTES.md) correction 1; [R453](../R453/NOTES.md) row 15 |
| c = 2/7 portal, c = 0 v alone | R448 premise P3 and table; R453 row 14 |
| 1 + w₀ > 0.30, 0.065; Ω = 0.7 | R448 correction 1; R453 row 17 |
| 1.04 × 10⁻¹⁶ per year | STO N5; R453 row 19 |
| 0.081 | R448 correction 1; R453 row 11 |
| 3.3 × 10⁻¹⁶ (1σ), 2.6 × 10⁻¹⁶ | [R450](../R450/NOTES.md) section 3; checked in [R456](../R456/review.md) |
| 3 × 10⁻¹⁴ eV | R448 premise P4 and correction 4 |

Not in the passage: the gluon case (c = −1: 1.45 × 10⁻¹⁶, threshold 0.74; R448 correction 1). With the strange quark the portal value is about 2.1 × 10⁻¹⁶ (R448 correction 2).

### What a hostile reader would attack

- **c does all the work and STO does not fix it.** The limit changes with c and vanishes from the Earth near c = −0.081. Closing that case with the Sun as source is from memory only (R448 correction 5).
- **The field is an assumption added to STO.** O6 is stated in a two-origin model, not for a canonical scalar with no screening. The free fields of N7 and N12 are examples, not a commitment.
- **The numbers are not from `proofs/`.** The Earth's charge and the nuclear model behind N2 were not re-sourced (R453 row 11). The 2008 paper supports the method and the portal case, not our coefficient: it uses older data, another confidence level and w ≤ −0.9. Symbols also clash: c is elsewhere the speed of light.

## B. (NOT READY: see the coordinator's note at the end.) N12, the free-fall sentence

**Pending review R459.** All new numbers here are from unreviewed worker notes.

### Current text (exact, two places in row N12)

Place 1:

> The lower edge saturates the clock drift bound; inside the window the drift today is 0.18 of the bound at the upper edge; the quasar bound holds by a factor 128.

Place 2:

> **Not computed, and not shown to pass:** the equivalence-principle bound (an order-of-magnitude estimate by the reviewer puts it 3 to 6 times above N2's bound, uncertain by a factor of a few; SIRA M187), oscillation during recombination,

### Proposed text

Place 1 is replaced by:

> Inside the window the envelope of the drift falls from the clock bound at the lower edge to 0.18 of it at the upper edge, and the quasar bound holds by a factor 128. Free fall (N2) removes phases (EUREKA R454, outside this repository; pending review R459): for C = 0.25 and a Higgs-portal coupling (c = 2/7, as above) about 10 % of evenly spread phases pass at the lower edge and 76 % at the upper edge, and with c = 0, where v alone moves, 21 % and all. Where a phase passes, the drift today is at most 0.31 (c = 0: 0.62) of the clock bound, so the clock bound does not set the lower edge. The phase today cannot be predicted from these premises, so free fall removes a fraction of cases, not a set of masses, and the two tests give no sharp lower edge.

Place 2 becomes (the free-fall item and its estimate are removed, the rest is unchanged):

> **Not computed, and not shown to pass:** oscillation during recombination,

If A is not adopted, "(c = 2/7, as above)" must define c: "how Λ_QCD moves against M_Pl, which this text does not fix".

### Premises a reader must accept

1. N12's field: δv = Cφ²/(2M_Pl²), V = m²φ²/2, frozen and then free in flat ΛCDM with radiation; H₀ = 67.4 km/s/Mpc, Ω_m = 0.315.
2. "δv_rec = 1 %" means the frozen value.
3. N2 = 2.5 × 10⁻¹² and the Earth's charge 0.081. No screening. The local field and its rate are the cosmic ones.
4. A stated c. STO fixes none.
5. C = 0.25, the smallest allowed. Larger C lets fewer phases pass.
6. "Fraction of phases" states ignorance of the phase. No theory gives it as a probability.
7. The field's own density (about 1 %) is not fed back into the expansion rate.

### Numbers and sources

| Number | Source |
|---|---|
| About 10 % (9.7 %) and 76 % (c = 2/7); 21 % and all (c = 0) | [R454](../R454/NOTES.md) verdict and tables |
| 0.31 and 0.62 of N5 (largest in the window) | R454 verdict and tables |
| 0.18 at the upper edge; lower-edge envelope at the clock bound (1.02) | current N12 text; R454 table; [R449](../R449/NOTES.md) |
| factor 128 | current N12 text, kept unchanged, not rechecked here |
| 0.081, 2.5 × 10⁻¹² | [R453](../R453/NOTES.md) rows 10, 11 |

Differences between notes. At the lower edge itself the portal drift is 0.30; 0.31 is the largest in the window (R454 table). R456 M1 prints 0.61 for c = 0, while R453 row 39 and R454 give 0.62; 0.62 is used. R449's "about 93 %" at the upper edge used the older Earth charge 0.048 and is replaced by R454's 76 %.

### What a hostile reader would attack

- **The row still prints a window with a lower edge.** 7.4 × 10⁻³⁰ eV comes from the drift envelope. With free fall some phases pass below it (about 1.4 % portal, 2.9 % c = 0 at 10⁻³⁰ eV), and the next limit seen, from quasars near 6 × 10⁻³¹ eV, is only at envelope level (R454). The owner may want "allowed masses" reworded too; this proposal does not do that.
- **A fraction of phases is not a probability.** The phase is fixed by m and the cosmology. It is only too sensitive to compute from these premises.
- **Unreviewed, and tied to choices.** R454 has had no second reader. The result depends on c, on the Earth's charge, on C and on no screening. The row's last sentence, about closing the window with a trend bound, was not rechecked with free fall included.

## Premises STO may reject

- A canonical, unscreened field as carrier of the drift (A).
- Any value of c (A and B). STO fixes none.
- Numbers from outside `proofs/`, and in B from an unreviewed note.

## Coordinator's note after review R459 (2026-12-25)

Passage B is **not ready**. The [review](../R459/review.md) confirmed the free-field numbers but found that the coupling also gives the field a mass from cosmic baryons. For the portal at C = 0.25 the fractions become about 10 % and 84 % and the envelope at the lower edge 0.89 of the clock bound; for larger C the free-field picture fails. Passage B should wait until that term is included for both couplings. Passage A is not affected.
