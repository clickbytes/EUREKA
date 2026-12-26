# R583 · Four short exposures of the finite material ratio

E-540 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Exact controls](check.py) · [Results](results.txt) · [Challenge](review.md)

## CB1 · Apply composition before taking any mean

Assume [the reference concentrations of R581](../R581/NOTES.md), constant nonnegative coefficients and the canonical **fractional** scale law with reference $R_*$, one conditional regular proper matter history as in [R576](../R576/NOTES.md) and STO S2, N12 pinned in [the plan](PLAN.md). For $p,q\in[0,1]$ set $d=p-q\ne0$. Let $S=a g$, with g the dimensionless carrier or its positive mixture and a the strength in units of $W^2$ as in R580. A calibrated signal component before exposure is

$$F(S)=\frac{\ln(1+p S)-\ln(1+q S)}{d}.$$

The proper-time input is $b+c v+F(a g)$ with $v=W(t-t_c)$. Rates, shifts and F are dimensionless in this coordinate. Use $w_-t_c\ge3000$, $(W-w_-)t_c\ge2\pi$, $|v|\le1/200$ on the whole support hull, $m_0=w_-/W$. One independent line per rival. Work on four strictly ordered compact normalized nonnegative gates. Fix either arithmetic means of log levels or logs after averaging the same raw ratios. Only the latter needs one translated profile in the fit argument.

The useful identity for $z\ge0$ is

$$F(z)=\int_0^1\frac{z}{1+(q+\theta d)z}\,d\theta.$$

Integrating the composition derivative at fixed scale gives $0<F'\le1$, $|F'-1|\le2z$, $|F''|\le2$, $0\le F'''\le6$. These bounds remain finite as d approaches zero. The raw signal disappears there.

## CB2 · Use the entire raw-level tilt

Write $l=1$ on the high trial turn $[W-2\pi/t_c,W]$ and $l=m_0$ for the true mixture, whose total strength is n. With $f=F(a g)/a$ extended by g at zero, put $\epsilon=a/l^2$. The support hull gives $g\le1/l^2$, $|g'|\le1/l$, $|g''|\le2$, $|g'''|\le3$ by [R580](../R580/NOTES.md). All derivatives now use v. Consequently

$$|f'|\le1/l,\qquad |f''|\le2+2\epsilon,$$
$$|f''-g''|\le6\epsilon,\qquad |f'''-g'''|/2\le9\epsilon+3\epsilon^2.$$

Indeed $f'''=F'g'''+3aF''g'g''+a^2 F'''(g')^3$ at argument $a g$. The three corresponding contributions after subtracting the carrier and halving are $3\epsilon$, $6\epsilon$ and $3\epsilon^2$ at most.

In the scale acquisition use $\gamma=d$. Indeed $\exp(dF)=(1+p S)/(1+q S)$. After baseline tilt the fixed-slope distortion in the two coordinates from BY2–BY3 is at most

$$
 \epsilon+\tfrac32\epsilon(2+2\epsilon)+4\epsilon^2 ,
$$

since $|d|\le1$ and $l\le1$. This bound includes the variance term and the third central moment of the actual tilted row. For arithmetic mean logs the extra terms vanish. Taking d negative only reverses the order of the raw readout before calibration.

## CB3 · Keep the two frequency scales

Impose $n/m_0^2\le10^{-4}$ and allow a rival ceiling $a_0=9n/8$. Thus $\epsilon\le9/80000$ on both branches. The sum of the two uniform component costs is at most

$$2/50+19\epsilon+10\epsilon^2<1/20.$$

The first term includes the two matter-envelope coordinate errors in [R574](../R574/NOTES.md) and R576. In the high turn compare with $(\cos2wt_c,-\sin2wt_c)$. For the full mixture use the fixed strength-weighted average of $(\cos2wt_c,-(w/W)\sin2wt_c)$, with norm at most one. These are pointwise component enclosures before any gate averaging. Positive tilts, translated averages at fixed slope and the Vandermonde means of [R572](../R572/NOTES.md) preserve each enclosure. The remainder applies to all positive strengths through the cap continuously, even with either orientation of the two materials.

## CB4 · The fit is exact in four original levels

Take the dimensionless contrast $\mathcal D=(2D_2,3D_3)$ in [R575](../R575/NOTES.md). Its columns are means of the monomials for arithmetic log readings and monomials of translation centers for the raw-mean instrument. At each strength and frequency trial, the first two levels determine a unique slope since the difference differentiates to the difference of two tilted epoch means, bounded below by the support gap. In the arithmetic case the same derivative uses the untilted means. A constant then matches the first level. This continuous construction allows every real slope. It fully incorporates the exponential tilt of the reference line for scale averaging.

The target norm is at most $1.05n<.94 a_0$. The trial contrast divided by strength traverses the signed sector of R575 within error .05 throughout the high turn, including at the removable zero limit. Its two angular faces retain opposite signs because $.1>.05$. Its positive strength face projects by at least $\sqrt{.99}-.05>.94$ along the target. At zero strength the radial residual is strictly negative unless the target vanishes. The rectangle winding proof gives a common zero. This matches both contrasts and the first levels, hence all four reported values. An affine target uses strength zero, including any transferred intercept. All hypotheses use the same material law, the same p and q, and the same acquisition rule. A zero total needs no lifting.

## CB5 · Reconcile the strength with the proposed five levels

For the specific [two-mode witness](../R584/NOTES.md) in calibrated reading units, $n=2A(\omega/W)^2(1+b\lambda^2)$ including the actual perturbed weight when relevant. With the nominal decade budgets in its example $n/m_0^2<10^{-9}<10^{-4}$. A one-mode allowance extending to $9n/8$ therefore covers each of its four-row subsets. This is a response-unit assumption and needs an independent conversion to any imposed density floor or ceiling. With actual measured levels use an error set that contains the ideal rows when asserting compatibility.

Unequal relative profiles are allowed for arithmetic mean logs. Separate nonlinear mean profiles can perturb an affine reference beyond the derivative box as in [R578](../R578/NOTES.md). A hard strength cap, common fitted slope across different experiments or shared frequency across overlapping subsets restricts this interpolation. As $n\downarrow0$ a dark driver remains available and at $p=q$ there is no raw clock contrast. For a finite log-scale driver $R/R_*=\exp S$ the rational kernel in CB1 must be replaced, as analyzed separately in [R586](../R586/NOTES.md). Calibration and the proper-time background remain hypotheses.
