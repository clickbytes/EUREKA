# R563 · Five readings and the next phase moment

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

## BH4 · Gate scope and controls

For a finite exposure distribution \(\rho(r)\), the response becomes \(\int \sin^2(jpr)/(jr)^2\,d\rho(r)\). It is generally not a polynomial in \(z=\sin^2p\), so the four moment rows and the point-gate determinant are not valid for averaged readings. R555/R556 provide separate finite-gate calculations under their own stated premises. This execution did not derive a finite-width analogue of the five-reading row or a strict all-frequency finite-gate separation; the point witness above is a finite record, not a finite-width exposure theorem. A fifth point alone also does not settle atom count, by BH3.

## BH5 · Error and interpretation limits

For exact readings, the signed row for d3 has L1 norm \(105/128+15/8+405/256+5/8+25/256=8\). Independent absolute reading errors bounded by e therefore change d3 by at most 8e; the same coefficient-sum rule applies to each listed row. This is a conservative rowwise bound, not a sharp joint moment-feasibility test. A common zero cancels exactly. Correlated errors, unknown gain, a temporal-origin shift, cross terms, changing calibration, or a non-log response require another model.

The physical transfer is conditional on the bounded regular solution, matter-era background, common proper-time origin, fixed positive square sensitivity, incoherent positive mode sum, and point epochs. STO's cited differential relation does not by itself establish these extra clock and multi-field premises. No data, empirical identification, novelty, or scientific acceptance is claimed.
