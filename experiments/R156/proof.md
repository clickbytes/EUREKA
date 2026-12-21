# R156 · What the instrument must resolve

Analytical extensions of R151–155 at 9b2fbef. All measurements below are constructed. The five models have separate physical premises.

## 1. Three uncertain detector readings

Retain the R151 work box below its first fold, raw squares and independent affine detectors with positive gains. In state 1 the **displayed** moving readings are 1 and 0, with actual values A in [1−n,1+n] and B in [−f,f]. Use normalized state-1 units with n,f nonnegative and n+f<1. The reference has one additive error of magnitude at most e. All three errors vary independently between channels. State 2 has its own detector and can retain the original readings.

Let R be the predicted rest value for ideal moving readings 1,0. Affine interpolation of the same two shell responses gives actual rest AR+(1−R)B. Indeed rescaling the original detector by A−B and adding B gives both readings and positive gain. Since R>1, the exact rest interval has center R and radius nR+f(R−1). Both endpoints increase with R, with slopes 1−n−f and 1+n+f. Thus the same D in R151 still gives the nearest endpoints for either identical or independent latent works. Write H=R_minus(D), L=R_plus(D). The continuous images over connected work and error boxes are intervals. Their expansions by e are disjoint exactly when

    2e + n(H+L) + f(H+L−2) < H−L.

At equality choose lower moving A and upper B for H, opposite extremes for L and inward reference errors. Every larger box contains the same collision. Zero moving error recovers P096. If all three bounds equal s the sharp condition is

    s < (H−L)/(2(H+L)).

At w=.001 J the bound is between .0100297988756827 and .0100297988756829. Thus .010 passes and .011 admits ambiguity. Each unit reduction of near error buys two more units of separation than the same reduction of far error. A common additive offset on all three channels cancels exactly because the interpolation coefficients sum to one. A common shift of just the moving pair enters once. Gain collapse at zero contrast lies outside this proof.

## 2. Nearly equal beats

Use R152's coherent unwrapped normalized beat, known positive gap δ in J and three increasing calibrated momenta q in energy units. Assume both levels already on their tails throughout, with dimensionless contacts in [0,Amax]. Then B is affine with slope [v(a2)−v(a1)]/δ. If endpoint readings differ by at most d and each error is at most e, the mean value theorem gives

    |a2−a1| ≤ (1+Amax²)^(3/2) δ (d+2e)/(q3−q1).

A certified lower span suffices. The middle reading must agree with linear interpolation within its error plus the weighted endpoint errors. A post-contact certificate itself supplies a cap if q1 and both masses are known. With no uniform cap or absolute momentum bound the speed differences v(2a)−v(a) tend to zero while contact differences grow. Without a post-contact premise contacts beyond all probes reproduce root data. This bound concerns phase variation, with independent timing and common momentum as in R152.

## 3. Several calibrated cells

For a fixed reversible instrument with reproducible endpoint cell energies C_v measure oriented differences C_v−C_u in J. R153 gives target Q=W−ΔE_R−ΔC for independently known weight and reservoir terms. Require zero signed sum on every cycle. Path sums then define C up to one constant per connected component by choosing a root in each. A requested gap follows exactly within a component. Across components a constant shift in one and compensating target allocation preserve the anchored differences and total works while changing Q. For N vertices in k components, k−1 further independent bridges suffice and are necessary for all gaps. State-dependent hidden cell memory would invalidate the vertex representation.

## 4. A stable stress average

In the empty-wall SI slab of R154 let M be the integral of x_i x_j p over volume and K the integral of Π_ij. For a twice differentiable weight φ on [0,T], integration by parts twice gives

    ∫φ K dt = 3/(2c²) ([φ M′−φ′ M]₀ᵀ + ∫φ″ M dt).

Choose φ=30u²(1−u)²/T, u=t/T. Its integral is one and both endpoint values and slopes vanish. If the measured moment has uniform error at most σ in J m², the weighted stress average in J has error at most 3√720 σ/(2c²T²) by Cauchy–Schwarz on the unit interval. The unit polynomial has squared second derivative integral 720. For M=t² in normalized units the interior integral gives 2 as required. With constant weight the endpoint term alone carries that result. The estimate controls a weighted average. Recovering pointwise stress or side flux needs extra data.

## 5. Which channel sees a defect?

Use R155 first-frame closure, v=Bd−d=(γ−1,γβ), and a repeated signed comparison defect h v in J. If a calibrated linear observation of the complete defect is y=l·v h with error radius e, then for l·v nonzero the exact interval has center y/(l·v) and radius e/|l·v|. Intersect all such intervals for the common h. Orthogonal channels only check consistency. At β=3/5 the row (4,0) recovers h while (3,−1) annihilates it. At zero boost v vanishes.

If only the side term is observed and the cap contribution is free, replacing q by q+Δ and the cap by cap+Δv preserves every side reading and second closure, provided first-frame uncertainties allow both. A weighted interior stress average from arm 4 alone supplies no cap observation. Even complete defect data leave the conserved offset kernel of R155.
