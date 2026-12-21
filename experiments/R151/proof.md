# R151 · One noisy reference and four uncertain work readings

[Plan](PLAN.md) · [Certificate](check.py) · [Log](RUN-001.md). P094/F01–02 and R146 at fccf67e, lab pins in [baseline](audit/baseline.txt). The nominal example, single-work proposal and suggested numbers are development controls. The box theorem below is an analytical extension. No stochastic or experimental claim.

## 1. Complete test, including outside the small box

Use numerical values in J and inverse J. One inertial lab, independent displayed work, one common raw gain and distortion. Write $a,b,c,d$ for latent displayed works in the order of the plan (here c is a work, not light speed). Clip their independent closed error bars to $(0,4]$. The two near readings are independent. Require $a<b,c<d$ by monotonicity of the shell. Let $Z_X=X/(1-tX)$, $t<1/4$, $m=rM$ in J, $P=1/C=1/(r\rho)^2$ in inverse square joules. In a pair $(a,b;j,k)$ the dial squares are j,k and responses are 1,0.

Dividing $x^2=PZ(Z+2m)$ by Z and taking a divided difference gives

$$P_{ab}=(1-at)(1-bt)(k/b-j/a-(k-j)t)/(b-a),\qquad F=P_{ab}(5,32)-P_{cd}(8,18)=0.$$

Keep the entire cubic. For each root require $P>0$ and, per pair, $u=Z_b/Z_a,\ y=k/j,\ \sqrt y<u<y$. Indeed $y=u(u+2m/Z_a)/(1+2m/Z_a)$, whence

$$m=Z_a\frac{u^2-y}{2(y-u)}=\frac{j/(P Z_a)-Z_a}{2},\quad
S=\frac{(m+Z_a)(m+Z_b)}{m(Z_b-Z_a)},\quad A=-Sm/(m+Z_b).$$

These reconstruct all rows with positive m,S. Conversely these tests are necessary. The rest prediction is
$$R=A+S=\frac{u}{u-1}\left(1+\frac{2(y-u)}{u^2-y}\right).$$
Both positive factors decrease strictly. Use the same single constraint $|y_0-R_1|\le\varepsilon$ for the entire first state. All remaining scale choices are $r>0,\rho=1/(r\sqrt P),M_i=m_i/r,h=rt$. For true independent $Q>0$, $\lambda=(m_2-m_1)/(rQ)$ still ranges over a ray for nonzero difference. For a displayed **net** positive gap $Q'$ through this same map, $\lambda=(m_2-m_1)(1-tQ')/Q'$ within domain. Subtracting separately distorted levels does not implement this map. Zero gap supplies no ratio. Branch selection alone fixes neither t nor the scaled masses when works vary.

