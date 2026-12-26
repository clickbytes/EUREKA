# R560 · A positive record that one regular mass cannot reproduce at any frequency

E-517 · [Frozen plan](PLAN.md) · [Proof controls](check.py) · [Full result](results.txt) · [Run](RUN-001.md) · [Review](review.md)

**Four exposures of a specified pair of regular modes exclude every single regular matter-era mode at positive frequency.** The signed comparison works despite an unknown constant clock zero, finite exposure, closed errors on both sides and an unrestricted alternative amplitude. It applies to the log-square model and, with separate bounds, to the fractional convention for STO N12. The epochs for the illustrative small masses lie millions of years apart.

## BE1 · A witness with no singular branch

Use the [regular law](../R554/NOTES.md), the [common profile reduction](../R555/NOTES.md) and [the interval lemma](../R559/NOTES.md) at c811aa6. Set $p_1=\arcsin(1/4)$, $p_2=\pi/2$, and coefficients $A>0,A/512$. In calibrated square units at the four **center points** the readings after dropping the free zero are

$$Y_* = A(33/512,\ 15/256,\ 27/512,\ 735/16384)^T.$$

The nodes are $1/16$ and 1 with moment weights $A/256,A/512$. Thus

$$(d_0,d_1,d_2)_*=A(3/512,\ 9/4096,\ 129/65536).$$

The energy, frequency content and initial regular amplitudes are model inputs. Both field histories are finite at the origin by construction. The competitor uses a single bounded matter-era solution at any $p>0$, any nonnegative amplitude F and a free constant baseline. We assume an incoherent positive sum in the generating signal. A square of a coherent sum would introduce cross terms.

For a proposed four-reading calibrated vector Y compute

$$P(Y)=d_0-2d_1,\qquad Q(Y)=4d_2-3d_1.$$

Here P and Q are signed contrasts, distinct from the force and frequency coefficients used in earlier studies. For the control, $P_*=3A/2048$ and $Q_*=21A/16384$. Both are strictly positive. A single square is forced by R559 to give at least one nonpositive contrast. This is a joint sign test with a logical alternative. Neither single sign by itself suffices. For example $z=1/16$ gives positive P and negative Q. At $z=1$ the signs are reversed.

## BE2 · Proper widths

Use proper-time windows with support midpoint $jT$, relative timing centroid $(1+h^2)/(1+h^2/3)$ and physical centroid $jT(1+h^2)/(1+h^2/3)$ with $r=t/(jT)$ and $h=1/1000$. Each normalized exposure has density $r^2/Z_h$ on $[1-h,1+h]$ in the relative coordinate of [R559](../R559/NOTES.md). Its duration is $2hjT$. This means different absolute durations in the four rows. The epochs are disjoint. With $G_j(p,r)=\sin^2(jpr)/(jr)^2$ an arithmetic mean differs from its point control by at most

$$
\left|\langle G_j\rangle-G_j(p,1)\right|\le h^2(1/j^2+p^2)/3.
$$

Indeed $Z_h=2h(1+h^2/3)$. The shaped average is the uniform relative average of $\sin^2(jpr)/j^2$ divided by $1+h^2/3$. Its first spatial derivative term vanishes by symmetry in that uniform average. The absolute second derivative is at most $2p^2$, and the second central moment is $h^2/3$.

The average of a log followed by exponentiation has another error. For any positive V within $[l,u]$, the arithmetic minus geometric mean is between 0 and $(\sqrt u-\sqrt l)^2$ by [R556 BA5](../R556/NOTES.md). For $s_j(p,r)=\sin(jpr)/(jr)$, $|\partial_r s_j|\le jp^2/2$ by the integral of a cosine. For $V=1+A s_j(p_1,r)^2+(A/512)s_j(p_2,r)^2$, the square root is a vector norm. Its squared range is at most $Aj^2h^2(p_1^4+p_2^4/512)$. Combining with the previous arithmetic bound gives an ideal record within $10^{-6}A$ of the point center in each row, even under the geometric convention. The rational checks use $\arcsin(1/4)<3/10$ and $\pi/2<11/7$. They concern the generating pair only.

