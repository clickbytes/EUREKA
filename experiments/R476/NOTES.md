# R476: R473 to R475 read against each other

[Plan](PLAN.md), [check](check.py). 2026-12-25. Coordinator. Not an independent review: the coordinator wrote R475.

**Verdict.** The three notes agree with each other and with sessions 64 and 65. Two refinements enter the statement in force.

| Point | R468 / R470 | R473 | R474 | In force |
|---|---|---|---|---|
| Largest allowed shift per unit excursion, linear field | about 6 × 10⁻⁵ | 5.4 × 10⁻⁵ (hard limits), 3.1 × 10⁻⁵ (joint fit) | 5.6 × 10⁻⁵ for long range; 6.5 × 10⁻⁵ at exactly the Earth–Sun distance | about 6 × 10⁻⁵, our combination |
| Published, without assuming the common coupling dominates | not searched | not searched | planetary ephemerides (Bernus et al. 2022): about 1.5 to 1.8 × 10⁻³ in our translation; excludes N4 by 11 to 13 | cite it as the printed bound; ours is 25 times tighter and not in print |
| What survives | not stated | a shift up to about 2 × 10⁻⁵ with N10's energy floor | — | the percent-level shift is excluded, not every decaying field |
| Rescue from STO's own text | residual doubt: environment-dependent mass | none works; screening not decidable because STO states none | — | finding not narrowed |

**Caveats kept.** R473 and R474 are single workers, not reviewed. The translation of the ephemeris fit to our quantity is ours; its authors state no such limit. The factor √2 between the two field normalisations was checked by R474 against the original definitions and R468 used it consistently.

## Correction (coordinator, 2026-12-25)

**Withdrawn (2026-12-25, after [R479](../R479/review.md)):** the statement that the published planetary-ephemeris fit excludes N4's coupling by 11 to 13 is wrong. The paper's intervals are marginals of a three-parameter fit and cannot be converted into a limit for the two-parameter case: the planetary signal depends on products of the couplings and vanishes when the Sun's total coupling is zero. A test point with the coupling 0.02 gives essentially no ephemeris signal. No printed combined limit for this case was found. The row "Published…" of the table above is withdrawn; the other rows stand ([R478](../R478/review.md) reproduced the fit).
