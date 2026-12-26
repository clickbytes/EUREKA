# R576 · Independent analytical review

Reviewed E-533 at EUREKA 6000246cdf6de6438a4e791b84114a90aaf9258b against [BU1–BU5](NOTES.md), [R574](../R574/NOTES.md) and [R575](../R575/NOTES.md), with STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Conditional mathematical pass. No empirical finding or independently measured strength prior is implied.

## Strength and calibration

The true mixture carries nonnegative weights in dimensionless v units. Keeping m in the second coordinate maintains a reference norm at most one throughout the band. With the stated fractional smallness condition the additional summed error is at most 0.007501. Thus the contrast norm is at most 1.05 n, inside the fitted disk of radius 0.94 × 9 n / 8 = 1.0575 n. The 13/12 variant uses the linear arithmetic square branch only. An arithmetic average of a fractional log still needs the nonlinear estimate. The two comparator fits may have different slopes, as the translated tilt estimate is uniform at each fixed slope. R574 BS4 now explicitly requires unit gain on the log-fractional input inside the exponential. Changing the power inside that integral or exponentiating a log-square clock needs a separate bound. Dividing a final reading by a constant alone cannot justify either substitution.

## Recalculation of BU4

With z = 1/u and fixed m, the two brackets after removing the radial factor are

~~~text
cos(2u) − 2z sin(2u) + 3z² sin²(u)
m [−sin(2u) − 3z cos(2u) + (9/2)z² sin(2u) − 6z³ sin²(u)].
~~~

Using dz/du = −z², the first derivative of the first bracket has coefficient magnitudes bounded by 2, 4, 5, 6 in increasing powers of z. The derivative of the second, divided by m, is

~~~text
−2 cos(2u) + 6z sin(2u) + 12z² cos(2u) − 15z³ sin(2u) + 18z⁴ sin²(u).
~~~

The radial change multiplies the bounded bracket at the moved point. The separate bracket change uses |Δu| ≤ 10⁻⁵. Their sum is below 20.031 ppm. The R574 positive fractional correction adds less than one ppm at the common cap using m ≥ 3/4. The resulting 22 ppm box survives positive mixtures, the determinant means and the common translated exponential tilt.

On the terminal half-period the X upper bound is 0.000689. Elsewhere Y ≥ 0.99978 requires −sin(2u) above 0.99916 even when the strength scale is allowed anywhere in [0,1]. This forces |cos(2u)| below 0.05, yielding Y below 0.999669. The proposed pair reaches X above 0.003102 and Y above 0.999841 using the stated Taylor bounds. The final y term is nonpositive for the upper estimate. For the pair the displayed lower bound uses the **combined** negative leakage magnitude at each phase. At U this magnitude is 9/(2U²) + 3/U³. At V it is at most 9/(2V²) + 6/V³. Both lie below 9/(2·2999²) by U,V > 3696. This absorbs the last term even though the prose does not spell out that step. The checker verifies the final rational inequalities, with this absorption justified analytically. The strict contrast gap gives an open noise neighborhood at fixed distinct gates. Its size in raw levels requires the actual contrast norms.

## Replay

From repository root, `.venv/bin/python -B experiments/R576/check.py` exited 0 with all five lines matching [results.txt](results.txt). This checks the selected rational bounds and exact phases. The interpolation and gate arguments rely on the analytical proofs. No mandatory change found.
