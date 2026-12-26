# R568 · Independent corrected-version review

Reviewer: bounded independent audit for session 75. Target revision: corrected records at `c6f0d9bb0c7d8c99b7c50c3cdbd0ed513d7d5622`, after the withdrawn draft `9cae43a010b31f0f96e6c6a4ba97a0279eac7d51`. Scope is the global adjacent-gap optimization over unsymmetrical nodes, equality, contrast weights, equal-step maximum, timing comparison and the directly named exact control.

## Global optimization for arbitrary ordered nodes

Let \(P(x)=x^3+cx+b\) and \(-2\le x_0<x_1<x_2<x_3\le2\). For orientation \((+,-,+)\), suppose the three signed gaps are strictly positive. The mean-value theorem gives points \(a\in(x_0,x_1)\), \(d\in(x_1,x_2)\), \(f\in(x_2,x_3)\) with \(P'(a)>0,P'(d)<0,P'(f)>0\). Since \(P'=3x^2+c\) is an upward parabola, it must have two distinct roots \(-r,r\), with \(0<r<2\); the sign intervals and point ordering force \(x_0<-r\) and \(x_3>r\). In particular \(x_1<r\) and \(x_2>-r\).

With \(c=-3r^2\), \(P\) rises on \([-2,-r]\), falls on \([-r,r]\), and rises on \([r,2]\). Therefore, for every such possibly unsymmetrical node tuple,
\[
P(x_1)-P(x_0)\le P(-r)-P(-2)=8-6r^2+2r^3,
\]
\[
P(x_1)-P(x_2)\le P(-r)-P(r)=4r^3,
\]
\[
P(x_3)-P(x_2)\le P(2)-P(r)=8-6r^2+2r^3.
\]
All three bounds are attained simultaneously by \((-2,-r,r,2)\). Thus the best minimum gap at fixed \(r\) is exactly
\[
g(r)=\min\{A(r),M(r)\},\quad A=8-6r^2+2r^3,\quad M=4r^3.
\]
Here \(A'(r)=6r(r-2)<0\), \(M'(r)=12r^2>0\), and \(A-M=2(1-r)(r+2)^2\). Their unique crossing on \((0,2)\) is \(r=1\), where both equal 4. For \(r<1\), \(g\le M<4\); for \(r>1\), \(g\le A<4\). The tuple \((-2,-1,1,2)\), \(c=-3\), attains all three gaps \((4,-4,4)\). Equality in the global minimum forces \(r=1\) and equality in all endpoint/extremum bounds, hence these nodes; \(b\) remains free. The reverse orientation follows by replacing \(P\) with \(-P\). If the derivative has no two distinct interior roots, strict alternation is impossible; coincident nodes have minimum gap zero. This proves the claimed global monic-cubic optimum without a symmetry assumption.

At the maximizing nodes, \(w_i=1/\prod_{j\ne i}(x_i-x_j)=(-1,2,-2,1)/12\), so \(\sum_i|w_i|=6/12=1/2\), and \(\sum_iw_iP(x_i)=1\). This is consistent with the unit third divided difference and does not by itself replace the gap optimization proof.

## Equal-step maximum and timing deviation

For equal spacing \(s\), the nodes are \((-3s/2,-s/2,s/2,3s/2)\), with \(s\le4/3\). Their weights are \((-1,3,-3,1)/(6s^3)\). Write the alternating signed differences as \(g_0=y_1-y_0>0\), \(g_1=y_1-y_2>0\), \(g_2=y_3-y_2>0\). The contrast numerator is
\[
-y_0+3y_1-3y_2+y_3=g_0+2g_1+g_2.
\]
Because the cubic contrast equals 1, \(g_0+2g_1+g_2=6s^3\). If all three magnitudes are at least \(m\), then \(4m\le6s^3\), so \(m\le3s^3/2\). At \(s=4/3\), this is \(32/9\).

It is attained at \((-2,-2/3,2/3,2)\) by \(P=x^3-(28/9)x+b\), whose adjacent signed gaps are \((32/9,-32/9,32/9)\). Hence this is the equal-step maximum. The optimized unequal schedule has spacing \((1,2,1)\), while the equal-step schedule has spacing \((4/3,4/3,4/3)\); the middle interval is larger by \(2/3\), each outer interval smaller by \(1/3\). The optimal minimum gap is \(4/(32/9)=9/8\) times the equal-step maximum under the same span and unit cubic coefficient. On a physical span \([-L,L]\), with \(x=2(t-t_c)/L\), optimal centers are \(t_c+(-L,-L/2,L/2,L)\), while equal-step centers are \(t_c+(-L,-L/3,L/3,L)\). Thus the inner pair is displaced outward by \(L/6\) on each side relative to equal spacing.

## Check and disposition

Command: `.venv/bin/python -B experiments/R568/check.py` — exit 0. Output confirms the local cubic controls, absolute-weight comparison \(1/2\) versus \(9/16\), normalized scale controls, exact drift cancellation, corrected maximum 4, equal-step maximum \(32/9\), and the edge controls. The general-node optimization and equality argument above are the independent proof.

**Mandatory correction:** the equal-spacing paragraph in `NOTES.md` states “the weighted adjacent differences give \(4m\le6s^3\)” but does not show the contrast decomposition or coefficient sum. The review supplies the missing derivation. (No separate numerical or symbolic test beyond the directly named check was run.) The check already verifies the claimed values and exact witnesses. No defect was found in the corrected global maximum or weight values. Aperture/error robustness remains conditional on the explicit support and drift bounds; this review does not promote the nominal cubic optimum to a finite-aperture minimax result.
