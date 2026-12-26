# R563 · Five readings and the next phase moment

E-520 · [Execution](RUN-001.md) · [Output](results.txt) · [Corrected review](review-2.md)

Execution of the frozen plan [R563/PLAN.md](PLAN.md), commit `f8aee60aead5e69567b57982bde467b45ae1ccef`. This note is conditional mathematics for the regular point-gate model in R554. STO input is pinned at `27f8d868ed16cc121bd908dd641cb5859611d6a4` (`docs/theory.md`, lines 68, 152, 154, 159). R554 input is in the same execution tree; its three contrasts are cited by local ID in [R554](../R554/NOTES.md), AY2.

## BH1 · Five-reading contrast rows

Take dimensionless readings
\[
y_j=b+\sum_i A_i\frac{\sin^2(jp_i)}{j^2},\quad j=1,\ldots,5,
\qquad z_i=\sin^2p_i\in[0,1],\quad A_i\ge0.
\]
The common additive zero is the only offset allowed. The identity
\[
\frac{\sin^2(jp)}{j^2}=\frac{1-T_j(1-2z)}{2j^2}
\]
is a polynomial in z of degree j. Solving the coefficient equations for a row that annihilates constants and returns z^(k+2) gives
\[
\begin{aligned}
d_0&=y_1-y_2,\\
d_1&=\tfrac{15}{16}y_1-\tfrac32y_2+\tfrac9{16}y_3,\\
d_2&=\tfrac78y_1-\tfrac74y_2+\tfrac98y_3-\tfrac14y_4,\\
d_3&=\tfrac{105}{128}y_1-\tfrac{15}{8}y_2+\tfrac{405}{256}y_3-\tfrac58y_4+\tfrac{25}{256}y_5.
\end{aligned}
\]
The first three equal R554's contrasts (the displayed coefficients are a useful sign check). For one mode, direct substitution gives respectively z²,z³,z⁴,z⁵; linearity therefore gives the exact raw moments
\[
\boxed{d_k=\sum_i A_i z_i^{k+2},\quad k=0,1,2,3.}
\]
All terms are dimensionless. No frequency estimate, phase sign, or nonzero lower bound on z was used. At z=0 a finite A contributes zero to every reading and is unidentifiable. The checker verifies the polynomial identities exactly.

## BH2 · Endpoint and positivity conditions

Set weights \(w_i=A_i z_i^2\ge0\). Then \(d_k=\sum_i w_i z_i^k\). Hence the necessary truncated moment inequalities are
\[
d_0\ge0,\quad 0\le d_1\le d_0,\quad d_1^2\le d_0d_2,
\quad d_2^2\le d_1d_3,
\quad d_1-d_2\ge0,\quad d_2-d_3\ge0,
\]
with the zero-mass case requiring all four d's zero. These follow from positive sums of \(z^k\), \((1-z)z^k\), and the two 2-by-2 moment minors. They are necessary, not asserted here as a complete realizability test for every singular boundary. A positive weight at z=0 cannot be represented by finite A; remove any zero-node mass before mapping a quadrature back to A.

## BH3 · Strict five-reading separation and the three-to-two challenge

Choose three nodes and weights \((z,w)=(1/5,1/2),(1/2,1/3),(4/5,1/4)\), with \(A=w/z^2\). They are positive finite amplitudes. The four contrasts are exactly
\[
(d_0,d_1,d_2,d_3)=(13/12,7/15,79/300,521/3000).
\]
The strict single-node witness is
\[
d_0d_2-d_1^2=27/400>0.
\]
For every one-mass point record this determinant is zero, independent of its offset, so this is a strict separation using five readings. It separates one atom from a nontrivial mixture; it does not certify three atoms.

In fact, every positive three-atom measure on \([0,1]\) with at least two distinct support points has an exact two-node representation for these four moments. Solve for the monic quadratic \(P(x)=x^2+ax+c\) by orthogonality to 1 and x:
\[
\begin{pmatrix}m_1&m_0\\m_2&m_1\end{pmatrix}\begin{pmatrix}a\\c\end{pmatrix}=-\begin{pmatrix}m_2\\m_3\end{pmatrix},\qquad m_k=d_k.
\]
The determinant \(m_1^2-m_0m_2\) is strictly negative. Let the roots be \(x_-,x_+\), then solve \(q_-+q_+=m_0\), \(q_-x_-+q_+x_+=m_1\). The two-node Gaussian quadrature rule for a positive measure with at least two support points has distinct nodes in the convex hull of its support and positive weights; orthogonality makes it exact through degree 3. Thus it matches all four d's. If a quadrature node is zero, its weight is invisible in the original A parametrization and can be dropped. Singular one-node moments already compress to one. This defeats a universal “five readings prove three masses” claim.

## BH4 · Revised gate scope and a strict four-versus-five example

The first draft at 5ce0c87 correctly warned about exposure smear but asserted too much about which quantities survive. The fixed point node changes under a gate, while every consecutive contrast still works for a common normalized fractional profile, by [R555](../R555/NOTES.md). Replace each discrete weight $A z^2$ by $A\sin^4(pr)r^{-2}\,dw(r)$ and its node by $\sin^2(pr)$. Integration preserves positive moments, including d3, on the smeared measure. A one-mass exposure can itself have rank two in these moments.

