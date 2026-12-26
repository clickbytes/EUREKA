# R605 · Independent divided-difference audit of the four neutral rows

[Frozen target 2](PLAN.md) · [D6-01 execution](D6-01.md). EUREKA 7fb6334, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Internal challenge by stars77. Retrospective. I challenged the level transform, variable-coupling rival, polynomial proof, three-label escape and primary transfer premises. I also obtained a sharp extension of the light-branch boundary by divided differences. The extension requires a separate challenge before adoption. No acquisition, free response fit or change to a pinned coefficient.

## Native plane and atomic premise

The [pinned A-S1 input](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py#L3) has nonnegative matter coefficients and two positive dimensionful scales. Four whole-atom occupations at each site give $R=SC$ with S of shape sites by two. A third singular direction rules out that extension when transfer errors and common biases are bounded in the original levels. A common positive site unit rescales each row, and a fixed nonzero material multiplier rescales a column. Each preserves rank. A fixed additive optical origin generally does not. Extending the measured finite positive segment slightly beyond its endpoints in the native positive orthant gives positive coefficient pairs and positive interior interpolation weights, proving unassigned two-scale sufficiency. An externally held pair of scale histories need not coincide with those weights.

For each isotope the two-by-two map from the two masses to $(U,C)$ has rows $(-1,4)/3,(-4,4)/3$. Its determinant is $4/3$, **positive in that order**. The inverse determinant is $3/4$. The level equations in L2 invert correctly. Moving both asymptotes before both gaps then performs one additional odd column swap in the full four-row representation. Rank, gap signs and all zero tests survive either orientation convention. Use the explicitly signed determinant of the corrected triple, after the declared permutation. The initial local determinant sign discrepancy was sent to the lead for correction. Normalize only after paying for the same $U_H$ in every component. If its simultaneous support contains zero, preserve native normals. With a live constant column, vanishing of every three-site minor containing that column exactly checks global collinearity by fixing two distinct corrected vectors and comparing every other one to their difference. Testing just one preferred minor permits an untested excursion in the fourth column.

For a point nucleus the nonrelativistic relative kinetic denominator is $1/m_e+1/m_N$ and the leading ground binding is $\alpha^2\mu c^2/2$, with one quarter for 2S. [CODATA 2022, p. 11, finite-mass spectrum](https://arxiv.org/pdf/2409.03787#page=11) distinguishes this leading reader from higher nuclear and recoil terms. The prescribed positive rest masses yield
$$g=\beta z(1-z),\quad q-g=\beta z^2(T-1)/T,\quad d=T+x(T-1),\quad x=z/(1-z).$$
At $T>1$, $q>g>0$ the two latter ratios fix $x=T(q-g)/[g(T-1)]$ and $d=Tq/g$. Require $0<g/[z(1-z)]<1$ and matching external coordinates where held. With d constant the four recovered functions before normalization are spanned by $1,x,x/(1+x),dx/(d+x)$. After clearing the common denominator their combination is a cubic. Its evaluation at $-1$ and $-d$ kills the two independent pole coefficients when the cubic vanishes identically. Thus four distinct positive x suffice for rank four in this stronger branch. If d is free and $\beta$ varies, the card's $g=GT$, fixed-d rival forces $q=Gd$ and restores collinearity wherever $0<GT<z(1-z)$. The other rival $T=1+1/(a-x)$ yields $d=(1+a)/(a-x)$ and $q=G(1+a)(T-1)$. Both require a held response family for any prospective use.

## Four distinct labels and the original polynomial

At fixed $\beta>0$ with live varying $p=z(1-z)$ and rank two, let $T=a+bp$ and $(q-g)/\beta=C+Dp$. The signed polynomial in L7 has coefficients in **ascending** order
$$-aC,\quad -aD-bC,\quad a(1+D)+b(C-D)-1,\quad b(1+2D),\quad -b(1+D).$$
At $b=0$ the constant and linear terms force $C=D=0$ in the identity case. Then $a>1$ defeats the quadratic. At $D=-1,b\ne0$ the cubic has nonzero leading term. In genuine degree four the sum S of four distinct roots gives $(1+2D)/(1+D)=S$, while their product is $aC/[b(1+D)]$. For $0<z_i<1/4$ this gives $-1/2<D<0$. Positivity of the contrast forces C positive. Thus $a,b$ have the same sign and $T_i>1$ makes both positive. The resulting increasing contrast contradicts the strictly decreasing line $C+Dp$. This verifies the registered obstruction. Five distinct labels with a live p cannot be roots of a common nonzero quartic. At the extreme $z=0$ and dark charge the ratio inversion loses its premises. At repeated p check the duplicates without dividing by the separation.

## Independent finite extension with a sharp boundary

Assume now $0<z_1<z_2<z_3<z_4<1/2$, fixed $0<\beta<1$, and only $d_i>1$ free at each label. This is broader than the originally registered four-label support. Define $p_i=z_i(1-z_i)$ and view $f(p)=z^2$ on the increasing inverse branch. Write $f[ijk]$ for a divided difference in p at those labels. The relevant derivatives satisfy
$$f'(p)=\frac{2z}{1-2z}>0,\quad f''(p)=\frac{2}{(1-2z)^3}>0,\quad f'''(p)=\frac{12}{(1-2z)^5}>0.$$
Every first, second and third divided difference on distinct ordered nodes is positive by the interpolation mean-value theorem. A rank-two print requires T affine in p and
$$f(p_i)(T_i-1)=(C+Dp_i)T_i.$$
The right hand side is quadratic in p. The third divided difference of the left side for $T=a+bp$ equals
$$(T_4-1) f[1234]+b f[123].$$
Since $T_4>1$, it forces $b<0$. Hence $T-1=\lambda(s-p)$ with $\lambda>0$ and
$$s=p_4+\frac{f[123]}{f[1234]}>p_4.$$
This independently eliminates constant T. Define the unique polynomial of degree at most two, Q, interpolating $(s-p_i)f_i$ at the four labels. Its existence follows from the vanishing third difference. Lagrange interpolation at the first three labels evaluated at s gives
$$Q(s)=\prod_{i=1}^{3}(s-p_i)\,f[123]>0.$$
Indeed $(s-p_i)$ in each observed value completes the same three-factor product in the interpolation weight. If T is admissible, $Q(p)=(C+Dp)(r-p)$ as polynomial identity with $r=s+1/\lambda>s$. In particular Q must have a zero **beyond** s.

Determine the quadratic coefficient J and the sign at zero by lifting Q back to z. The polynomial
$$z^2[s-z(1-z)]-Q(z(1-z))$$
has leading coefficients $1-J$ and $-1+2J$. It has four prescribed distinct roots. If $J=1$ the cubic coefficient remains one and this is impossible. Comparing the leading pair and the value at zero to $(1-J)\prod_i(z-z_i)$ gives
$$J=\frac{1-S}{2-S},\qquad Q(0)=-\frac{\prod_i z_i}{2-S}<0,\qquad S=\sum_i z_i<2.$$
If $S\le1$, Q is convex or linear. Its secant from zero to s has positive slope, so Q stays strictly positive beyond s. This contradicts the necessary root. If $S>1$, Q opens downward and tends to negative infinity. Since $Q(s)>0$ there is exactly one larger real root $r>s$. Set
$$T_i=\frac{r-p_i}{r-s},\qquad d_i=1+(1+x_i)(T_i-1),\qquad C+Dp=Q(p)/(r-p).$$
The last quotient is a polynomial line after cancellation. All $T_i>1$, all $d_i>1$, and $f_i(T_i-1)/T_i=Q(p_i)/(r-p_i)$. Thus $q_i$ and $T_i$ are affine in $p_i$, while $g_i$ varies. Positivity of the original levels follows from the point law. The acquisition has rank exactly two. This constructs a converse without assigning any measured residual to a calibration.

**Consequence.** On this increasing branch with d otherwise unrestricted, the four-label escape exists exactly for $S>1$. The original small-x result follows with room to spare, and equality at S one still forces rank at least three. As a rational witness choose $z=(4,5,6,7)/20$. Then $S=11/10$, $s=119/400$ and
$$Q(p)=-p^2/9+319p/3600-7/1200,\qquad Q(s)=77/7200.$$
The root $r=(319+\sqrt{68161})/800$ lies above s. Substitution of the four p values $(4/25,3/16,21/100,91/400)$ into Q reproduces each $(s-p_i)z_i^2$ exactly. The corresponding d history may be independently excluded by a held nuclear or beta-decay support. The witness prices mathematical positivity, not measured deuteron stability at those hypothetical sites. The proof does not cover nonmonotone p histories straddling $z=1/2$.

## Three live labels: explicit escape without a search

For any three distinct ordered labels on the same increasing branch fix an arbitrary real $r>p_3$. Let $F_r(p)=f(p)/(r-p)$. Its second divided difference is
$$F_r[123]=
\frac{f_1+(r-p_1)f[12]+(r-p_1)(r-p_2)f[123]}
{(r-p_1)(r-p_2)(r-p_3)}.$$
This is just the product rule for divided differences and $1/(r-p)$ on the hull. Every summand of the numerator is positive. Define
$$k=\frac{f[123]}{F_r[123]},\qquad T_i=(r-p_i)/k,\qquad d_i=1+(1+x_i)(T_i-1).$$
Then $0<k<r-p_3$ by retaining the last numerator term and the strict positive remainder. Therefore each $T_i>1$. The second divided difference of $f-k F_r$ is exactly zero and $f_i-k F_r(p_i)=z_i^2(1-1/T_i)$. All four neutral occupations consequently have a live two-dimensional span over these three labels. This also verifies the boundary sign argument of L8 independently. At the proposed lower limit $b=p_3$ in the draft's notation, putting both slopes over a common denominator leaves the positive factor
$$\frac{p_3-p_1}{p_2-p_1}\left[\frac{z_2^2}{1+\lambda(p_3-p_2)}-\frac{z_1^2}{1+\lambda(p_3-p_1)}\right]$$
for the negative of the slope difference divided by $\lambda$. The sign is strict because the larger numerator has the smaller denominator. A held drive or held d derivative outside this hostile family changes the reader question.

## Primary and inference limits

[Parthey et al., PRL 104, 233001, abstract](https://doi.org/10.1103/PhysRevLett.104.233001) report $670\,994\,334\,606(15)$ Hz. I previously checked this primary abstract during the neutral isotope investigation. The present online refresh returned an access error. The abstract gives the optical contrast and uncertainty, not independently calibrated four whole rest levels. A sign check at the positive heavier-deuteron point follows from increased reduced mass. One corrected difference supplies $q-g$ only after converting the same spin convention and supplying the whole H reference $U_H$ and $h_{\rm P}/c^2$ consistently. In particular a measured shift alone leaves $q/g$ free since g is missing. A spin-averaged corrected 1S–2S line and an acquired inertial substate may need independent state transfer. An inserted optical rest gain common to every level at a site is a row scaling, whereas a drifting optical rate applied only to the gaps relative to inertially held reference levels generally changes the rank. Buying the two inferred U corrections from the same fitted point formula removes the independent level challenge.

**Decision.** The Vieta obstruction, three-label escape and variable-alpha aliases pass as conditional statements. In L2 use the **positive** determinant $4/3$ for the individual ordered map $(M_1,M_2)\to(U,C)$. Its sign does not alter the rank test. I sent the sharper four-label boundary to the lead for separate adjudication. This extension presumes calibrated native levels, an arbitrary positive d branch and frozen point-Coulomb responses. The primary isotope acquisition supplies one input. A free changing isotope reader, unmatched support or an unrestricted scalar with the same four material functions prevents any inference to the number of fields. Which internal occupations fall under the fixed-coefficient postulate remains an owner decision.