## BE3 · A strictly positive margin

The original four-reading coefficient norms of P and Q are 4 and 7. Both rows annihilate a constant. For every vector within $\Delta=A/10000$ of the point center up to a common zero,

$$P\ge A(3/2048-4/10000)>A/2000,\qquad
Q\ge A(21/16384-7/10000)>A/2000.$$

Both margins leave slack for rounding. This rules out any **arithmetic** single-frequency record in that tube, even if the fitted frequency is far beyond the original example. For a clock obeying $Y=Y_0+k S$ with positive square signal S and common nonzero known signed gain k, use $Y/k$ for this test. If each hypothesis allows errors $|\Delta Y_j|\le|k|A/40000$ about each ideal gated reading, a shared observation would place the alternative inside the tube since $10^{-6}+2/40000<1/10000$. This use of two closed budgets is deterministic. A shared error on an observed vector is carried through the original rows. When directly testing a measured Y against a single competitor, only its own residual budget enters.

## BE4 · A log of a fractional quadratic, with no upper bound on the candidate strength

Here $Y=Y_0+k\ln(1+S)$, $0<A\le1/1000$. The exponential is applied after dividing by the known nonzero signed k. A positive scale average followed by log is handled first. An average of log readings requires the extra argument below. Assume that the log clock zero is constant across the four proper epochs. All other sensitivities are fixed. These laws require a transfer calibration beyond a mere differential sensitivity.

### Put the two ideal records on the same scale

Divide each exponentiated ideal reading by the true constant baseline $\exp(Y_{0,*}/k)$. The unknown positive relative baseline B of the alternative is still free in the proof. Neither baseline has to be inserted into a measurement to compute a sign, since their ratio is positive. Write $G_j$ for the candidate's transformed reading. The upper bound on the generating ratio is $1+(513/512)A/(1-h)^2<1+1.01A$. The preceding shared-error comparison gives a ratio mismatch of at most $\exp(A/20000)-1$ relative to the true ratio. Since $e^x-1\le x/(1-x)$ for $0\le x<1$, after including BE2 we have

$$|G_j-(1+Y_{*,j})|\le \delta A,\qquad\delta=56/10^6.$$

For gates averaging the scale, the vector G is already an arithmetic average of $B(1+F s_j^2)$. It contradicts BE3. For an instrument averaging the log, $G_j$ is a geometric mean of the same expression. A broad high-frequency competitor can have different representative times in each gate. The R553 representative-point trick would lose the common weighting used in R559. Retain the actual integrals here.

### The data force a non-small visible phase somewhere

Let $z=\sin^2(pr)$ for the competitor, $M=\max z$ on the gate, $V=F/(1-h)^2$ and $D_{ij}=\ln G_i-\ln G_j$. The offset of the logarithm cancels. The first three readings restrict

$$0<D_{12}<0.006 A,\qquad D_{13}/D_{12}<20/9.$$

Indeed $Y_{*,1}-Y_{*,3}=6A/512$ and $Y_{*,1}-Y_{*,2}=3A/512$. Divide these positive differences, enlarged and reduced respectively by $2\delta A$, and multiply by the derivative ratio $(1+1.1A)/(1-\delta A)$ for log. This is below $20/9$. For the first bound use $(3/512+2\delta)/(1-\delta A)<0.006$.

A constant alternative fails. For $F>0$ define $\gamma=F s_1^2/(1+F s_1^2)\in[0,1)$ at each r. The point log differences inside the common integral are

$$-\ln(1-\gamma z),\qquad -\ln(1-\gamma z(8/3-16z/9)).$$

If $M\le1/4$ then $8/3-16z/9\ge20/9$. Convexity of $-\ln(1-x)$ through zero would give $D_{13}\ge(20/9)D_{12}$. At a node both differences vanish, and the inequality holds without division. Hence $M>1/4$.

