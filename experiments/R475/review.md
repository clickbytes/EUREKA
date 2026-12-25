# R475: review of the prepared notes

2026-12-25. One independent reviewer. Checked [proposal.md](proposal.md) against R463, R465, R466, R468, R469, R470, R471, R473, R474, R478 and R479 with their closing corrections, and against `docs/theory.md` at `1e99ddb4889c7d97223ec4f6ae617697d73b9d93` (read by `git show` / `git grep` only). No program was run and no paper was opened. No new physics claim.

## Verdict

The core holds: the Sun's charge, the margin of about 10⁵, the N12 percentages, the BBN factor and the statement that STO does not fix c. **The text is not ready to paste.** Several conditions that the sources attach to the numbers were dropped.

## MUST

**Note 1**

1. **"A percent-level shift from a linear field is excluded" is too broad.** The limit is on the shift per unit excursion. It excludes a percent shift for an excursion up to about one reduced Planck mass, and N10's decaying field at any excursion (its coupling floor). A 2 % shift with an excursion of some hundreds of Planck masses is not excluded by free fall (R468: about 360 or more).
2. **"Up to about 2 × 10⁻⁵" lost its condition.** It holds for a decaying field under N10's energy bound (R478 SHOULD 1). No consistent model carrying it is shown.
3. **The decay-product caveat is missing.** In force (R478 MUST, R473 after review): a hidden sector that STO does not specify, including the field's own decay products, is not covered.
4. **"Range of at least the Earth–Sun distance" does not give these numbers.** At a range of exactly 1 AU the solar force is 0.74 of the long-range one and the limit is about 1.17 times weaker (R474, range correction; R479 does not touch it). Say "well above". STO's own masses satisfy this.
5. **The 10⁵ is at N4's 2 %.** The note does not say so where it gives the number. It also does not say why the Earth's charge is tuned (MICROSCOPE).

**Note 2**

6. **3CH₀²Σ(c + f_X)Ω_X/a³ is the mass squared, not the mass.**
7. **f_X is not defined.**
8. **The c = 2/7 percentages are for baryons only.** The note gives "dark matter does not couple" only for c = 0. If dark matter shares the coupling, the envelope at C = 0.25 is 35 to 54 % lower.

**Note 3**

9. **"1.2σ becomes about 1.4 to 1.7σ" lacks its conditions.** It needs a 1 % shift at recombination, the lower edge of the mass window, and STO's window read as 1σ (R471 M1, R469 after review). At the upper edge the factors are 1.5 to 1.8 (R469). The same arithmetic then gives about 2.0 to 2.4σ (this conversion is mine, not in a reviewed note). "The same window" is also never named.

**Note 4**

10. **"Rows that use gravity or the expansion state the c they use" is false today** (R465). Write "should state".

## SHOULD

- **Which limit to quote.** Quote 5 × 10⁻⁵ (hard limits, |central| + 2σ: 5.4 × 10⁻⁵) and give the joint fit 3 × 10⁻⁵ (3.1 × 10⁻⁵). "About 6 × 10⁻⁵" is the single-test figure, superseded by the two-parameter fit. It is true as an upper bound but weaker than what is shown. The closing note of the proposal should not be needed.
- **"The quadratic case (N12) is not affected"** reads as "passes". Write "not covered"; N12 itself says its free-fall bound is not shown to pass.
- **"No printed limit was found"**: add that the search was not exhaustive (R479).
- **Note 2**: say C > 0, and that the vacuum-energy mass is assumed cancelled (R471 SHOULD 4). Leaving that premise out entirely invites the obvious objection, even if the longer passage stays out of this proposal. Say that the lower mass edge moves.
- **Note 3**: say that N12's 3.3σ was not recomputed and cannot be rescaled (R471 SHOULD 2).
- **Note 4**: the last sentence ("Today ...") is a comment for the owner, not text for STO. `quadratic_field.py` says "Lambda_QCD fixed" without a unit; c = 0 is our reading. The proposal names no place for note 4. I suggest after the paragraph at `theory.md:59`.
- **Other places the finding touches**, for the owner: `theory.md:169` ("a larger shift in the early universe is allowed only if ..."), the figure text at line 183 ("a percent-level shift needs a field that decays invisibly") and `docs/review.md:209`. The line 183 text reads as if decay were enough.

## Holds

- Q_Sun − Q_E = 0.053 − 0.081 = −0.028: "about −0.03 (d_h − d_g)" is right.
- "About 10⁵ in η": 7.4 × 10⁴ to 1.4 × 10⁵.
- N4 assumed 0.02 per reduced Planck mass.
- Premises linear coupling, α and Yukawas fixed, mass and screening are present (subject to MUST 3 and 4).
- The robustness answer (31 to 150 without binding energy) matches R470.
- "2 % or less", "7 to 12 %", "27 to 42 %" match R463.
- "1.1 to 1.3 times" matches R471 and R469's ledger note. "Excludes nothing" and "not run through a nucleosynthesis code" are right.
- "This text does not fix c" matches R465 and R466.
- Nothing cites the withdrawn ephemeris exclusion.

