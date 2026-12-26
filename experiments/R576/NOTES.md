# R576 · The fifth exposure, the strength prior and one exact four-exposure exception

E-533 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Result](results.txt) · [Controls](check.py) · [Review](review.md)

**A small strength allowance above the mixture budget suffices for a one-field fit to every four-level mixture under three specified readout conventions. Under a shared hard cap a pair can instead be separated already at four levels.** Both statements concern a continuous late regular mass interval, with the same admissible timing window and an arbitrary line representing drift. The difference is in the physical resource prior.

## BU1 · Keep one set of unknowns and units across hypotheses

EUREKA c8ca146, [R571](../R571/NOTES.md), [R572](../R572/NOTES.md), [R574](../R574/NOTES.md) and [R575](../R575/NOTES.md) supply the model and replay controls. The STO source in [R546](../R546/NOTES.md) stays pinned at 27f8d868ed16cc121bd908dd641cb5859611d6a4. Keep one matter clock at epoch $t_c$, with $v=W(t-t_c)$, $W=\omega_+>0$, $u_-=\omega_-t_c\ge3000$, $u_+=Wt_c\ge u_-+2\pi$ and all selected exposures within $|v|\le1/200$. The band is continuous. The calibration of the square in log units has a known fixed nonzero sign with the operator reported in calibrated units. Define

$$g_w(v)=(t_c/t)^2\sin^2(wt)/(2m^2),\quad m=w/W,\qquad
S(v)=\sum_\ell a_\ell g_{w_\ell}(v),\qquad a_\ell\ge0,\quad\sum_\ell a_\ell=n.$$

Use u for the proper-time phase $w t$ only locally in the derivative formulas. w denotes an angular frequency in the common band. Lowercase n here is a **dimensionless clock-response strength**, with $n=N/W^2$ in R571 units. It is related to energy only if a field normalization and sensitivity have been supplied. All gates are normalized, nonnegative, strictly separated and ordered. Use a constant plus an independent fitted slope, both free under each hypothesis. Allow

- an arithmetic gate on the record $b+c v+S$,
- an arithmetic gate on $b+c v+\ln(1+S)$,
- the calibrated log of the averaged exponential of $b+c v+\ln(1+S)$ with one common translated relative shape.

In the last branch b and c occur inside the integral. The other two permit unequal known aperture shapes. All hypotheses compared in the fit use the same reporting map. Let $\mathcal D=(2D_2,3D_3)$ denote the **one** contrast on four rows defined with the appropriate columns of [R575 BT1](../R575/NOTES.md). There is no assumption of point readings.

## BU2 · How large a contrast can the true mixture have?

Suppose $0<n\le1/1000$. Write $\widetilde g=S/n$. Its normalized weights are positive. On the full prior band $m$ can be much smaller than one. The R574 uniform bounds on g itself near the high edge would be too restrictive. Use instead, with $R=t_c/t$, $\rho=(1-1/600000)^{-2}$ and $m_0=\omega_-/W$,

