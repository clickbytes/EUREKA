# R575 · Even a slope that reweights the clock gate allows a four-reading fit

E-532 · [Protocol](PLAN.md) · [Run record](RUN-001.md) · [Controls](check.py) · [Full result](results.txt) · [Challenge](review.md)

**Four exposures admit an exact single-square explanation throughout a small disk of reported contrasts.** This includes the case where the apparatus takes its log after averaging a positive scale and the free comparison slope changes the exposure weights. Exposure integrals can have positive duration and general common translated shape. No Taylor truncation of the readings is imposed.

## BT1 · Fixed contrast plane

Use [R574](../R574/NOTES.md) at 1a396ba. Fix the co-sited proper-time history, broad late frequency band, $W=\omega_+$ and $v=W(t-t_c)$ as there. Take known translated positive gates with relative measure w, centers $v_1<\cdots<v_4$ separated so their entire supported spans are strictly ordered inside $[-1/200,1/200]$. For arithmetic bands one may also allow individual known positive profiles without this translation law. Rows have dimensionless calibrated reading units. For $k=2,3$ set $D_k$ to the determinant contrast on the first $k+1$ rows using the monomials in v described in [R572](../R572/NOTES.md). Use

$$\mathcal D Y=(2D_2Y,3D_3Y).$$

Use actual exposure-mean monomials for a direct arithmetic readout, and point monomials at the translation parameters for a log after positive-scale averaging. In the latter case the reference epoch can be any consistent shape origin. The kernel consists of the two affine measurement columns. The response is measured on a normalized positive square scale. Raw signed readings must be normalized by the prescribed sensitive calibration first.

## BT2 · Match the first two rows, even when the gain law tilts

Let the candidate be $b+c v+\ln(1+a g_\omega(v))$ inside a log of an averaged exponential with unit calibrated gain. Here $0\le a\le a_0=1/1000$, $\omega\in J$ as defined in R574. Write

$$P_j(c)=\ln\int e^{c v}(1+a g_\omega(v))\,dw_j(v).$$

For each candidate frequency and strength solve $P_2(c)-P_1(c)=Y_2-Y_1$. Each derivative with respect to c is a convex mean of v on that support, using its full positive tilt including the signal. Their difference is at least the strictly positive distance between the second and first support intervals. Thus the scalar function increases strictly and ranges over the real line. The unique solution $c(a,\omega)$ varies continuously in a and $\omega$. Uniform positive separation bounds the inverse, and all integrands are smooth on compact supports at finite c. Pick $b=Y_1-P_1(c)$.

At arithmetic calibrated exposures solve the two linear equations for c and b using the first two distinct centroids. For translated log-gates the tilt can make the baseline slope itself a nonlinear function of strength and frequency. The full clock row separates **at that one trial** into $b+c v_j+\ln M(c)+\ln(1+a g_{\omega,c}(v_j))$. The formula uses the full common tilt of [R574 BS4](../R574/NOTES.md). It supplies a common affine vector in the centers. Subtracting a drift *before* selecting its slope would leave a different projected family.

## BT3 · A near-circular contrast at each strength

Denote by V the contrast of the four ideal trial readings after exact first-pair matching, divided by a when positive. It has a continuous extension to $a=0$ by the explicit $\Phi_0$ rule in R574 and continuous dependence of the tilted profile. For every $a\in[0,a_0]$,

$$\|V(a,\omega)-e(\omega)\|_2<1/20,\qquad
 e=(\cos(2\omega t_c),-\sin(2\omega t_c)).$$

This uniform box holds **simultaneously** with first-pair matching for every slope. The unknown slope causes no need to evaluate the derivative of the tilt with respect to strength. For the arithmetic positive log-square response use the same conclusion with the linear normalized response. The bound also holds when the fractional law is averaged in log units on arbitrary ordered positive gates, by the first measurement branch of R574. Unmatched exponential gate shapes are treated in [R578](../R578/NOTES.md).

## BT4 · A radial lift even without a unique fitting frequency

Let $w_*=\mathcal D(Y)$ for any supplied record. If it is zero, choose amplitude zero with an affine explanation, including the translated line transfer. Suppose $0<\|w_*\|\le(47/50)a_0$ and use a unit direction $\ell=w_*/\|w_*\|$ and its signed perpendicular n. Vary $\omega$ in the R574 turn until e points within a sector about $\ell$ with exact border components

$$e_\pm=(\sqrt{99}/10)\,\ell\pm n/10.$$

One such closed traversal of the whole sector lies inside J since the available argument sweep is $4\pi$. Parameterize that piece by increasing angle. Use a rectangle with $0\le a\le a_0$ and angle between the two borders. Evaluate

$$U=a\,\ell\cdot V-\|w_*\|,\qquad D=n\cdot V.$$

On the two strength faces U is strictly negative and strictly positive respectively, since $\sqrt{99}/10-1/20>47/50$. On the two angular faces D is strictly negative and strictly positive respectively, since $1/10>1/20$. Using V instead of $aV$ in the second coordinate keeps strictness along $a=0$.

For completeness, assume the continuous vector $(U,D)$ avoids zero on the rectangle. On each boundary face the homotopy to the corresponding signed affine coordinate pair on a standard centered rectangle keeps at least one sign strictly fixed. Its boundary direction then winds once, as the centered rectangle does. In contrast contracting the boundary to its center within a zero-free rectangle would make that winding vanish. One can verify the invariance without a differentiability premise by partitioning a compact continuous deformation into steps whose unit directions stay within distance one, so each step has a continuous, closed correction angle of absolute value below $\pi/2$. Such steps preserve total unwrapped argument change. The two boundary counts contradict. Hence $U=D=0$ somewhere, with $a>0$. This recovers exactly $aV=w_*$. The only remaining residual is affine in the chosen instrument coordinates, with its first two entries zero by BT2. It vanishes in all four rows. This proves an exact disk without requiring one fitted path to move monotonically in a.

The reconstruction can use any ceiling $0<a_0\le1/1000$, as R574 is uniform down to zero. The first pair can be chosen arbitrarily close but must be strictly ordered with separately known physical time weights. A collapse of that spacing can make the required proper slope arbitrarily large.

## BT5 · Where the result stops

For an exact line plus a dark field, all five affine gate functionals fit automatically when the acquisition map is the same. In the nonzero case the line zero and slope were refitted in **one prescribed instrument law**. Independent shape assignments can yield a nonlinear four-row response even for a line. Relative density bounds or timing budgets can help [on the rejection side](../R578/NOTES.md). Exact interpolation under the full uncalibrated law remains open. Signed differencing gates, profile-dependent sensitivities and independent mass priors can also remove the constructive branch. A bounded drift may prevent the first-pair matching. For an external additive driver such as variable $\alpha$, constant response calibration alone cannot remove that driver.

The comparison requires proper ordering and a common proper-time origin for the dynamics. The descriptive threshold in contrast space depends on the chosen units and the fixed upper frequency scale. [R576](../R576/NOTES.md) treats the strength accounting explicitly. The response laws remain conditional on [the archived STO transfer logic](../R546/NOTES.md). This is an existence theorem for a branch of the calibration and frequency family with positive sensitivity and no empirical data.