## The three places, and whether one note fits all

The sentences as they stand:

- **N4** (line 153): "A 2 % shift of v/Λ since recombination with a field excursion of one reduced Planck mass needs its universal coupling (Damour and Donoghue's d_g\*) below 8.7 × 10⁻¹¹, a cancellation to 3.3 × 10⁻⁸."
- **N10** (line 159): "With N4, its universal coupling must then cancel to about 2 × 10⁻⁸. That is the full price of a percent-level shift since recombination."
- **Table row** (line 181): "allowed for lifetimes 0.37 Myr to 0.8 Gyr, coupling d > 0.026 per reduced Planck mass, universal coupling cancelled to about 2 × 10⁻⁸; decay through gravity is ~100 orders of magnitude too slow, so a hidden sector is needed"

One note should not be repeated three times. N4 stays true as a necessary condition; the note there should say "necessary, not sufficient". N10's floor is excluded at any excursion, which is the stronger statement and belongs there. The table row says "allowed", so it needs a short correction inside the cell. The full premises can stand once, at N4, with the other two pointing to it. That also fits the style better: STO appends dated sentences inside rows.

## Corrected text, ready to paste

### Note 1a, at N4

> *Noted (date): this condition is necessary, not sufficient. MICROSCOPE requires the Earth's full charge α_E = d_g + Q_E (d_h − d_g), Q_E ≈ 0.081, to be tuned to about zero. The Sun is hydrogen and helium, so its charge is then still about −0.03 (d_h − d_g), and at N4's 2 % free fall toward the Sun (torsion balance, Wagner et al. 2012, arXiv:1207.2442; lunar laser ranging, arXiv:1710.09167) exceeds its limits by about 10⁵ in η. The shift per unit field excursion must be below about 5 × 10⁻⁵ per reduced Planck mass (joint fit 3 × 10⁻⁵), against N4's 2 × 10⁻². Assumed: linear coupling, α and Yukawa couplings fixed, a range well above the Earth–Sun distance, no screening. A hidden sector that this text does not specify, including the field's own decay products, is not covered. This is our combination of published limits (EUREKA R468, R470, R473, R478); no printed limit for this case was found, in a search that was not exhaustive. The quadratic case (N12) is not covered.*

### Note 1b, at N10

> *Noted (date): this price cannot be paid. The floor d > 0.026 per reduced Planck mass is about 500 times the free-fall limit (about 5 × 10⁻⁵), whatever the field excursion, because tuning the Earth's charge to zero leaves the Sun's (see the note at N4, with its premises). For a decaying field, free fall and this energy bound together do not exclude a shift up to about 2 × 10⁻⁵; no consistent model of one is shown.*

### Note 1c, in the table row, after "so a hidden sector is needed"

> *Noted (date): the window follows from drift and decay alone. The coupling it needs for 10⁻² is excluded by free fall toward the Sun, unless the unspecified hidden sector, decay products included, screens the field (note at N4).*

### Note 2, at N12, free field

> *Noted (date): the field is treated as free. Cosmic matter adds to its mass squared 3CH₀²Σ(c + f_X)Ω_X/a³, where c = d ln(Λ_QCD/M_Pl)/du, f_X = d ln(m_X/Λ_QCD)/du for matter of kind X (about 0.048 for cosmic baryons) and u = ln(v/Λ_QCD). With baryons only and C > 0, today's envelope is lower than the free one by 2 % or less for c = 0 and C = 0.25; for c = 2/7 by 7 to 12 % at C = 0.25 and 27 to 42 % at C = 1, and the lower mass edge moves down. If dark matter shares the coupling the effect is several times larger. The vacuum-energy mass of a field coupled to v is assumed cancelled (EUREKA R463, R466, R471).*

### Note 3, at N12, nucleosynthesis

> *Noted (date): the shift at nucleosynthesis is not the one at recombination. The electron-positron plasma lowers the field during annihilation; for C = 0.25 and c = 0 the shift at nucleosynthesis is 1.1 to 1.3 times the value left afterwards. For 1 % at recombination, with the BBN window's quoted interval read as 1σ, 1.2σ becomes about 1.4 to 1.7σ at the lower edge of the mass window and about 2.0 to 2.4σ at the upper edge. The 3.3σ figure was not recomputed. This weakens agreement and excludes nothing; a time-dependent v was not run through a nucleosynthesis code (EUREKA R469, R471).*

### Note 4, the number c

> *A field that changes u = ln(v/Λ_QCD) may also move Λ_QCD against the reduced Planck mass, d ln(Λ_QCD/M_Pl) = c du. This text does not fix c. A row that uses gravity or the expansion should state the c it uses.*

For the owner, not for STO: `proofs/quadratic_field.py` says "Lambda_QCD fixed", which read against the Planck mass is c = 0; N4's tuning is a negative c of about −0.08 (R465, R468).
