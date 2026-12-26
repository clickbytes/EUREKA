# R563 independent recheck · E-520 · amended at `a3e3ea1`

## Verdict

The amended positive-support criterion and the two separation arguments are mathematically consistent under the stated common-origin, positive-response, shared-profile premises. I found no mandatory mathematical correction to the amendment. Keep its conclusions conditional: the checker is not a proof of the prose kernel theorem or of an empirical clock law, and the point pair and finite-gate exclusion are distinct constructions.

## Positive kernel criterion and degenerate cases

Write (v(z)=(1,z)^T). For a finite positive measure on visible nodes (z\in(0,1]),
\[
H=\int vv^T\,d\mu,\qquad J=\int z\,vv^T\,d\mu,
\]
so (0\preceq J\preceq H). For every linear polynomial (q), (q^TJq=\int zq(z)^2d\mu). Because every retained node has (z>0), this vanishes exactly when (q) vanishes on the support, the same condition as (q^THq=0). Thus the kernel equality is necessary; it removes zero-node mass that cannot arise from finite physical amplitudes.

For sufficiency, quotient the two dimensional polynomial space by \(\ker H\). The (H) form is an inner product there and (J) defines a self-adjoint (K) by (H(Ku,v)=J(u,v)). The order and equal-kernel conditions imply all eigenvalues of (K) lie in \((0,1]\). Since (K[1]=[z]), the class of 1 is cyclic whenever the quotient has dimension two. The spectral weights of 1 then give positive weights on at most two nodes, and
\((1,K^j1)_H=m_j\) for (j=0,1,2,3); the last equality is \(H(z,Kz)=J(z,z)=m_3\). This reproduces all four moments.

Boundary audit: rank zero forces (H=J=0), hence all moments vanish and the free offset alone realizes the constant record. Rank one gives one positive node: the sole generalized eigenvalue is (m_1/m_0\in(0,1]\), including the endpoint 1. Rank two permits eigenvalue 1, but not 0; a node at 1 is therefore allowed and a visible node at 0 is not. If a two-node representation has a zero-weight spectral component it reduces to rank one. Dividing each retained weight by its positive node squared gives finite amplitudes. The stated interval version is valid with the same argument when the order bounds are imposed on the quotient and visibility remains strictly positive. No endpoint or zero-mass exception contradicts the criterion.

## Paired records, fifth epoch, and offset fit

The listed moment weights give, by direct summation, pair I \((m_0,m_1,m_2,m_3)=(3,5/4,11/16,29/64)\) and pair II \((3,5/4,11/16,227/448)\). Their physical amplitudes are respectively \((32,16/9)A\) at nodes \((1/4,3/4)\), and \((38416/1539,8/19)A\) at nodes \((9/28,1)\). The row identities imply equal (y_1-y_2,y_1-y_3,y_1-y_4); after setting the free zeros to align (y_1), the actual first four readings agree. Since the only contrast difference is \(d_3=3A/56\), and the (y_5) coefficient in (d_3) is (25/256), (y_{5,II}-y_{5,I}=96A/175). Sign and scale agree with the claimed result.

With separate offsets, the difference vector between the aligned records is a constant vector plus \((0,0,0,0,96A/175)\). Reoptimizing the relative offset centers the two endpoint residuals, yielding minimum sup-norm distance \(48A/175\). Two closed sup-norm error boxes of radius \(\epsilon\) are disjoint exactly when \(2\epsilon<48A/175\), i.e. \(\epsilon<24A/175\). Equality permits intersection at the midpoint. This is the correct adversarial-offset threshold; the stronger \(48A/175\) threshold applies only when the four earlier readings have already fixed alignment.

## Shifted variance, normalized gate, and error signs

For one mode under a shared normalized exposure, let \(z(r)=\sin^2(pr)\). Applying the exact contrasts gives \(d_k=A\int r^{-2}z^{k+2}dw\). Normalize the positive measure proportional to \(r^{-2}z^3dw\), when nonzero. Then \(d_2/d_1=E[z]\), \(d_3/d_1=E[z^2]\), and
\[
d_1d_3-d_2^2=d_1^2\operatorname{Var}(z)\ge0.
\]
Since \(|z'(r)|\le p\) on a support of radius (h), the range is at most (2ph); Popoviciu gives \(\operatorname{Var}(z)\le(ph)^2\). At a dark gate all three moments vanish and the bound holds directly. With (p\le\pi/2), this yields the stated upper envelope. For the R560 shaped normalized gate (dw=r^2dr/[2h(1+h^2/3)]), the (r^{-2}) factor cancels into a constant density; positive integration preserves the moment interpretation. The note's pair-I point-to-average bound is below (A/50000) with the displayed amplitudes and phases.

Error propagation signs are consistent. A per-reading perturbation bounded by (e) changes a contrast by at most its row L1 norm times (e), namely (3e,4e,5e) for (d_1,d_2,d_3); offsets cancel. Combining the generating gate error (A/50000), candidate residual (A/10000), and the other hypothesis's residual (A/10000) gives a point-center radius (11A/50000<A/4000). On that box the determinant lower bound uses lower bounds for the positive (d_1,d_3) factors and the upper bound for (d_2^2), giving the displayed value (>A^2/12). The single-mode upper bound uses the upper (d_1) and \((11h/7)^2>(\pi h/2)^2\), giving (<A^2/100000). The envelopes are disjoint. The checker verifies the rational inequalities, but not the analytic gate-variance proof; that proof follows from the range bound above.

## Checker

Command: `.venv/bin/python -B experiments/R563/check.py`
Environment: Python 3.12.16; SymPy 1.14.0.
Exit: 0. Full output reproduced: exact five-reading contrasts; strict point witness (27/400); three-atom contrast controls; identical first four and calibrated fifth difference (96/175); and the rational budget controls. No failed controls.

## Remaining scope limits

- The paired records are exact point-gate alternatives; their claim is that the fifth level separates this fixed pair after four-level matching, not that five readings identify a general number of modes.
- The finite-gate robust exclusion is for the specified pair-I shaped arithmetic gates, one-mode competitor, support and error budgets. It does not prove that the two point pairs remain exact alternatives after smearing.
- Common relative exposure, common additive zero, positive calibrated amplitudes, regular origin and the stated phase/frequency band are premises. No physical identification or experimental sensitivity follows.
- The script does not check the self-adjoint compression, gate normalization argument, or offset minimax prose; these were checked analytically above.
