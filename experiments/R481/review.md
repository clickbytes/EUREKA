# Review of R481

2026-12-25. Independent hostile reviewer. [Recomputation](../R482/review_check.py) (ends `PASS R482 review`). The reviewed files were not edited. STO and the papers were not reopened for this part; Damour-Donoghue's equations are taken as the note prints them.

**Verdict.** The exclusion holds and the numbers reproduce. Three statements need new wording.

## Numbers, recomputed

| Quantity | R481 | here |
|---|---|---|
| Q: H, He, Be, O, Mg, Si, Ti, Fe | 0.0469, 0.0706, 0.0758, 0.0788, 0.0806, 0.0811, 0.0830, 0.0834 | the same |
| Q_Sun, Q_Earth, Q_Moon (central) | 0.054, 0.081, 0.080 | 0.0538, 0.0811, 0.0802 |
| Be-Ti toward the Sun, central; LLR Williams | 1.25×10⁵; 6.2×10⁴ | 1.25×10⁵; 6.2×10⁴ |
| smallest strongest test; smallest single test | 3.0×10⁴; 1.2×10⁴ | 3.04×10⁴; 1.21×10⁴ |

## The split of 0.093

0.093 is not fitted. It is the sum of two separately estimated terms, the nucleon light-quark share 0.048 and the volume binding 0.045 (as the note and R468 report them). Hydrogen has no binding, so in a consistent treatment the share s cancels in Q_Sun − Q_Earth and what remains is the binding of the Earth's nuclei minus that of helium. There is therefore no hidden freedom in "H share against bulk term".

- Holding the heavy-nucleus total s + volume at 0.093 and moving s from 0.035 to 0.065 (volume 0.058 to 0.028): Be-Ti factor 1.6×10⁵, 1.2×10⁵, 6.4×10⁴.
- The note's "inconsistent split" is arithmetically the same as one share s_H everywhere with the volume term lowered by s_H − 0.048. At binding × 0.5 and s_H = 0.062 that is a volume term about 0.2 of Damour and Donoghue's, far outside their ±29 %.
- **In that variant Q_Sun − Q_Earth passes through zero** (at s_H = 0.0616 for the worst other inputs). The factor goes to zero, not to 1.7. The 1.7 and 0.7 are values at the grid point s_H = 0.065, past the zero.

## MUST

1. **Table of unsourced variants, row 2.** "1.7 (individual down to 0.7)" is not a minimum. Replace by: "no lower bound: Q_Sun − Q_Earth changes sign between a hydrogen share of 0.048 and 0.065 (1.7 is only the value at the grid point 0.065). **Inconsistent**: the share is a property of the nucleon. Written consistently it is the same as a volume-binding term about five times smaller than Damour and Donoghue's."
2. **Verdict: the minimum assumes one common factor for all binding terms.** Q_Sun − Q_Earth depends on volume minus surface; Be-Ti depends on surface only. Varied apart: volume × 0.71, surface × 1.0 to 1.7 gives 7.6×10⁴ or more; volume × 0.5, surface × 1.3 gives 3.0×10⁴; volume × 0.5, surface × 1.7 gives 2.5×10³; near surface × 2 (volume still × 0.5) the difference crosses zero. Corrected wording: "with one light-quark share for every nucleon and all binding terms scaled by one common factor from 0.5 to 1.7. If the volume and surface terms are moved against each other the factor can fall further (2.5×10³ at volume × 0.5, surface × 1.7); it falls below 10 only by a fine cancellation between them, which no source read here suggests."
3. **"What would have to be true" is incomplete and one sentence is wrong.**
   - Item 1 omits "the coupling is not linear (N12's quadratic case is a different calculation)". R470 required the same of R468.
   - "The one estimate read (appendix) has the strange part adding, not cancelling." A larger A^(−1/3) coefficient lowers the charge of heavy nuclei towards the Sun's. At +25 %: source difference × 0.95, Be-Ti difference × 1.26, LLR factor × 1.20. Corrected: "The one estimate read (appendix: surface coefficient 20 to 30 % larger) slightly reduces the Sun-Earth difference (by about 5 %) and increases the Be-Ti difference (by about 26 %); the net factor does not fall. Its effect on the volume term is not given."
   - Item 3 should also name the cancellation between volume and surface terms (MUST 2).

## SHOULD

1. "for any physically consistent choice found in the sources": the range 0.5 to 1.7 is the authors' widening of ±29 % and +20 to 30 %, not a sourced range. Say so.

## Holds

- Charges, composition arithmetic, factors, β_max range 2.9×10⁻⁵ to 1.1×10⁻⁴.
- "The share is a property of the nucleon" and "the strange rest mass cancels in differences".
- λ = 0 still excluded (63; single tests 27).
- The shrink estimate (|Q_Sun − Q_Earth| about 2×10⁻⁴ when both factors shrink together).
