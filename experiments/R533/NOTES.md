# R533 · What a clock and two force channels could say about a potential

E-490 · 2026-12-26 · [plan](PLAN.md) · [checks](check.py) · [output](results.txt) · [review](review.md)

**A calibrated squared-gradient record plus the clock rate determines the kinetic term for one canonical field on a regular branch.** With a specified source-free equation of motion the clock curvature also determines a derivative of the potential. Agreement at repeated values is testable in principle. An arbitrary external force defeats that interpretation.

## AE1 · The observable coordinate

Use [R525](../R525/NOTES.md) and [R511](../R511/NOTES.md) as archived at EUREKA 0489dc0. Let $x=\phi/M$ be a dimensionless homogeneous canonical field, u the dimensionless log scale ratio, $g=du/dx$ and $P=g^2$. Two signed, simultaneous source channels give P by R525 under its weak-field assumptions. Use a clock $Y=Y_0+k u$ with nonzero known k and constant unknown offset. Put $D=\dot Y/k$, $B=\ddot Y/k+3H D$ in cosmological proper time, with known H. Derivatives require a smooth time record. A few fitted slopes do not suffice. Require the same local field as in the homogeneous equation, absolute calibration of P and no missing driver.

For $P>0$, $D=g\dot x$ gives the kinetic density divided by $M^2$,

$$\mathcal K=\frac12\dot x^2=\frac{D^2}{2P}.$$

An unknown offset in P does not cancel in this equation. The constant clock offset shifts the horizontal coordinate u. With multiple canonical fields the same expression bounds the kinetic term from below by Cauchy. A velocity component perpendicular to the gradient adds arbitrary kinetic energy without changing D.

## AE2 · Force reconstruction

Assume a regular connected branch, twice differentiable u, a time-independent differentiable potential $W(x)=V(Mx)/M^2$, and the additional equation

$$\ddot x+3H\dot x=-W_x.$$

Here W and the kinetic term have units of inverse time squared in natural units, and g and P are dimensionless. On this branch write $P_u=dP/du=2u_{xx}$ and $W_u=W_x/g$. Thus

$$B=\tfrac12 P_u\dot x^2-g W_x,\qquad
\boxed{W_u=-\frac B P+\frac{D^2 P_u}{2P^2}}.$$

The sign of the clock calibration must be retained in D and B. Where D is nonzero, $P_u=\dot P/D$. The formula is invariant under reversal of the canonical coordinate. Integrating a single-valued reconstructed derivative recovers W up to a constant on the observed branch. These equations do not supply a field origin or a measured vacuum energy.

## AE3 · Two visits and one test

At two times with the same u on the same invertible branch, P and the boxed expression must agree. Known expansion can differ between visits and is included in B. A second necessary condition follows from $d(\mathcal K+W)/dt=-6H\mathcal K$. When H is nonnegative, the kinetic term cannot increase on returning to that same u. The integral equality also constrains the intervening record.

For an exact failure witness let H = 0, u = x, $x(t)=(t/T)^3-t/T$ with T positive. At times ±T both x and velocity agree. The reconstructed potential slopes are opposite, $\mp6/T^2$, so no single-valued autonomous potential in this class produces the record. Equal u on separate branches alone is insufficient to draw this conclusion.

## AE4 · Loss of identification

A force J on the right hand side shifts the inferred derivative to $(W_x-J)/g$. A potential change and equal change of J in the force can compensate one another exactly. A known J requires a correction. With the matter-induced term of [R459](../R459/review.md), a constant bare mass alone is not the whole oscillator frequency. Ignoring explicit time dependence could look like disagreement between visits. A constant added to W is invisible to the field equation with prescribed H. Imposing independently calibrated gravitational energy constraints would be a different problem.

When D = 0 but P > 0, the kinetic term vanishes and $W_u=-B/P$ follows without estimating $\dot P/D$. At P = 0 finite velocity requires D = 0. No division at the node is justified. If $u_{xx}$ is known and nonzero then $B=u_{xx}\dot x^2$ can still recover the speed squared there. Without that curvature the general kinetic inversion is lost.

## AE5 · Quadratic control

Take $u=Cx^2/2$, $W=m^2 x^2/2+W_0$ with C positive and m an angular frequency. Then $P=2Cu$ and the regular-branch test reduces to

$$-\frac B P+\frac{C D^2}{P^2}=\frac{m^2}{C}.$$

This constant is a model-specific target. If the slope of P versus u also identifies C, the frequency squared follows. At a node $B=C\dot x^2$, as in R511. The example verifies a conditional route to a number given measurements, not a number predicted by STO alone.

Reproduce with `python -B experiments/R533/check.py`. No new force or clock record is claimed.
