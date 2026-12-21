# R134 proof · A tracer can separate a mixture from a common factor

## Conditional model

In one aperture, assume two fixed populations contribute optically thin additive line fluxes with the same population fraction $x\in[0,1]$ in every line. For endpoint line fluxes $P_0,P_1$, $R_0,R_1$, and $T_0,T_1$, define the actual measured fluxes

$$P(x)=P_0+x(P_1-P_0),\quad R(x)=R_0+x(R_1-R_0),\quad T(x)=T_0+x(T_1-T_0).$$

Assume all endpoint fluxes are positive. $P,R,T$ are fluxes, in the same flux units; their ratios are dimensionless. The hypothetical process-coupled readout is $y=qP(x)/R(x)$ for an unknown positive common factor $q$. The measured line flux $P(x)$ itself is not $q$, and no spectrum is taken to be a direct clock reading. The model also stipulates that an independently characterized tracer ratio $z=T(x)/R(x)$ uses the same reference line, aperture, and population weights.

## One ratio does not identify the factor

For any proposed $x\in[0,1]$, set $q(x)=yR(x)/P(x)$. Positivity makes this a valid positive factor and gives the same $y$. Thus a single ratio leaves a continuum of mixture-factor pairs. This is structural ambiguity, not measurement noise.

Let $\Delta=T_1R_0-T_0R_1$. Direct differentiation gives

$$\frac{dz}{dx}=\frac{\Delta}{R(x)^2}.$$

When $\Delta\ne0$, the tracer ratio is strictly monotone on the physical interval and its exact inverse is

$$x=\frac{zR_0-T_0}{(T_1-T_0)-z(R_1-R_0)}.$$

The observed $z$ must lie on the closed endpoint segment and the inverse denominator must be nonzero. Then the hypothetical factor is recovered as $q=yR(x)/P(x)$. Positive endpoint fluxes keep all mixtures positive, including pure-population boundaries $x=0,1$.

When $\Delta=0$, the normalized endpoint responses agree, $T_0/R_0=T_1/R_1$, and $z$ is constant: the second tracer adds no information about $x$. Equality of raw tracer fluxes alone is not the degeneracy if the reference flux changes. A different reference line $S(x)$ requires its own endpoint weights and inverse; substituting its ratio into the $T/R$ inverse can return the wrong mixture.

## Scope and pinned context

ASAP's pinned line-flux work describes summed H$\beta$, [O III], H$\alpha$, and [N II] fluxes alongside an H$\alpha$-weighted mean diagnostic, and shows that aggregation order and weights matter. It does not measure a process-time factor. P022/F04 is a conditional integrated-share equation based on a continuum integration premise; it is context, not a derivation of this spectral mixture. P051/F03--F04 show that spectral responses can depend on joint structure and that a combined scan can be nonunique. D1-068 is a first-order conditional process-rate model, not an astrophysical line-clock calibration. No survey data, physical time evolution, or causal attribution is claimed here.

The exact rational check verifies inversion, monotonicity, positivity, pure-population boundaries, an explicit one-ratio alias, equal normalized tracer endpoints, and a mismatched-reference counterexample. It does not validate the assumptions for any observed source.