General exact procedure for rational or real algebraic inputs. Clear only strictly positive denominators. For fixed works isolate distinct real zeros of the actual nonzero polynomial by Sturm counts, testing all signs there, including intermediate and multiple roots. Strip vanishing leading coefficients first. A nonzero constant gives no answer, an identity retains every surviving sign cell. For uncertain works project the displayed constraints by real closed field quantifier elimination (for example full sign-invariant cylindrical algebraic decomposition with variable order output first, then t,a,b,c,d, retaining lower-dimensional cells). For a rest image append $s=R_1$, for a measured record impose its one error bound. For collision use two copies, equate works only for the common-vector question and require $(R_1-R'_1)^2\le4\varepsilon^2$. Test distinct roots by strict order for a shared vector. In the regular box below assign opposite signs of $F_t$ to the copies. Outside proven continuation use the full projected model tuples, without assuming global branch labels. This handles empty domains, changes of degree and poles. The general projection is a decision recipe, not a claim of having executed large-box CAD.

## 2. Controls

At nominal works $F=(1-t)t(16t-1)$. The pole at 1 is outside. Substitution gives

| t | C | m1,m2 | R1,R2 | slope for 1 J net |
|---|---|---|---|---|
| 0 | 1 | 2,7/2 | 2,18/7 | 3/2 |
| 1/16 | 1024/315 | 248/35,408/35 | 535/372,835/408 | 30/7 |

The two closed rest bands are disjoint iff $\varepsilon<209/744$. At equality both include $1279/744$. Observing 2 specifically rejects the other fit iff $\varepsilon<209/372$. Exact 3 rejects both. Different detector units require separate calibrations.

For a common gain $k_g=1+g$ with $-1<g\le0$, L fixed at 4 J, multiply the nominal works by $k_g$. Then $t=t_0/k_g$, $Z=k_g Z_0$, $m=k_g m_0$, $C=k_g^2 C_0$, unchanged rest. The second branch exists only for $k_g>1/4$. Scaling the net gap as well preserves its slope. Holding its displayed value fixed instead requires the general formula above.

Vary only d (called b in the single-work question). Exactly
$$F=\frac{1-t}{d(d-1)}N,\quad N=(26d^2-36d)t^2+(41d-21d^2)t+d^2+7d-18.$$
The removed factor has no allowed zero. The discriminant is $d(d-1)(337d^2-1969d+2592)$. On [1.996,2.004] the upward parabola has its vertex inside [−.05,.09], positive endpoint values and $N_d>0$ throughout that rectangle. Check the derivative at both d ends since affine in d, then use monotonicity for N. The vertex test follows also from $t_v=(21d-41)/(52d-72)$. All roots in this strip pass both ratio tests, hence original rows. Thus two, one double, then none across $d_*=(1969-\sqrt{382945})/674$. The lower root increases and the upper decreases until contact. Here $R_1=2(t-1)(6t^2-3t+1)/(9t^2-2t-1)$ decreases. Even with different d in the two fits the nearest predictions both occur at $2+w$. Half their difference is 0.230449264 and 0.071673780 at w=.001,.003 respectively. At contact the gap infimum over distinct paired roots is zero and unattained.

## 3. Sharp four-work result

Use $0\le w\le .0011$ J for the certificate. Define
$$D(w)=(1+w,4-w,1-w,2+w),\qquad G(w)=(1-w,4,1+w,2-w).$$

On $J=[-.02,.09]$ both pairs pass the ratio tests by monotonicity in t and the two works. $F_{tt}>0$, endpoint F positive and endpoint slopes negative then positive. The cubic coefficient is negative, so F remains positive to the left. The certificate bounds F at 1/4 strictly above zero. The third cubic root therefore lies beyond 1/4 since the leading term is negative and there are two interior roots whenever the minimum is negative. Even for a positive minimum the derivative is a downward parabola positive at .09, so F has no interior minimum to the right of .09 before the pole.

On J, $F_a,-F_b,-F_c,F_d>0$. Hence D maximizes F pointwise and G minimizes it. The minimum over J for D increases strictly and continuously with w. It starts negative and is positive by .0011. Define $w_*$ by its unique zero. Equivalently isolate the first positive discriminant zero of the numerator of $F(D(w),t)$, giving
$$56966/56104837 < w_* < 609339/600127537\quad\text{J}.$$
There are exactly two simple admissible roots $t_-<t_+$ throughout the box for $w<w_*$. At equality only D has a double root. The opposite corner retains both roots. G is the correct clipped endpoint.

**Why the same corner minimizes the separation even for different latent works.** Since $u_t>0$, along either simple root the derivative of R in work j has the sign of
$$(F_j-F_t u_j/u_t)/F_t.$$
For the first pair $u_a/u_t=-(1-bt)/(a(b-a))$ and $u_b/u_t=(1-at)/(b(b-a))$, with zero entries for c,d. For the other detector exchange the pairs. The certificate proves the corrected numerators have the same strict signs as the raw partials for both detectors. Therefore, for either detector in its own units, writing $R_\pm(H)=R(H,t_\pm(H))$,

$$S_-=[R_-(D),R_-(G)],\quad S_+=[R_+(G),R_+(D)],\qquad
\boxed{\varepsilon_*=\tfrac12[R_-(D)-R_+(D)]}.$$

Continuity along the corner segment fills each interval. The error sets add closed $[-\varepsilon,\varepsilon]$. Uniform separation holds exactly for $\varepsilon<\varepsilon_*$. At equality choose D in both worlds and the midpoint reading, with opposite reference errors. This proves sharpness even if true works must agree. For $w=.001$ the common D gives $t= .02937944236,.03702826622$, rest predictions 1.69721384222 and 1.63046200331. Thus 0.033 is safe, 0.034 permits the shared record 1.66383792276. The state-2 threshold is 0.03138007630 in that detector's units. Branch intervals are not point estimates.

At $w=w_*$ remove the shared endpoint from both simple-root images and count the double solution once. Distinct simple fits never coincide exactly there. Every positive error permits collision by approaching D along smaller boxes. For larger boxes this same sequence still works. With different latent works even **zero** error can then alias local opposite branches. D at the first fold is interior to the larger box. At fixed a,b,t the Jacobian of $(F,F_t)$ in c,d is positive on the certified strip. The implicit function theorem permits small opposite slopes at F=0 with unchanged first-pair ratio. To make even t different, vary t slightly and solve for a to keep u fixed ($u_a\ne0$), then adjust c,d as before. Both worlds continue from the small-box simple roots near the fold by local coordinates $(a,b,t,F_t)$ on F=0. For a shared exact work vector R strictly decreases in t throughout the physical domain, precluding two different roots at one exact rest value for any w.

## 4. A discriminating extra setting

At $w=.0001$ the thresholds are 0.2657993574 and 0.2484736901 in their respective channels. With error .30 in each separately specified native unit neither ensures uniform separation. Instead set state 1 at $x^2=12$ and measure work independently again with the same w. An observed 2 J admits the nominal lower fit (moving response $1/2$ by interpolation, with the same .30 error allowed). Every upper fit has $.061<t<.064$. On this band and the work box the predicted
$$x_3^2=Z_3[5/Z_a+P(Z_3-Z_a)]<12$$
for $|X_3-2|\le .0001$. Thus this record rules out the upper fit using work alone even if the response is ignored. The nominal upper fit would require about 2.056458 J. This is a conditional design comparison, not a universal optimality claim. Neither setting breaks the r gauge.

## Reproducible sign proof

The executable certificate encloses coefficients with exact rational interval operations. On a single t interval $[l,h]$ with degree n it bounds every Bernstein coefficient
$$b_k=\sum_{j=0}^k \frac{\binom{k}{j}}{\binom{n}{j}}\frac{(h-l)^j}{j!}p^{(j)}(l).$$
Positive lower bounds prove positivity by the nonnegative partition of unity. No point grid is involved. The derivative checks even widen the clipped bound symmetrically. Rational root isolations precede decimal reporting. They check algebra and signs, not detector physics.