$$
0\le \widetilde g\le \rho/(2m_0^2),\qquad
|\widetilde g'|\le \rho(1/2+1/2999)/m_0,\qquad
|\widetilde g''|\le 2,\quad |\widetilde g'''|\le3.
$$

Derivatives are with respect to v. These ceiling bounds follow on the entire band from the exact formulas. In the leading direction for each trial, the second coordinate is $-m\sin(2w t_c)$, with no replacement of m by one. The two component deviations from the unperturbed vector are below $1/50$ each by R572. Its norm is at most one. Nonnegative averages and mixing preserve each ceiling, and the same componentwise statement holds for shifted convolutions at any fixed slope. For the square readout $\|\mathcal D Y\|\le(26/25)n$ follows. For the fractional laws impose

$$n/m_0^2\le1/1000.$$

Apply the [derivative formulas of R574](../R574/NOTES.md) with $g=\widetilde g$ and $a=n$. Bound the extra curvature coordinate by $3n/m_0^2$ using $g\le1/m_0^2$, $|g'|\le 1/m_0$. The extra normalized third coordinate costs at most $(9/2)n/m_0^2+n^2/m_0^3$. Since $0<m_0\le1$, adding the original $2/50$ gives a total strictly below $1/20$. The same bounds hold after the translated tilt of the averaged scale or for the arithmetic mean of the log, exactly in the order specified by R574. Hence over all three branches,

$$\|\mathcal D Y\|\le(21/20)n.$$

## BU3 · Uniform four-row compatibility with slack

Under the band and window above, give the competitor cap $a_{\max}=9n/8\le1/1000$ in calibrated strength. Then $(21/20)n<(47/50)(9/8)n$. [R575](../R575/NOTES.md) supplies an exact fit to any prescribed four ideal rows of this mixture with $0\le a\le a_{\max}$. At a dark mixture take a zero field. This bound works for every four selected rows at a time. The fitted frequency, offset and amplitude may change when a different subset is presented. A tighter arithmetic-only bound $13n/12$ follows from the linear construction [R572](../R572/NOTES.md).

In particular, at the R570 window with the prescribed R513 labels for endpoints, all five sign windows fit the present timing hull even for the longer L = 20 yr example. Take $W$ at the upper endpoint and $\omega_-$ at the lower, with $N=6H_*^2(0.315)(0.0085)$. The angular phases, upper span and strength premise hold by [the exact replay](check.py). The mass-to-frequency conversion and coupling allocation remain extra assumptions. Thus the four-reading lower obstruction and the five-reading counterexample operate in one resource regime. If a single hard budget B is imposed on all strengths, a generating mixture spending at most $8B/9$ is covered provided the smallness premise holds. The threshold $9/8$ is an explicit sufficient slack. This statement remains silent on its optimality.

## BU4 · No strength slack can fail even with a long continuous prior

This example permits any total comparator strength up to **the very same** cap spent by a positive two-mode clock. Use four normalized arithmetic exposures, projected by $\mathcal D$. For the log of a positive mean keep one common shape as in BU1. Let

$$
U=Wt_c=1200\pi+3\pi/4,\qquad
 w t_c\in[3000,U],\qquad |v|\le10^{-5},\qquad 0<n\le10^{-7}.
$$

In this example $3700<U<3800$. At epoch center the two derivative coordinates from R572 for a trial of phase u are

$$x_0=\cos2u-2\sin(2u)/u+3\sin^2u/u^2,$$
$$y_0=-(u/U)\sin2u-(3/U)\cos2u+\frac{9\sin2u}{2 Uu}-\frac{6\sin^2u}{Uu^2}.$$

Let X,Y denote the contrast coordinates of the entire record divided by the **common cap** n. They are distinct from the original clock levels. For a single strength $a\le n$ each coordinate lies within $q=22/10^6$ of the corresponding coordinate of $(a/n)(x_0,y_0)$. For a positive mixture spending n the same q bounds the deviation from its weighted mean of center vectors.

To verify this tighter ceiling let $\alpha=10^{-5}/3000$, $D=(1-\alpha)^{-2}$, $l=1/2999$ and $h_v=10^{-5}$. Hold $m=w/W$ fixed. In the jet brackets replace $u$ by $wt$ and $1/U$ by $m/u$ before differentiating in u. Both brackets have absolute value below $3/2$. Differentiating the second-order bracket costs at most $2+4l+5l^2+6l^3$ and the third-order bracket at most $2+6l+12l^2+15l^3+18l^4$. Thus moving either coordinate from center costs at most

$$
(3/2)(D-1)+h_v(2+6l+12l^2+15l^3+18l^4)<21/10^6.
$$

Here the radial factor multiplies the bounded bracket and its departure from one is at most D minus one. For $m\ge3/4$ absolute bounds on $g,g',g'',g'''$ are $1,1,2,3$. Both log transfer changes together cost less than $10^{-6}$ by R574. This box holds uniformly for the tilted gates at all slopes.

### The two separating half-strips

For a single carrier at $u\ge U-\pi/2$, $\cos 2u\le0$. Therefore $X\le2/3000+3/3000^2+q<1/1000$. At $u\le U-\pi/2$ suppose $Y\ge99978/100000$. It follows that $-\sin2u>9989/10000$ using the bounds on the displayed y coordinate with $U>3700$. In particular $|\cos2u|<1/20$. Now $u/U\le1-\pi/(2U)$ gives

$$Y\le1-\frac{3}{2\cdot3800}+\frac3{20\cdot3700}+\frac{9l^2}2+6l^3+q<99978/100000.$$

This contradiction means that any one-mode competitor uses $X<0.001$ or $Y<0.99978$. At zero gain both inequalities apply.

Use a true regular pair with normalized strengths $9n/10$ and $n/10$ at $U$ and $V=U-\pi+1/64$. Then $(\cos2U,\sin2U)=(0,-1)$ and $(\cos2V,\sin2V)=(\sin(1/32),-\cos(1/32))$. All leakage terms in $x_0$ are favorable. Thus

$$
X\ge(\tfrac1{32}-\tfrac1{6\cdot32^3})/10-q>0.003.
$$

For both pair phases use $9/(2Uu)+6/(Uu^2) < (9/2)l^2$ since both phases exceed 3696. This absorbs the last negative term in the next estimate.

A simultaneous lower bound is

$$Y\ge \frac9{10}(1-9l^2/2)+\frac1{10}
\left[(1-(22/7)/3700)(1-1/(2\cdot32^2))-\frac3{32\cdot3700}-9l^2/2\right]-q>0.9998.$$

The candidate half-strips miss the pair. Both masses lie **inside** the rival prior. This is a counterexample to universal four-row interpolation under a shared hard strength cap. It includes point data and ordered positive-width gates satisfying the hull restrictions. The two-level log-ratio sensitivity law must have the stated acquisition and sign premises when applying the fractional version.

## BU5 · Decision boundary

At weak signal an unrestricted line and a broad continuous mass band admit a conditional four-reading interpolation theorem with quantified slack, and the properly calibrated five-reading sign construction can reject the same family. A no-slack comparison has a boundary where the allowed amplitude cannot reach the exposed high-edge direction. A hard physical cap could restore four-level discrimination. The minuscule nominal exposure in the specific witness can be poorly conditioned, so a data test still needs the actual response norms, timing and noise. A positive set of contrast-box widths follows by the strict margins and continuity of the finite contrast rows at fixed distinct gates. A common affine slope affects the tilt, handled by the uniform coordinate envelopes in this section.

The proper-time H law, freely fitted mass, clock calibration and nonnegative lift are conditional extensions of STO's pinned transfer model. Rank, derivative or moment compatibility gives no signal-to-noise estimate for a real archive.
