# R478: review of R473

2026-12-25. One independent reviewer. [Plan](PLAN.md), [check](check.py). Audited text read only by `git show`/`grep` at `1e99ddb4889c7d97223ec4f6ae617697d73b9d93`. Reviewed files not edited. No new physics claim.

**Verdict.** The fit and the headline hold: no rescue is stated in the audited text, and a linear, unscreened coupling stays about 400 to 600 times short of N4. One row (R1c) claims more than its calculation shows and must be reworded; the fix does not change the headline.

## MUST

1. **R1c: "the decay channel screens the force" cannot be marked "Fails" on the vacuum loop.** The 10⁻²⁰ is correct for the vacuum self-energy of the toy (μ/2)φχ². It leaves out the medium made by the decay products themselves, which is what screening by the decay channel would mean. For the same toy, a naive perturbative estimate at momentum q = 1/AU gives |Π| ≈ μ² n/(E q²), with |Π|/q² of order 10⁵⁹ to 10⁶⁵ (negative sign: not a Yukawa screening). That number is not to be believed either: μφ_rec/m² is about 10⁵⁵ (the χ mass induced by the field exceeds the parent mass, so the assumed decay is closed or resonant) and the occupation n/p³ is about 10¹⁰⁵ or more. So the toy is inconsistent at these amplitudes and settles nothing. Our estimate, order of magnitude, itself unreviewed.
   Corrected row: "**R1c.** The decay channel screens the force | **Not decidable (part of R3)**; no rescue stated | N11: '…' | The vacuum loop of an assumed (μ/2)φχ² coupling is negligible (δm²AU² ≤ 10⁻²⁰). The effect of the decay products as a medium is not computed; perturbation theory does not apply at the needed amplitude."
   In the verdict, "a hidden medium that STO does not specify" should read "a hidden sector that STO does not specify, including the field's own decay products".

## SHOULD

1. **Scope bullet (2×10⁻⁵).** Arithmetic holds: N10's floor scales with the shift, d > 2.62 Δ, so Δ ≤ 0.38 β_max = 2.1×10⁻⁵ (hard), 1.2×10⁻⁵ (joint), largest at m = H_rec. "Could still carry" is stronger than shown. Wording: "The free-fall limit and N10's energy bound together do not exclude a shift of up to about 2×10⁻⁵ (1.2×10⁻⁵ joint) for a decaying field, 5 to 9 times N7's free-field 2.3×10⁻⁶. Whether a consistent decaying model carries it is not shown; N9's lifetime window was computed for 10⁻² only."
2. **"The first forces g ≈ 0 … both hold only if q ≈ 0."** Add "for q ≠ 0". On the line q = d_h − d_g = 0 every d_g passes these data (η = α_source·q·ΔQ vanishes), so the allowed region in (d_g, d_h) is not bounded; only |q| is. The stated maximum of |q| is unaffected.
3. **R1.** Give the number: Γ·AU/c = 4×10⁻¹¹ at the shortest lifetime (0.37 Myr) and 2×10⁻¹⁴ at the longest. The width does not alter the static exchange over 1 AU.
4. **N11's top mass** 2.1×10⁻²⁴ eV (0.1 per year) is in the comment in `proofs/core_numbers.py`, not in the N11 row of `theory.md`. Cite it there.

## Holds

- **Quotes**, found and meaning what the note says: N1 (theory.md:150); N7 to N9, including "N9 to N11 hold for a linear coupling only" and "(m = H_rec)" (157, 158); N11 "invisible decay … not suppressed by M_Pl" (160); theory.md:181 "allowed for lifetimes 0.37 Myr to 0.8 Gyr"; review.md:209; L15; README:105 "fifth force"; G2; bridges.md:42 (1.0×10⁻⁶) used in L9; the one "screened" (theory.md, reach of E8 to E11); `exp(-Gamma (t - t_rec)/2)`.
- **R1** (except the point under MUST): a decaying quantum population does not remove the mediator. **R1b, R3b, R3c, R4, R5 (2.2×10⁻⁵, 22 times), R6.**
- **R2:** ħc/AU = 1.319×10⁻¹⁸ eV; H_rec = 3.38×10⁻²⁹ eV, range 3.9×10¹⁰ AU; top mass 6.3×10⁵ AU; d > 1.0×10⁹; |α_E| < 2×10⁻²¹. **R2b:** 5.6×10⁻²⁹ and 2.5×10⁻³² eV.
- **R3** "not decidable" is fair. A search for screen, chameleon, environment, density-dependent, hidden, symmetron, thermal mass and medium in docs/ (without material-time), proofs/, README.md and FINDINGS.md found no environment dependence for this field.

## The fit, redone

Independent method: variables α_E·q and α_Sun·q, in which every η is linear; a brute-force grid agrees within 0.1 %.

| Data | R473 \|d_q\| / β | here \|d_q\| / β |
|---|---|---|
| all four, Viswanathan | 4.5×10⁻⁵ / 3.1×10⁻⁵ | 4.45×10⁻⁵ / 3.15×10⁻⁵ |
| all four, Williams | 4.5×10⁻⁵ / 3.2×10⁻⁵ | 4.53×10⁻⁵ / 3.20×10⁻⁵ |
| MICROSCOPE + Be–Ti | 5.9×10⁻⁵ / 4.1×10⁻⁵ | 5.85×10⁻⁵ / 4.14×10⁻⁵ |
| MICROSCOPE + LLR | 7.6×10⁻⁵ / 5.4×10⁻⁵ | 7.57×10⁻⁵ / 5.36×10⁻⁵ |
| hard limits | 7.6×10⁻⁵ / 5.4×10⁻⁵ | 7.62×10⁻⁵ / 5.39×10⁻⁵ |

## Limits of this review

Charges and measured values were taken from R468 and R470, not reread from the papers. Data sets were treated as uncorrelated. STO files outside docs/, proofs/, README.md and FINDINGS.md were not searched.
