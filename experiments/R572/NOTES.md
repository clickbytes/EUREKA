# R572 · Finite gates and affine nuisance parameters

Reference: R566 at `c6f0d9b` (in particular its regular single-square family and late-band premise). This note proves a conditional finite-record result for five readings, and records the algebraic gate mechanism. It does not infer that the oscillator law or its prior is physically realized.

## Five frozen targets

**T1 (gate divided differences).** Let the four supports be compact, positive-measure, pairwise disjoint and strictly ordered, with every point of support $I_i$ preceding every point of $I_{i+1}$. Let $G_i[h]=\int h(t)\,d\mu_i(t)$ for normalized nonnegative measures. For $k=2,3$, use the first $k+1$ gates and define
\[
D_k(h)=\frac{\det[G_i(1),G_i(t),\ldots,G_i(t^{k-1}),G_i(h)]_{i=1}^{k+1}}{\det[G_i(1),G_i(t),\ldots,G_i(t^k)]_{i=1}^{k+1}}.
\]
Expanding each row integral and applying determinant multilinearity expresses numerator and denominator as integrals over independent representative times $u_i\in I_i$. The denominator integrand is the positive Vandermonde $V(u)=\prod_{i<j}(u_j-u_i)$. The numerator integrand is $V(u)[u_1,\ldots,u_{k+1}]h$, by the Newton interpolation determinant identity. Thus $D_k$ is the expectation of the point divided difference under the probability measure proportional to $V(u)\prod_i d\mu_i(u_i)$. For $h\in C^k$, the generalized mean-value theorem gives $k![u_1,\ldots,u_{k+1}]h=h^{(k)}(\xi)$ for some intermediate $\xi$. Consequently
\[
\min h^{(k)}\le k!D_k(h)\le\max h^{(k)}.
\]
No inverse-matrix or small-gap estimate is involved. Supports must be ordered and disjoint for strict positivity; touching or overlapping supports do not meet this premise. Equality at an extremum is allowed.

**T2 (affine elimination and rank).** For readings $y_i=b+c\,G_i[t]+A G_i[f_\omega]$, both $D_2$ and $D_3$ annihilate the affine terms exactly: constants have zero divided differences for $k\ge1$, and the $k$th divided difference of $t$ is zero for $k\ge2$. The remaining contrast is $A D_k(f_\omega)$. This is independent of the actual gate centroids; no equal-width or point-sampling approximation is used. The four-row affine design has rank two because distinct ordered gate means give distinct first-column coordinates. Its quotient has dimension two. Four readings therefore give two contrasts, while three give one; affine nuisance fitting itself is identifiable with at least two distinct centroids. A record with zero contrast vector is dark for this test and cannot identify positive amplitude or frequency.

**T3 (full turn of the response direction).** For $f_\omega(t)=(t_*/t)^2\sin^2(\omega t)/(2\omega^2)$ put $z=\omega t_*$. Direct differentiation gives, with $q=t_*/t$,
\[
f''=q^2\{\cos(2\omega t)-2\sin(2\omega t)/(\omega t)+3\sin^2(\omega t)/(\omega^2t^2)\},
\]
\[
f'''/(2\omega)=q^2\{-\sin(2\omega t)-3\cos(2\omega t)/(\omega t)+9\sin(2\omega t)/(2(\omega t)^2)-6\sin^2(\omega t)/(\omega^3t^3)\}.
\]
Choose the one-turn subinterval $J=[\omega_+-2\pi/t_*,\omega_+]$ inside the prior, so $t_*(\omega_+-\omega_-)=2\pi$. For $|t-t_*|\le L$, set $z_- =t_*\omega_-\ge3000$ and $2\omega_+L\le.01$. Since $|\omega t-z|\le.005$, $q^2\le(1-L/t_*)^{-2}$, and the displayed correction terms are bounded by their absolute coefficients at $\omega t\ge z_-(1-L/t_*)$. Triangle inequalities (using $L/t_*\le .005/(3000- .005)<1.67\times10^{-6}$) bound the Euclidean deviation of $(f'', f'''/(2\omega))$ from $(\cos(2\omega t_*),-\sin(2\omega t_*))$ by less than .01, hence below .1. T1 implies the same bound for $(2D_2,6D_3/(2\omega))$, as each component is a positive average of its derivative over the gate hull. Here the hull must lie in $[t_*-L,t_*+L]$.

Take a continuous frequency interval $J=[\omega_-,\omega_+]$ with $t_*(\omega_+-\omega_-)\ge2\pi$. The ideal phase $2\omega t_*$ runs through at least $4\pi$, so its unit vector makes at least two complete turns. A continuous perturbation at distance below .1 never reaches zero and has a continuous lifted argument; its argument differs from the ideal one by less than $\arcsin(.1)$, so it too winds and attains every direction. This is the finite-gate directional coverage statement.

**T4 (every four-reading vector).** Let $r=(r_1,\ldots,r_4)$ be arbitrary real readings. Select any real affine baseline $b+cG_i[t]$ (for example fit the first two readings exactly); the residual $v$ is arbitrary in the two-dimensional quotient. Apply the fixed invertible contrast map $v\mapsto(2D_2(v),6D_3(v)/(2\omega_+))$ and call the result $w$. If $w\ne0$, T3 supplies $\omega\in J$ whose gate response direction is parallel to $w$. Set $A=|w|/|u(\omega)|>0$, where $u(\omega)$ is that nonzero response vector; absorb any scale convention in the chosen contrast normalization. Then $w=A u(\omega)$ and the difference between $r$ and the four gate readings of $A f_\omega$ is in the nullspace of the two contrasts, exactly the affine subspace. Unique $b,c$ exist because the affine design has rank two. This reconstructs the arbitrary record exactly, not within a tolerance. If $w=0$, choose any $\omega\in J$ and $A=0$; if amplitude is required strictly positive, the dark record is the explicit exception and is represented only by the zero-amplitude closure. Equality cases in the derivative bounds or at the interval endpoints do not alter existence.

This conclusion requires a broad continuous frequency prior containing the full turn and a free nonnegative amplitude with no upper cap. A discrete/narrow prior need not cover directions; a fixed amplitude or bounded amplitude need not match the contrast magnitude. It is an algebraic compatibility theorem, not evidence that every record is physically generated by this oscillator.

**T5 (minimality and limitations).** With three readings, quotienting two affine nuisance parameters leaves one scalar contrast; with two or fewer there is no nontrivial affine-invariant contrast. Four strictly ordered gates give a two-coordinate quotient and, under T1–T4, every non-dark vector is compatible. This establishes a sufficient four-reading finite gate result, not a universal statistical minimum: noise, per-reading errors, restricted priors, extra nuisance terms, gate constraints or an amplitude cap change the question. Near-coincident supports preserve exact rank while potentially making numerical recovery ill-conditioned; this proof makes no uniform inverse-stability claim. Positive width is fully included through the normalized integrals.

## Scope and inputs

All times are proper times in one co-sited frame, $t>0$; $\omega>0$ has inverse-time units; $f$ has time-squared units under the written normalization, so $A$ carries the compensating reading units. Readings are dimensionless only after that amplitude convention is supplied. The baseline coefficients have units of reading and reading/time. The response is the stipulated square law, not a derived matter law. R566@`c6f0d9b` is the pinned development input. R572 plan at `5000de5` fixes the five targets. No simulations, outside data, or upstream scripts are used.
