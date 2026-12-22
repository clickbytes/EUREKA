# R161 · Identical charges at every rest time and arbitrary viewing direction

## Arm 1 · Invert spherical averaging

Use R160/full.md with boosts in every direction n and |β|≤b<1 through one event. Give the observer all spatial integrals of each rest tensor component at every horizontal time. No spatially resolved monitoring. Target U=M+B in J and smooth even functions

    A(β)=M+(B−Jβ²/2)/r,    Z(β)=[J(1−β²/2)−B]/r,    r=√(1−β²).

The desired vector cap momentum times c is βZ n. For a stationary part with zero net flux A=U. Requiring this at two distinct nonzero magnitudes forces B=J=0 since B=J(1+r)/2 at each.

Take a smooth radial density ρ≥0 of integral one (m⁻³), supported on a shell away from the origin. Put y=−ct/|x|. A tensor with density ρa(y), zero energy flux and isotropic momentum flux ρz(y) times the identity has on t=−β n·x/c the angular average

    (1/2) ∫₋₁¹ a(βμ) dμ = (1/β) ∫₀^β a(q) dq

for even a, with value a(0) at zero. Similarly the longitudinal momentum times c is β times the average of z. There is no transverse component. Therefore choose

    a(y)=(y A(y))',     z(y)=(y Z(y))'.

These functions reproduce both channels at every orientation. They can be returned smoothly to their constant baselines outside the measured interval, before |y|=1. This one-shell history generally changes the energy measured at untilted epochs.

## Arm 2 · Two radii with exact compensation

Let 0<k<1 and use a second shell obtained by x↦kx, so its density is ρₖ(x)=k⁻³ρ(x/k). Choose the first shell thin enough to make them disjoint. Both fit strictly inside the same finite device. At corresponding locations X,kX use the **same clock argument** y=−ct/|X|, also for the inner point. For each F=A,Z define

    D_F(y)=(y F(y))'−F(0),       d_F(y)=Σ_{l≥0} D_F(kˡ y).

On any compact interval inside the light limit, evenness gives D_F=O(y²). The terms and first derivatives are bounded by constants times k²ˡ there. The j-th derivatives for j≥2 carry kʲˡ. Uniform convergence of all derivatives gives smooth functions and d_F(y)−d_F(ky)=D_F(y). Multiply d_F by an even smooth cutoff equal to one on [−b,b] and zero outside a slightly larger compact subluminal interval. The identity still holds in the measured domain. At y=0 all corrections vanish.

For the outer and inner points prescribe energy and isotropic stress coefficients respectively

    (U/2 + d_A(y), Z(0)/2 + d_Z(y)),
    (U/2 − d_A(y), Z(0)/2 − d_Z(y)).

Multiply by the corresponding spatial density, with zero flux. At every horizontal time the integral of each correction vanishes by change of variables, so the complete integrated rest tensor is diag(U,Z(0),Z(0),Z(0)). At the tilted cap the outer and inner arguments are βμ and kβμ. Subtraction gives exactly D_F(βμ). Adding the baseline and taking the angular average gives F(β) for each channel by arm 1. In particular with B=J≠0 the integrated rest stress is identically zero at **all** times and all the integrated rest components look like dust. The measured lab readings are still

    E'=M/r+B+Jβ²/2,       cp'=β(M/r+J)n.

At B=J, A−U=J(1−r)²/(2r), so an order-four effect survives even when every untilted integrated stress and net exchange rate vanish.

## Admissibility and limits

D_A is independent of M and D_Z also independent of M. For any fixed B,J,k,b and cutoff choose M large enough to dominate the bounded corrections and stresses on both shells. Define the complementary coefficient as W/2 minus the selected energy coefficient with opposite pressure. W/2 is the total per shell, never an addition to the selected energy. Choose W large enough that this difference dominates the absolute stress everywhere. Each diagonal tensor satisfies the dominant energy condition. The sum has zero divergence. Each part has local source (∂ₜu/c, ∇p) in coordinates (ct,x) for scalar momentum flux p. Integrating gives zero at every horizontal time by compensation and spatial compactness. No flux or traction reaches the outer wall. Local opposite exchanges with the complement are prescribed. No causal material law producing them has been deduced.

For example B=J with common U can be varied over a bounded interval at fixed large U,W. The entire integrated rest histories and whole-system readings then agree while the tilted selected channels differ. A single measured nonzero tilt distinguishes those two histories. In contrast, if one is given the R159 selected channels, the dynamic assignment reproduces them without establishing a new canonical dispersion. A convention for selecting the subsystem and a bound on local exchange remain necessary. The construction claims neither equality of the full local fields nor a counterexample for an independently conserved part. It uses no limit to luminal speed.
