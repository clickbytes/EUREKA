# R517 · Two free-fall sources and a clock can separate coupling from amplitude

E-474 · 2026-12-26 · [plan](PLAN.md) · [checks](check.py) · [output](results.txt) · [review](review.md) · [run](RUN-001.md)

**A signed difference of two free-fall responses tracks a clock change with a coefficient independent of the scalar amplitude.** With known relative source charges this coefficient would determine the quadratic coupling in the leading model. The required decade changes near a node are orders of magnitude below the archived acceleration scales. No pair of detections is supplied here.

## O1 · Assumptions and orientation

Use EUREKA 1e060948b66f07f6e305c41966ecb193a7a7cb31, [R454 free-fall law](../R454/NOTES.md), [R459 corrections](../R459/review.md), [R492 source weights](../R492/joint.py) and [R511 node scale](../R511/NOTES.md). Adopt unscreened long-range leading couplings, quasistatic source response and a common homogeneous background. Ignore local backreaction and higher powers in the force law. Hold α and Yukawa couplings fixed in the clock calibration. Work in a common proper-time record with coincident normalized time weights. Source and clock coefficients are constant. No assumption about a free-field cosmological history is needed for the algebra.

Write $u=C\phi^2/(2M^2)$ for the change in log scale ratio relative to its zero-field value, C > 0 and M the reduced Planck mass. For source i the signed dimensionless Eötvös parameter uses the acceleration of an ordered pair of bodies relative to that source. Its known signed response difference is $d_i\ne0$. Let $f_i$ be the variable part of the source charge and $\mu$ a common additive charge, including the portal coefficient c and any common composition correction. The terms are dimensionless. In the R454 convention

$$\eta_i=2d_i(\mu+f_i)(C\phi/M)^2=4 d_i(\mu+f_i)C u.$$

A constant instrumental bias is allowed in each normalized reading $Z_i=A_i+\eta_i/(4d_i)$. A clock reads $Y=Y_0+k u$ with signed known k ≠ 0. Instrumental offsets and the arbitrary zero of the log scale need not be measured. Simultaneous averaging replaces u by the average of u, never by the square of the average field.

## O2 · Eliminate the field

Take differences between two epochs with nonzero ΔY and set $s_i=k\Delta Z_i/\Delta Y$. For two sources a and b with distinct f,

$$C=\frac{s_a-s_b}{f_a-f_b},\qquad \mu=\frac{f_a s_b-f_b s_a}{s_a-s_b}.$$

Equivalently, $\Delta(Z_a-Z_b)=C(f_a-f_b)\Delta Y/k$. A common additive source shift cancels here. The inferred μ alone cannot separate c from that shift. The effective coefficient remains fixed even if the field is damped or the frequency is time-dependent. No common numerical prediction follows without specified C or additional measurements.

## O3 · A consistency test and obstructions

For a third epoch form the determinant of three rows $(1,Y_j,Z_{ij})$ for each i. It must vanish, including for equal Y values. With a nonconstant Y record this is also sufficient for an affine fit of each channel. Choose the same two anchor epochs for every other row, check C > 0, and choose a clock offset making all inferred u nonnegative. This tests the channel equations only. It does not impose an equation of motion. Checking only the source difference misses an identical time-dependent shift in both normalized readings. A common perturbation t at the third epoch leaves the difference unchanged but moves both determinants by $t\Delta Y$.

If Y is constant, both normalized readings must be constant, leaving C undetermined with free offsets. For equal source weights only one product is available. If k = 0 the clock carries no field information. A zero composition difference makes that channel unusable. One zero source charge is harmless if the other differs. Equal slopes at unequal weights and nonzero clock change violate the positive-coupling model. An unknown common multiplicative gain can trade against C at fixed u by rescaling the field accordingly. The algebra alone cannot break that ambiguity. With different time gates even a common field need not yield the same average. A point measurement at a node and an average over a period are a counterexample.

## O4 · Errors on a two-epoch contrast

Set $z=k\Delta(Z_a-Z_b)/(f_a-f_b)$ and $y=\Delta Y$. Choose epoch order with observed y positive. For raw per-epoch bounds $e_a,e_b$ on η and $e_Y$ on Y, independent closed error boxes give

$$e_z=\frac{|k|}{|f_a-f_b|}\left(\frac{e_a}{2|d_a|}+\frac{e_b}{2|d_b|}\right),\qquad e_y=2e_Y.$$

For $y>e_y$ the exact interval on C from this contrast has endpoints equal to the smallest and largest of the four corner ratios $(z\pm e_z)/(y\pm e_y)$, with independent signs. Intersect with C positive. A strictly positive sign is guaranteed only if $z>e_z$. For an interval containing zero in the denominator, test the intersection of $[z-e_z,z+e_z]$ with $C[y-e_y,y+e_y]$ directly. If both include zero, these differences alone allow every C > 0. The corner rule does not combine correlated errors or uncertain gains.

## O5 · Scale comparison

At a node, adopt R511's illustrative C = 1, share 0.0085, ten-year leading $\Delta u=3.82\times10^{-21}$. Take Earth and Sun charges 0.081 and 0.053, no extra common correction. Orient the Earth pair to give $d_E=+0.00283$ as a magnitude convention from [R444](../R444/NOTES.md). For Be minus Al use $d_S=-0.005241$ from the R492 charge formula. The normalized contrast changes by $1.07\times10^{-22}$ for either c.

| c | Earth Δη | Sun Δη |
|---|---:|---:|
| 0 | +3.50 × 10⁻²⁴ | −4.24 × 10⁻²⁴ |
| 2/7 | +1.58 × 10⁻²³ | −2.71 × 10⁻²³ |

For scale only, the R444 Earth benchmark is about $7.1\times10^{-15}$ in η and the [R485 solar benchmark](../R485/NOTES.md) is $2.1\times10^{-13}$. These are historical upper scales from different experiments, not uncertainties of paired changes. They cannot be put into the estimator as signed measurements. Source-charge systematics, the local background and physical synchronization remain unresolved.

Reproduce with `python -B experiments/R517/check.py`. No literature priority or experimental confirmation is asserted.