Here is a pair which the first four readings actually cannot distinguish even though the fifth can. The nodes below carry **moment weights**, so physical amplitudes must be divided by $z^2$.

| Pair | Nodes | Weights | First three moments | Fourth moment |
|---|---|---|---|---|
| I | $1/4,3/4$ | $2,1$ | $3,5/4,11/16$ | $29/64$ |
| II | $9/28,1$ | $49/19,8/19$ | $3,5/4,11/16$ | $227/448$ |

Choose each record's zero so the first level agrees. Then [R558](../R558/NOTES.md) implies equality of the first **four** readings. Only y5 can contribute to the difference in d3. Its coefficient is 25/256. The fifth level in II exceeds that in I by $(3/56)(256/25)=96/175$. This explicitly tests fixed alternative pairs. The fourth independent difference removes one ambiguity. The two-node representation above explains why this cannot generally count three different phases.

### A closed characterization on the visible point support

Put $H=(\begin{smallmatrix}m_0&m_1\\m_1&m_2\end{smallmatrix})$ and $J=(\begin{smallmatrix}m_1&m_2\\m_2&m_3\end{smallmatrix})$. These two moment matrices both have reading units. For unrestricted positive masses, a free clock zero and finite positive amplitudes the exact criterion is

$$0\preceq J\preceq H,\qquad \ker J=\ker H.$$

Necessity follows by integrating the square of a linear polynomial under the moment law, first with a factor z and then without. Every visible z is strictly positive. To prove sufficiency pass to linear polynomials modulo $\ker H$, with inner product H. The form J gives a self-adjoint operator K on this space. Its eigenvalues lie in $(0,1]$ by the kernel condition and order. The class of x equals K applied to the class of 1, by the first column of J. Therefore $(1,K^j1)_H=m_j$ for $j=0,1,2,3$ by self-adjointness, with the last identity using $(x,Kx)_H=J_{22}$. The spectral projections of the constant onto the eigenvectors yield nonnegative weights. In dimension two the classes of 1 and x span, so 1 is cyclic and both distinct eigenvalues have positive weights. Rank one needs a single positive node. Rank zero means all four moments vanish. Recover each finite amplitude by dividing its weight by the square of its positive node. The same proof works if a specified closed visible interval $[l,u]$ is enforced by $lH\preceq J\preceq uH$ and positive visibility is retained. The physical realizability of a *fixed* smeared profile additionally restricts the allowed curve of moments.

## BH5 · Five-reading exclusion using the fifth contrast alone as added information

Use the explicit moment test $d_1d_3-d_2^2$. Under any **single** shared normalized exposure with $r\in[1-h,1+h]$, $h=1/1000$, and $0<p\le\pi/2$, the variance of $z=\sin^2(pr)$ under the $z^3/r^2$ weight is bounded by $(ph)^2$. Equivalently

$$d_1 d_3-d_2^2\le d_1^2(\pi h/2)^2.$$

The inequality holds at a dark gate by direct substitution. This is the shifted variance formed with d1 as normalization. Apply it to pair I. Let its moment weights be multiplied by a common $A>0$. The physical coefficients are $32A,16A/9$ and phases $\pi/6,\pi/3$. For the generating profiles take the shaped gates of [R560](../R560/NOTES.md) giving the arithmetic-average bound up to j=5. The quantity $[32(1+(\pi/6)^2)+(16/9)(1+(\pi/3)^2)]h^2/3< 1/50000$ in units of A bounds the true point-to-average error. The common constant is free. If a candidate at any frequency in the stated band is within $A/10000$ per reading of the same observations as this pair at that same error budget, its ideal record is inside the point center box of radius $A/4000$.

The original reading rows for $d_1,d_2,d_3$ have absolute sums 3, 4 and 5. Carrying these errors through a conservative box gives

$$
d_1d_3-d_2^2 \ge A^2(5/4-3/4000)(29/64-5/4000)-A^2(11/16+4/4000)^2 > A^2/12 .
$$

The single-mode upper bound is at most $A^2(5/4+3/4000)^2(11h/7)^2<A^2/100000$. These two envelopes are disjoint. The fifth reading has provided another robust discriminator. The earlier variance test also excludes one regular mode on this pair. The two distinct point pairs above illustrate the extra information the fifth can contribute when the four-reading test is inconclusive about which pair is present. For those fixed point pairs, $\epsilon<48A/175$ in each of two closed original-reading boxes guarantees disjointness by the fifth level when the earlier four zeros have been aligned as stated. If the fitting offset is allowed to be reoptimized adversarially at all five readings, the minimax distance becomes half the range $48A/175$ and the threshold is $\epsilon<24A/175$. The midpoint explains the closed equality branch.

This test assumes integer proper-time epochs, common matter origin, bounded regular modes, positive response weights and arithmetic averages. A clock law or field history outside these conditions has different premises. No physical count, detection or sensitivity is inferred.
