# R599 · Coordinator check on the material obstruction

I wrote the joint response and transport notes. The [composition derivation](D2-05.md) was supplied separately. The question here is whether the analytic stress result depends on a rounded matrix. [Replay](check.py).

Each response in the pinned prescription is affine in the six inverse cube roots because the Coulomb term is the product of proton fraction, charge minus one and one inverse root. The mass fractions and proton fractions are held independently. I enclosed each inverse cube root between consecutive rationals with denominator ten to the fourteenth power by integer cubing. For each weighted response the largest input root multiplies a positive coefficient for the upper endpoint and a negative coefficient for the lower endpoint. This check uses exact rational endpoints and interval products for the ten minors. Three exact zeros are restored only after verifying the enclosure contains zero. The charge fraction and asymmetry have proportional differences, and the two Coulomb responses have proportional differences as well. Constant offsets cancel because each row sums to zero.

On the scaled uncertainty cube the largest first-row derivative with respect to the matter multiplier stays negative since 14 × 0.389004 is below 8.956345. Each remaining nonzero row has a fixed sign. After maximizing in the first five coordinates the second electromagnetic coefficient stays negative even at the last admissible k=14. The rational enclosure places the first singular radius strictly between 0.86007170 and 0.86007172. A redundant positive check in the draft script was removed. The coefficient box is hypothetical. The two real instruments occupy separate transfer supports, so this robustness says nothing about an actual common gradient.

As an adverse limit, releasing the shared source while keeping both matrix columns exact gives a separate two-component gradient per row. Choosing any invisible perturbation along (electromagnetic coefficient, minus material coefficient) leaves that row invariant. Hence even perfect composition at these two distinct exposures cannot recover an unrestricted shared excitation. Internal analytical challenge only.

## Gold coating challenge after the reader comment

The second reader located the Be and hollow Ti mass matching and the approximately 300 nm gold film in [Schlamminger et al., p. 1](https://arxiv.org/pdf/0712.0607#page=1). Mass matching by itself does not fix a coating fraction. In the fixed linear mass proxy, call the rows A and B, and the neutral material gain vectors T, Be and Au. With final gold mass fractions w and v respectively on Be and Ti,

$$B'=(1-w)(Be-T)+(w-v)(Au-T).$$

By determinant linearity, with the nominal 197,79 gold label and the lower inverse roots used as a single specified arithmetic point, the determinant divided by its uncoated value is approximately

$$1-0.968432591 w-0.031567409 v.$$

The signed slopes sum to exactly minus one. Their magnitudes sum to one under the nominal chemistry, so even unequal fractions in [0,b] with b below one preserve at least a fraction 1−b of the nominal determinant magnitude. A common coating fraction multiplies the full second row by 1−w. This does not guarantee the same sign pattern at the stressed coefficient corners. Charge stress and coating together need a shared support. No mass fraction was inferred from thickness alone. The result requires homogeneous source penetration, linear mass weighting and no independent coating force.
