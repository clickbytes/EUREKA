# R167 · Exceptional ratio and the closure of smooth readings

## 4. Both channels can approach the exceptional curve

Fix one axis n, b+D=1 with 0<b<1. Use X=x/R and t=cs/R for dimensionless position and local time, and write s₀ for a dimensionless center with |s₀|≤D. Restore the factor R⁻³ in every spatial probability density in SI. For B=J/2 the target cap components are

    A=M+(J/2)r,       G=(J/2) β r,     r=√(1−β²).

The same spatial scalar can generate the time-dependent part of the density and the isotropic pressure. We construct a sequence of smooth splits with fixed W,R and fixed sufficiently small nonzero J. Each total profile is static. Its spatial shape is allowed to vary across the sequence.

### Translation family

Let ρ be a smooth normalized bump in the unit ball. For |z|<1 put d_z=(1−z²)/16. Use a smooth time cutoff χ_z equal to one for |t|≤1 and zero for |t|≥1+d_z. It can be made even in z and smooth for |z|<1, with values between zero and one. Put

    K_z(t,X)=χ_z(t) d_z^(−3) ρ((X−z t n)/d_z),
    L_z=(K_z+K_{−z})/2.

The support stays inside the ball since |z|+2d_z<1. On t=s₀−β n·X with |β|≤b, all points inside the ball have |t|≤1. Outside, a nonzero translated bump without cutoff would imply |X|≤d_z+|z|(D+b|X|), impossible since d_z+|z|<1. The affine Jacobian gives cap integral 1/(1−z²β²) for L_z, with L₀ giving one.

Use the probability measure dμ=dz/(π√(1−z²)) on (−1,1). Define

    V_z = L_z−(L_z−L₀)/z²,
    V_ε = ∫_{|z|≤1−ε} V_z dμ + μ(|z|>1−ε) L₀.

Even smooth dependence on z removes the singularity at zero. Each V_ε is smooth with compact support. Its cap integral tends uniformly to

    ∫ (1−β²)/(1−z²β²) dμ = √(1−β²).

Indeed the omitted integrand lies in [0,1] and the omitted probability tends to zero. At β=0 normalization is exact. The construction is axial. It does not claim this simultaneous approximation for arbitrary directions.

### Uniform energy cost

For |z|≤1/2 the functions V_z admit a common smooth compact spatial envelope by the second derivative remainder on a compact set. For |z|>1/2 use

    |V_z| ≤ 4|L₀|+4(1−z²)|L_z|.

Each L_z is bounded by a constant times d_z^(−3) on a tube of length at most 2 and transverse radius d_z. A smooth spatial envelope can be supported on |n·X|≤|z|+3d_z and transverse distance ≤2d_z. This fits inside the ball since |z|+5d_z<1. Use product cutoffs equal to one on the smaller tube. Its integral costs at most C/d_z. Multiplication by 1−z² keeps this cost bounded as |z| tends to one. Smooth cutoffs depending on z can be integrated up to the fixed truncation. Thus |V_ε| has static smooth spatial majorants of integral bounded by a common finite constant C₀, including the L₀ term.

Normalize each majorant to obtain a static probability density ρ_ε with |V_ε|≤C₀ ρ_ε. Choose

    u=Mρ_ε+(J/2)V_ε,     p=(J/2)V_ε,      f=0,

with p isotropic. The complement receives Wρ_ε−u and −p. If |J|C₀<min(M,W−M), both parts obey dominance. The sum is static dust and the exchange is smooth for each ε>0. The boosted controls then converge uniformly in both energy and all momentum components, since b<1 bounds the boost. Time derivatives need not be uniformly bounded. Every finite family of bounded weighted records has the target in its closure. No positive gap follows from such records at this amplitude, even though no individual smooth history realizes the exact continuum curve by R165.

## 5. Instantaneous controls and limits

For a fixed finite set of planes, use the mask construction in R166/samples.md with reference U=M+J/2. On each plane the required density increment is J(r−1)/2, the isotropic pressure is Jr/2 and the flux is zero. The sum of absolute coefficients is |J|/2. For sufficiently small fixed J the same uniform margin argument gives exact full finite readings, even for arbitrarily many directions. These histories can depend on the sample list. This exact sampling result is weaker than the simultaneous axial approximation just proved.

The closure proof requires no measured pointwise w profile. Requiring one prescribed smooth profile across the sequence, bounded local exchange rates, or a full aperture of orientations could change the result. Those are open restrictions, not consequences of the energy budget alone.
