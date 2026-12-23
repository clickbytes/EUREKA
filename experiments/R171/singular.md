# R171/F04 · Invisible changes

Use the dimensionless [F02 variables](RUN-001.md) at a fixed state. Zero input gives zero output for every J. For rank zero, both rows vanish. Every input then gives (p,q) = (0,0), and any nonzero output is incompatible. For example, (x,x,x) gives r = s = 1 everywhere.

For rank one, choose a nonzero row (a,b) and call its output P. The other row is λ(a,b) with output Q, allowing λ = 0. The data are compatible exactly when Q = λP. All solutions then have the form

$$
(u,w)=\frac{P}{a^2+b^2}(a,b)+t(-b,a),\qquad t\in\mathbb R.
$$

The first term projects to P and the second projects to zero. The two vectors (a,b) and (−b,a) span the plane. Thus zero output can hide a nonzero change.

For gaps (xy,(xy)²,1), the rows are (1,1) and (2,2). Hence q = 2p and (1,−1) is invisible. This example extends exactly to finite changes because (tx)(y/t) = xy for every t > 0 in the domain. Singularity alone gives only a differential statement.

## Proportional clocks

In the [STO S4 arm](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py), set Fᵢ = kᵢ(aᵢ + bᵢx) with fixed kᵢ > 0 and positive brackets. Then Kᵢ = (fᵢ,0), where fᵢ = bᵢx/(aᵢ + bᵢx). The y direction is absent at every state. For i = A,B,

$$
f_i-f_C=\frac{x(b_i a_C-b_C a_i)}{(a_i+b_i x)(a_C+b_C x)}.
$$

Thus J has rank zero exactly when all coefficient pairs are proportional, and rank one otherwise. S4 instead measures the rank of the frequency table across events. Its minor for rows i,C and columns 1,2 is

$$
\frac{k_i k_C}{h^2}(a_i b_C-b_i a_C)(L_1v_2-L_2v_1).
$$

This has units Hz². Even distinct compositions give a zero minor at equal x, while the local ratio response to changing x can remain nonzero. To resolve a rank-one ambiguity, an additional ratio must respond along (−b,a).
