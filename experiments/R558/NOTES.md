# R558 · Four readings and positive square modes

Plan: `experiments/R558/PLAN.md`, frozen at EUREKA commit `d8c99aa411f282c1d148d13883b245bd46550c8c` (branch `research/R549-four-gates`). Source pins named by the plan: EUREKA development inputs `1993972` (R511–515, R538, R540, R543, R545–553) and read-only STO `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. This is a conditional mathematical result, not a physical validation of the assumed response.

## Definitions and derivation

For mode (i), let (p_i=\omega_iT>0), (z_i=\sin^2p_i\in[0,1]), and finite amplitude (A_i\ge0). The dimensionless records are (y_j=b+\sum_i A_i\sin^2(jp_i)/j^2), (j=1,2,3,4). The free zero (b) cancels from every difference. Direct identities give the four kernels in order:

\[
K_1=z,\quad K_2=z(1-z),\quad K_3=z(3-4z)^2/9,
\quad K_4=z(1-z)(1-2z)^2.
\]

These follow from \(\sin2p=2\sin p\cos p\), \(\sin3p=\sin p(3-4\sin^2p)\), and \(\sin4p=4\sin p\cos p\cos2p\); no Melcher formula is used. Substitution and collection of powers yields, mode by mode,
\[
K_1-K_2=z^2,\quad \frac32(K_1-K_2)-\frac9{16}(K_1-K_3)=z^3,
\]
\[
\frac{K_1-K_4}{4}-\frac54z^2+2z^3=z^4.
\]
Thus the prescribed quantities are exactly
\[
d_0=\sum_i A_i z_i^2=m_0,\quad d_1=\sum_i A_i z_i^3=m_1,
\quad d_2=\sum_i A_i z_i^4=m_2.
\]
Let \(\nu=\sum_i A_i z_i^2\delta_{z_i}\). For general positive mixtures replace the sum by an integral. This is a positive finite measure on the actual visible support \((0,1]\); any finite-amplitude atom at zero contributes nothing and cannot be recovered.

## Exact compatibility and reconstruction

For a triple \((a,b,c)=(d_0,d_1,d_2)\), compatibility with finite positive amplitudes and arbitrary frequencies is precisely either the all-zero triple, or
\[
a>0,\qquad 0<b\le a,\qquad b^2\le ac,\qquad c\le b.
\]
These are the degree-two Hausdorff moment conditions on \([0,1]\), with \(b>0\) excluding the sole measure concentrated at the missing endpoint zero. Necessity follows by integrating the nonnegative functions \(z,1-z\), and by Cauchy–Schwarz: \(b=\int z\,d\nu\), \(a-b=\int(1-z)d\nu\), \(c=\int z^2d\nu\), and \(b^2\le ac\). Sufficiency can be seen constructively. If \(a>0,b>0\), set \(q=b/a\), \(v=c/a-q^2\ge0\). A probability measure of mean (q), second moment (q^2+v), and support ([0,1]) exists exactly when (v\le q(1-q)), equivalent to (c\le b). It may be chosen with at most two atoms (the two-point quadrature for the first two moments); when (v=0), it is the single atom (q). Since (q>0), any zero-node mass in a two-node representation can be removed by choosing the equivalent one-node representation only when variance vanishes; otherwise a two-node construction with nodes in ((0,1]) is available, e.g. choose upper node (u=(q^2+v)/q=c/b\le1), lower node (0), then approximate the lower endpoint? For exact exclusion of zero, instead choose a lower node \(l>0\) sufficiently small and solve the two-node mean/variance equations; continuity gives (u\le1) whenever (v<q(1-q)). At the boundary (v=q(1-q)), the unique measure is on \(\{0,1\}\), which is not physically realizable if its zero-node weight is positive.

Therefore the exact physical-support refinement is: the closed inequalities above, and either \(c=b\) (support at 1 alone, since \(\int z(1-z)d\nu=0\)), or the strict inequality \(b^2<ac\) together with \(c<b\), or the single-node case \(b^2=ac\) with \(0<b<a\). More simply, when \(0<b<a\) and \(c<b\), the triple is physically realizable; the equality case \(b^2=ac\) is the one atom at \(z=b/a\). The endpoint case \(c=b<a\) forces an atom at zero and is excluded; \(b=a=c\) is the allowed atom at one. This characterization covers every boundary face.

For any realizing node (z_k>0) with measure mass (w_k>0), use (p_k=\arcsin\sqrt{z_k}\) and (A_k=w_k/z_k^2), both finite. This supplies a minimal real positive reconstruction with at most two modes. Example \((a,b,c)=(3,5/4,11/16)\): nodes (1/4,3/4) and measure masses (2,1), hence amplitudes (32,16/9); it reconstructs all three differences exactly. A one-mode example is \((2,2/3,2/9)\), from (z=1/3,A=18) (measure mass (2)). These are rational controls, not data.

## Exposure and limitations

For the plan's common exposure distribution in (r\in[1-h,1+h]) (with (r>0)), the integrand is (A_i\sin^2(jp_ir)/(jr)^2). At each (r), the same identities apply with (z=\sin^2(p_ir)); integration therefore gives a positive push-forward measure with weight (A_i/r^2) and subsequent (z^2) weighting. Exposure does not change the abstract positive moment compatibility cone. It does change which nodes and weights a specified frequency band and exposure law can produce, so the unrestricted converse is not a claim of realizability inside every fixed band or with a fixed exposure distribution. If modes have different exposure laws, positivity still holds per mode but the allowed joint support is further constrained. Finite (A_i), regular modes, incoherent additive response and calibrated positive square response are essential. Signed amplitudes, an unknown calibration sign, or nonadditive/coherent cross terms invalidate the positivity argument. The four readings alone do not identify (b), the number of modes, frequencies, or amplitudes uniquely.

## Reproduction

From repository root, exact command: `.venv/bin/python -B experiments/R558/check.py`. The checker uses SymPy exact trigonometric identities and `Fraction` controls; it performs no scans or simulations. Detailed first-run outcome and preserved failed controls are in `RUN-001.md`.
