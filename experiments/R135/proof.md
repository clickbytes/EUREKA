# A09 · A pressure law can hide a composition energy

## F01 · The data fix gradients along selected directions

In a common material rest frame consider one extensive phase with a differentiable total energy $E(S,V,N)$ on $S,V,N_i>0$. Use joules, kelvin, cubic metres and moles. The energy includes any rest terms. Compare the entire calibrated fields
$$
T=E_S,\qquad P=-E_V,\qquad a=R\nabla_N E
$$
for constrained compositions. Constant rows of R are reaction directions in species space. The conventional negative sign of affinity is immaterial if used consistently. Values of a have units J/mol. We assume these derivatives available throughout the stated domain. An equilibrium observation at which some affinities vanish is a weaker record.

For two models reproducing these data write their energy difference as F. Matching T and P means that F is independent of S and V, by integration along straight segments. This is the multicomponent extension of the invisible rest term in a cold pressure derivative such as P029/F01. Matching a means F has zero directional derivative along each row of R.

## F02 · The exact residual class

Choose a full-row-rank matrix L with $\ker L=\operatorname{row}R$. Write $q=LN$ for the independent conserved amounts. Within each fibre of L the positive composition domain is convex, hence F is constant there by the derivative condition. Consequently
$$
F(N)=\Phi(LN),\qquad \Phi(tq)=t\Phi(q)\quad(t>0).
$$
The second equality follows from extensivity. Local linear right inverses of L through any positive representative give differentiability on the image. Conversely every differentiable degree-one function on that image preserves all three fields. This is a linear factorization of directions but does not force the function itself to be linear. If there are no conserved directions F vanishes. For one strictly positive conserved amount Q, homogeneity gives $F=\alpha Q$. One absolute energy reference at a positive Q then fixes the constant. The same-linearity conclusion for multiple charges requires additional assumptions, for instance additivity of F under arbitrary mixing of charges. Extensivity under replication of a single composition does not imply that additivity.

## F03 · Convex counterexample with pure references fixed

Take three species and $R=(1,-1,0)$. Let $X=N_1+N_2$, $Y=N_3$, $n=X+Y$ and $0<\kappa<4u$. With positive coefficients of appropriate units use
$$
E_0=u n + a S^2/n + b n^2/V,\qquad E_1=E_0-\kappa XY/n.
$$
Here u and $\kappa$ are J/mol, a is J mol per squared entropy unit, and b is J m³/mol². The inequality $XY/n\le n/4$ makes both energies positive. Both are homogeneous and convex. The quadratic-over-linear terms are convex by their second differentials $2(dX-X\,dn/n)^2/n$ for $X^2/n$ and analogous forms. In particular $-\kappa XY/n=\kappa X^2/n-\kappa X$. Temperature $2aS/n$ and pressure $b n^2/V^2$ agree everywhere and are positive. All affinities along R agree because X and Y are unchanged. The two energies extend continuously to the pure-species axes and coincide there at equal S,V,N. At $X=Y$ they differ by $-\kappa n/4$. The construction uses convexity, without imposing strict stability against every composition change. An identical convex term in both energies can give a nonconstant measured affinity without altering the difference.

## F04 · What counts as an anchor?

For two positive charges the general freedom is $F=n f(x)$ with $x=X/n\in(0,1)$. Pure calibrations fix at most the endpoint values. No prescribed finite list of interior energy values suffices over this class, even restricting to convex alternatives. For a finite set of fractions A include the two endpoints and put
$$
g(x)=\prod_{a\in A\cup\{0,1\}}(x-a)^2.
$$
Take $f_0=Kx^2$ and $f_1=Kx^2+\epsilon g(x)$ with $K>0$, $0<\epsilon<2K/(1+\max_{[0,1]}|g''|)$. Then both are convex, agree in value and first derivative at every anchor, and differ elsewhere. The perspective $nf(X/n)$ is convex and homogeneous. Adding either to the common positive base above preserves all observations. The same argument applies to finite derivative anchors of higher order after raising the multiplicity. For the one-parameter family of F03, in contrast, a single mixed value determines $\kappa$ if the base is fixed.

## F05 · A sufficient additional measurement

A total energy at one representative per charge ray suffices by homogeneity once the gradient data are matched. A dense set of rays suffices by continuity. Equivalently, measure a calibrated composition exchange derivative varying X against Y at fixed n, S and V throughout the connected fraction interval. Its difference between candidate energies is $f'(x)$. Equality of this derivative leaves a common constant in f, removed by one absolute anchor. For any transition at fixed conserved charges, the residual cancels even without these data.

Only with the additional closed-rest-system convention $M=E/c^2$ is the invisible material mass difference $F/c^2$. If vessel, binding fields or other boundary terms also change, these must be included in the comparison. A01's finite reaction matrix concerns additive separated endpoints. Here mixing within one phase can produce nonlinear composition dependence. No change of the relativistic energy law is implied.
