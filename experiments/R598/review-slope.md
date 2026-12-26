# R598 · Independent challenge to the two-range derivative and the clock error floor

26 December 2026 · reviewer modulus77 · [frozen questions 1 and 3](PLAN.md) · [P188](P188.md) · [D5-04](D5-04.md). I drafted the separate D6-01 affine-in-inverse-X branch. I did not draft these targets. Checks concern calculus, signs, timing support, held uncertainty and primary clock summaries. My extra analytic margin at the end of this note is a review proposal requiring another challenge if adopted. I used closed forms, exact differentiation and rational inequalities. I did not infer a new source profile, refit clock data, run a field simulation or update historical verdicts.

## P188 · Two finite profiles allowed to vary independently

**Differential challenge.** I differentiated $f_u=s e^{-u/s}$ before inserting response gains. The first, second and third derivatives are $e^{-u/s}(1+u/s)$, $u^2 e^{-u/s}/s^3$ and $u^2(u-3s)e^{-u/s}/s^5$. Thus
$$S f_u=-\frac{u^2(u^2+4us+6s^2)}{2s^4(s+u)^2},\qquad
F'_u=\frac{u^2(u+2s)(2u^2+5us+6s^2)}{s^5(s+u)^3}.$$
Projective terms from either nonsingular reader have zero intrinsic Schwarz derivative and the exponential contribution is $-B^2 (f'_q)^2/2$ on the finite side. This makes the rival-minus-reference slope $F'_q-F'_p-B^2g_q+A^2g_p$ with $g_q= q^2(s+q)e^{-2q/s}/s^4$. Dividing by $g_p$ when p zero fails. The specified normalization by the larger-rate $g_q$ stays positive for all fixed exterior $s>0$. At q zero both profiles are the inverse law and this particular kernel comparison is unavailable.

I differentiated $F'_u$ with u held as an independent variable then divided by $g_q$ with q fixed. I obtain the manuscript coefficient vector $(24,36,36,19,4)$ in increasing powers of $t=u/s$. A separate sign check sets $v=q/s\ge t$. Multiplying the *negative* log slope in s by $(1+t)(1+v)P(t)$ gives the following polynomial, arranged as coefficients of $1,v,v^2$ by rows and powers $t^0,\ldots,t^5$ by columns:
$$
\begin{pmatrix}
48&60&108&95&43&8\\
72&120&180&150&66&12\\
48&120&144&110&46&8
\end{pmatrix}.
$$
Every coefficient is positive. At u zero the original mixed derivative vanishes and a log slope there would be illegal. Integrating across a nonempty interval $[p,q]$ gives a strictly decreasing normalized derivative because the interval contains a positive set of nonzero u. The added $A^2 g_p/g_q$ decreases for $p>0$ and is zero for p zero. The $-B^2$ term is constant. Hence the number of zeros of D is at most two on a connected exterior hull. It is not necessary to know which profile turns first.

**Boundary wording.** In a previous draft I challenged the suggestion that the small-s derivative had unspecified sign. For fixed $p<q$ and finite amplitudes,
$$D'(s)\sim2(q^2-p^2)/s^5>0\quad(s\to0^+).$$
For positive q the two polynomial leading terms arise from differentiating the singular Schwarz contribution. The q-dependent mechanical gain terms in $D'$ decay exponentially in this limit and the p-zero term is identically zero. At an arbitrary **occupied** left endpoint a sufficiently large B can still make the slope negative. The two claims are compatible only when one distinguishes a fixed-aperture endpoint from the limit. The strict comparison of the normalized derivative holds regardless of which sign is seen at that endpoint.

**Reciprocal and zero challenge.** At six distinct equalities the two monotone responses have common direction, independent of calibration order. If both decrease the composition $V\circ U^{-1}$ is still increasing. The six fixed values are then in reverse coordinate order. The derivative-one locations, square-root response intersections and the three Rolle zeros fall inside the occupied hull, because a strictly monotone fractional chart on a pole-free driver hull is invertible there. Opposite orientations can agree in at most one point. If $p=q$ and the squared amplitudes differ, the Schwarz difference is nonzero with fixed sign. Four distinct contacts would give three unit slopes, then one second derivative zero of $(H')^{-1/2}$, a contradiction. When the magnitudes agree, replacing the argument by its reciprocal swaps both coefficient pairs after multiplying by positive X. The normalized orientation is indistinguishable until the independent material sign is known. A reader with zero response, a denominator zero or phase reset cannot repair a lost derivative by taking absolute log gain. A center radius known only up to the common length scalar cannot fix a range in metres.

**Support challenge.** The proof compares the same normalized correction of the two predicted ratios at each live event. For disjoint positive hulls the difference has a zero within each by sign continuity. An identical positive-weight history in clock time need not give the same radial measure after changing clock reduction. A nondecreasing response with a flat digitizer bin can create six artificial equalities. Require strict order or certified one-to-one response on the whole candidate path, including the measured location if response depends on s. In the power-kernel reconstruction the postprocessor has to be shared across the six moments as well as across the two models. Gate-specific processors break the single signed function expanded against the degree-five polynomial. A nominal time interval with zero live area adds no support. At least six actual inverse radii of the master measure are still needed, and separately choosing weights from each candidate allows an exact alias. The [R597 held-mask review](../R597/review-hull.md) explains the finite-mask distinction.

**Scope.** The theorem concerns two exterior shapes with independent constant amplitudes. An arbitrary law $B_q(s)=A\exp[(q-p)/s]$ reproduces $A f_p$ at every s, including the p-zero comparison. A free changing charged source therefore defeats the count. The profile also needs a connected pole-free hull for each fixed material. A constant positive source form factor that multiplies B can be absorbed in B. Adding a constant to the measured log-scale driver instead changes the projective coefficients. Neither can be re-estimated freely at each coordinate. Six-support separation does not prove a uniform price for every nonzero pair, nor a minimum of six for each independently restricted material. **Conditional pass** for the pairwise theorem including arbitrary ordered nonnegative p and q, amplitude magnitude and orientation ambiguity. No empirical range accepted.

## D5-04 · Independent checks of derivative, chord and signed gate prices

**Derivative gate.** Differentiating the expression for $F'_q$ above shows that its s-dependent numerator has degree at most three and all nonnegative coefficients. Its denominator log slope is $5+3s/(q+s)>5$. Thus it falls at fixed q. The preceding mixed derivative makes it grow in q. I obtain $F'_1(2)=5/24$. With $t=q/s$ and
$$
K(t)= e^{2t}(t+2)(2t^2+5t+6)/(1+t)^4,
$$
the exact slope $K'=2(t^2+3t+4)(2t^2+4t-1)e^{2t}/(1+t)^5$ is positive on the nominated interval. In particular $K(1/2)/4=10e/9$. The comparison with $10e/9$ is **weak** at $q=1,s=2$, while $10e/9>3$ is strict. This observation rules out an unqualified strict minimum greater than $10e/9$. The registered derivative threshold still follows because $1-B^2 g_q/F'_q>2/3$ at $|B|\le1$. The inverse law has a constant Schwarz derivative for every fixed signed amplitude. No amplitude lower bound enters the dimensionless cross-gap calculation itself. Such a bound matters for resolving actual levels.

**Chord sign.** For corrected monotone U, write
$$\Phi(x,y)=\frac{U(y)-U(x)}{\sqrt{|U'(x)U'(y)|}}$$
on the increasing orientation, reflecting the level if necessary. The initial slope at $y=x$ is one. Direct differentiation gives $\partial_y^2\Phi=(-S U/2)\Phi$ and $\partial_x\partial_y\ln|U(y)-U(x)|=1/\Phi^2$. The later translated segment has the **smaller** potential because $S U$ increases. A positive inverse law with fixed T has the same potential after translation. Integrating the signed gap over the first-left and third-right grid intervals therefore gives $+\ln(C_1/C_0)$. Reversing the quotient would reverse its sign. For the second contrast use left $[1.2,1.4]$, right $[1.6,1.8]$ and translate by $1/5$. The final end is exactly 2. Thus extension beyond the six registered points is unnecessary for the ideal proof. A broadened radius domain needs its own transfer bound.

On the specified hull $-F_q\le4$ and $f'_q\le1$, so $0<V\le9/4$. The comparisons with the line of unit slope and with the constant potential 9/4 both have the correct sign. For $d=y-x$ the kernel cost term is at least $(\eta h/2)\int_x^y(y-z)(z-x)dz=\eta h d^3/12$. The denominator estimate in L5 gives $\eta h/(6M^4)$ after using $\Phi_1+\Phi_2\ge2d$. Here the maximum d is $3/5$, not the full range span of one. I checked the rounding through the exact inequality
$$
M<\sum_{j=0}^{7}\frac{(9/10)^{2j}}{(2j+1)!}
+\frac{(9/10)^{16}}{17!}\frac1{1-(9/10)^2/(18\cdot19)}<1.140575.
$$
The first omitted term and all subsequent terms have decreasing ratios bounded by that displayed common geometric ratio. Substituting the rational upper sum into $\eta h^3/(6M^4)$ gives a lower bound above 0.0001094238. The original L7 double charge to both rival profiles gives half-price $4.5593080\times10^{-6}$ of the smallest observed gap. A charge of zero on one side would be unjustified in the two-sided design.

**Conditional engineering check.** At positive t the derivative of $(1+t)e^{-t}$ is $-t e^{-t}$. The finite reader's lower bound at $q=2,s=1$ is $3e^{-2}$ times $U_* d_* B_*$. The inverse lower branch is $U_*d_*|A|_{\min}$ if the same material floors apply there as well. With the printed illustrative floors, the smaller predicted minimum gap is $g_0=(1/5)(1/2)(1/100)10^{-8}(3e^{-2})=4.0600584971\times10^{-12}$. For conditional measured half-price $\rho$ the prospective actual level half-width must satisfy $E<g_0\rho/(1+2\rho)$ because the measured separation can shrink by twice the level price. This gives $1.8510889\times10^{-17}$ for the dossier's original conservative gate. The profile interval $1\le q\le2$ and amplitude ceiling 1 must be external under that assertion, even if the data look favorable. A reader orientation, determinant or calibrated gap that can vanish defeats a uniform absolute precision claim.

### Additional challenge · two exact tightenings outside the original conservative proof

These analytical prices were obtained during review and require a second check before independent release. The dossier's conservative price passes without them.

First put $d=y-x$ as in the dossier and $0<\Phi_2\le\Phi_1\le Md$. Direct factoring, instead of bounding numerator and denominator separately, gives
$$
\frac1{\Phi_2^2}-\frac1{\Phi_1^2}
=(\Phi_1-\Phi_2)\left[\frac1{\Phi_1^2\Phi_2}+\frac1{\Phi_1\Phi_2^2}\right]
\ge\frac{\eta h}{6M^3}.
$$
This strengthens the prospective separation floor to $L_3=\eta h^3/(6 M^3)=0.0001248060615\ldots$ on the same supports. No extra physics is used.

Second take five strictly rising printed levels $a,b,c,d,e$ in their registered inverse-radius order. An overall sign reflection handles decreasing input and leaves T unchanged. The two signed ratio products reduce to
$$
\exp T=\frac{(d-a)(c-b)(e-c)}{(e-b)(d-c)(c-a)}.
$$
I differentiate T one row at a time as the difference of the two ordered quartet logs. The signs are $+,-,+,-,+$, the reverse of the [earlier negative-log challenge](../R596/review-scope.md). Allow a simultaneous absolute transfer E in the same level units about the printed entries, and $t=2E/g<1$, where g is the smallest printed spacing. The positive extreme of the shift occurs at $(+E,-E,+E,-E,+E)$. There the two length-two differences $e-c,c-a$ are unchanged and
$$
T_{\rm high}-T_{\rm print}
=\ln\frac{(1-2E/(d-a))(1+2E/(c-b))}
{(1+2E/(e-b))(1-2E/(d-c))}
\le\ln\frac{1+t}{1-t}.
$$
The opposite alternating corner bounds the negative shift in magnitude by the same upper price. For a calibrated subset of the box the corresponding interval is contained inside these rectangular extrema. Thus an improved sufficient simultaneous transfer for a held floor $L_{\rm used}$ is
$$
2\ln\frac{1+t}{1-t}<L_{\rm used},\qquad
E/g<\tfrac12\tanh(L_{\rm used}/4).
$$
For the original L this gives $1.36779865\times10^{-5}$ and a prospective $5.5531906\times10^{-17}$. For $L_3$ it gives $1.56007577\times10^{-5}$ and $6.3338013\times10^{-17}$. These are sufficient budgets, not exact acquisition minima or claims about a real sensor. Using a retrospective common gap without charging the change from the design g would break this conversion.

**Nuisance challenge.** A positive unsynchronized displacement row bounded in inverse-coordinate displacement $\delta s$ from its nominal support costs $D|\delta s|$ when the Lipschitz bound is held on the entire enlarged hull. For a normalized signed reconstruction with total absolute mass K the corresponding upper charge is $KD|\delta s|$. A nonunit row sum would also leak a constant. An omitted reference shift changes the T gate through its common nuisance only once. Charge a residual calibration component in the same normalized level units as measured differences. Applying arbitrary per-level gains eliminates every held separation. Admitting variable gates with no known support or a field-dependent transfer is a different hypothesis. Counting overlapping five-tuples as two independent sigma gains would reuse the middle signals.

**Measurement and disposition.** [Nemitz et al., version 1 p. 10 Table 3 and §2.11](https://arxiv.org/pdf/2008.00723v1#page=10) give marginal errors 509 and 530 in $10^{-18}$ for their first two Sr entries as inspected in [my earlier record review](../R596/review-record.md). The exact printed first difference is 76 of those units. That record gives no independent exterior geometry on the specified grid or signed whole-reader derivative floor. Its marginal errors cannot replace the registered simultaneous cost. The analytical shape floor, chronology, level units and the original nominal gate pass **conditionally**. The design is not demonstrated by the two clock uncertainties. Requiring a common, pole-free calibrated pair and independently held spatial corrections is essential. The two sharpened prices just above belong to the review until challenged separately.
