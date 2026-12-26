# R582 · A five-level shape test with changing matter fractions

E-539 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Symbolic controls](check.py) · [Full result](results.txt) · [Review](review.md)

**A finite ratio of two positive affine masses retains the drift obstruction at every nonnegative amplitude when the fractional scale shift follows a single matter square.** The proof allows the mass fractions of both materials to change with the field. This conditional way to compare S2 and one interpretation of N12 dispenses with a frozen local log sensitivity at every epoch.

## CA1 · Treat the ratio as the actual clock law

Use [R581](../R581/NOTES.md) and [the STO input of R546](../R546/NOTES.md) at the pin in [the plan](PLAN.md). Let A and B be two distinct reference fractions in $[0,1]$. For a dimensionless local square $z=u^2$ of the field in proper time $t>0$ assume $R/R_*=1+z$, with fixed common mass coefficients, constant signed normalization and

$$u''+2u'/t+w^2u=0,\qquad
f=F(z)=\frac{\ln(1+A z)-\ln(1+B z)}{A-B},\qquad
F'(z)=\frac1{(1+Az)(1+Bz)}.$$

This sets $w>0$ in inverse proper time. An arbitrary nonnegative field strength is absorbed into u. The branch bounded at a common origin is admitted. On a positive interval an arbitrary phase works too. The normalization removes the sign reversal when labels are exchanged. Raw exponent sensitivity for averaging the mass ratio is $A-B$. A free affine log baseline corresponds to an independent positive exponential drift of that ratio. Treat this oscillator, direct mass ratio, shared origin and local time as extra hypotheses. An atomic transition needs its own response law.

Use $x=wt$ for differentiation, write a dot for its derivative and let $\theta$ be the angle of $\dot u+i u$. For a nontrivial state $\dot\theta=1+2u\dot u/[x(u^2+\dot u^2)]$. If $x\ge4$ this is strictly positive and bounded above by $1+1/x$. Impose on the entire timing hull $[t_a,t_b]$

$$ w_- t_a\ge4,\qquad W(t_b-t_a)+\ln(t_b/t_a)\le\pi/2,\qquad 0<w_-\le w\le W.$$

The sign and angle bounds apply with each rival frequency separately. At most one node or turn is interior. Thus each strict sign region of $\dot f$ is connected or empty. The late lower bound here makes the cheap matter-specific angle estimate sufficient.

## CA2 · Work away from nodes and turns

At a field node $\ddot f=2\dot u^2>0$. At a turn $\ddot f=-2u^2 F'(u^2)<0$. Both formulas use the nontrivial branch. On each remaining interval define

$$y=u/\dot u,\qquad h_C=Cz/(1+Cz),\qquad
\eta=h_A+h_B,\qquad K=h_A(1-h_A)+h_B(1-h_B).$$

Here y is dimensionless, and $\dot y=1+2y/x+y^2$ by the matter equation. From $\dot z=2z/y$ we have $\dot\eta=2K/y$. Direct differentiation gives

$$
\ddot f=2F'(z)\dot u^2 D,\qquad
D=1-2\eta-2y/x-y^2,\qquad
\dot D=-4K/y-2(y+1/x)(1+2y/x+y^2)+2y/x^2 .
$$

At any inflection the sign of the third derivative equals that of $\dot D$. For $y>0$ this is strictly negative since $1+2y/x+y^2\ge1$ and $x\ge4$.

## CA3 · Negative slopes around the small denominator

For $y=-r<0$,

$$
\dot D=4K/r+2(r-1/x)(1-2r/x+r^2)-2r/x^2.
$$

If $r\ge2/x$ the last two terms sum to at least $r(1-3/x^2)>0$ because the quadratic factor is at least $1-1/x^2$. If $0<r<2/x$, at $D=0$ one has

$$1/2<\eta=(1+2r/x-r^2)/2\le17/32,\qquad K=\eta(1-\eta)+2h_Ah_B\ge255/1024.$$

Now $4K/r\ge255/128$ while the other two terms together are at least $-1/2-1/16$ by $r\le1/2$ and $0<1-2r/x+r^2\le1$. This excludes a backward crossing even in the region where the naive sign of $r-1/x$ fails. Dropping the composition derivative there would lose the proof. Thus every inflection on the negative-slope branch has strictly positive third derivative.

## CA4 · Five reported values

At a fixed nonzero level the equation $\dot f=c$ can have at most two interior solutions. All such solutions must be on one sign interval. Three would give two distinct curvature zeros of the same strict crossing orientation there, impossible by continuity. The zero level has at most one interior solution. Therefore $a+bt+f(t)$ cannot have four distinct roots relative to an affine proper-time line by Rolle's theorem. The dark solution or zero sensitivity admits only an affine trend.

Apply the same order-preserving acquisition to the line and each trial. For log means use any fixed nonnegative normalized gates on strictly ordered disjoint supports. For a log after averaging the true positive ratio, report the normalized signed transfer of [R580](../R580/NOTES.md) with $\gamma=A-B$. Its order is preserved for either sign. Five strict alternating levels around the proper comparator imply five ordered points and four roots, contradicting the previous paragraph. With common translated shapes the line offsets are shared, so the five triples of [R577](../R577/NOTES.md) apply directly in calibrated units. Use the actual line scores if the weights vary. Rival strengths, frequency, zero and slope remain free. The argument does not constrain the strength at any turn.

## CA5 · Which STO branch has actually been tested?

Both factors $1+Cz$ are positive for the stated reference fractions. A vanishing share of one material returns an ordinary logarithm after response rescaling. Equal shares annihilate all raw contrast even though the divided limit exists. A formal double-zero reference has $F'=1$ but supplies no raw instrument with different shares. A zero driver gives a pure fitted line. Negative coefficients, a varying ratio baseline inside the nonlinear response, separate affine corrections by row, overlap or too large a phase window need their own argument. If the **logarithmic** scale law holds, replace z in the two finite mass factors by $e^z-1$. The CA2 derivative formula then changes. This proof targets the fractional convention. [R585](../R585/NOTES.md) compares them at finite accuracy. A remaining one-mode fit under any other response leaves the underlying clocks undecided.