### Control the amplitude at every phase wrap

We claim that the **unweighted** phase average of $\sin^4 x$ over the interval $I=[p(1-h),p(1+h)]$ exceeds $1/1024$. Put $\ell=2ph$.

- For $\ell\le1$, at a maximizing point $|\sin x|>1/2$. In at least one direction the phase interval continues for $\ell/2$. On a subinterval of length $\ell/4$ the Lipschitz bound gives $|\sin x|>1/4$. The claimed fourth moment follows.
- For $\ell\ge1$ the unweighted mean of $\sin^2 x$ is at least $(1-|\sin\ell|/\ell)/2\ge1/16$. Sinc decreases on the argument interval from 1 to π by the derivative argument in R557. Use $\sin 1\le1-1/6+1/120<7/8$ and $1/\ell\le1/\pi$ beyond π. Squaring the mean bounds the fourth moment below by $1/256$.

Write $L_j=B(1+F\langle s_j^2\rangle)$ for the ideal arithmetic record. The first difference of the log ratios is bounded below by the integral of $\gamma z$ because $-\ln(1-x)\ge x$. Therefore

$$
D_{12}\ge \frac{F}{1+V}\frac{\langle\sin^4 x\rangle_{\rm uniform\ phase}}{1+h^2/3},
\qquad \frac V{1+V}\le\frac{1024(1+h^2/3)}{(1-h)^2}D_{12}<7A.
$$

This proves $V<8A$ from the competing record itself. Large hidden amplitudes near a dark node have already been removed by the first-three-reading contrast ratio.

### Control the log averaging gap with that bound

Let $J_j=L_j-G_j\ge0$. Taylor's inequality $\ln(1+x)\ge x-x^2/2$ for $x\ge0$ and $e^x\ge1+x$ give

$$
J_j\le\tfrac12BF^2\langle s_j^4\rangle
\le \frac V2 (L_1-L_2).
$$

For the second inequality use $|\sin(jx)|\le j|\sin x|$ and $s_1^2-s_2^2=\sin^4(pr)/r^2$. The baseline B may be unknown and arbitrarily large before fitting. It cancels in this comparison. With $L_1-L_2\le G_1-G_2+J_1$, the data imply $L_1-L_2<0.007A$ and $J_j<0.000028A$. Thus every competing arithmetic vector L would be within $(0.000056+0.000028)A<A/10000$ of $1+Y_*$ in every row. That contradicts BE3. This closes the exposure-order transfer without placing an external cap on F or a frequency ceiling. The arithmetic comparison uses a known common density across the four relative gates. Moving the origin or altering the relative kernels could defeat the implication.

## BE5 · What is physically assumed?

The map $\omega=m/\hbar$ is a separate free-mode premise. The choice of A requires an independent amplitude premise. At T with $p_{\rm low}=\arcsin(1/4)$, the high-to-low frequency ratio is $\pi/(2\arcsin(1/4))<2\pi<254/37$, fitting inside the [illustrative R513 mass ratio](../R557/NOTES.md). This uses the free oscillator on a putative matter background. Choosing the lower illustrative mass gives a spacing near 0.71 million years and a first-to-last center span near 2.14 million years. The full durations are $2hjT$. See [R562](../R562/NOTES.md) for the short-span obstruction. All numbers scale with the chosen dimensionless A. The amplitude floor is a property of the constructed pair. If both strengths tend to zero the certified absolute tolerance tends to zero too. The threshold $A\le1/1000$ in BE4 is an extra true-signal premise reserved for the log transfer.

The two components were selected in the known proper-time regular branch. The hypotheses assume equal sensitivity conventions, positive composition weights, no interacting terms, no additional reference drift and no locally sourced profile. Responses of opposite signs, other potential histories or a freely adjustable phase need separate tests. STO's [pinned N12](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L159) supplies a candidate field history. Its interpretation as an exactly calibrated clock and the independent second mode are additional. No experimental levels are supplied by this construction.
