# R93 T05 · Finite phase/momentum consistency

Frozen plan 9ac5e4b. For a common homogeneous differentiable convex dispersion H=U f(z), z=pc/U, beta=f'(z), the Legendre path rate g=f−beta z obeys dg/d beta=−z at fixed calibrated homogeneous model. The same relation follows from P024's mixed-partial compatibility after using the common coordinate change. At beta1<beta2, the integral is exact:

D=−(g(beta2)−g(beta1))/(beta2−beta1) = average z(beta).

Strict convexity implies z increasing, so z1<=D<=z2. With endpoint observations g_i±e_gi and z_i±e_zi, a necessary feasibility interval is

z_1,obs−e_z1 <= D_obs+(e_g1+e_g2)/(beta2−beta1),
D_obs−(e_g1+e_g2)/(beta2−beta1) <= z_2,obs+e_z2.

This test allows any monotone interpolant. The endpoints are sharp infimum/supremum over unconstrained monotone histories, approached by steep transitions near one edge; with strictly increasing continuous z and distinct endpoints they are strict and not attained. If z derivative or curvature bounds are supplied, a tighter test is possible. Noise in beta calibration would also affect denominator and interval positions; here beta is exact. Phase observations must be converted to the dimensionless g with the declared SI gap and unwrapped angular phase. Failure of the interval rejects that calibrated pair of records for a common convex homogeneous Hamiltonian; it does not distinguish an underlying physical breakdown from calibration error or a model outside the allowed class.

Root record: z_R=beta/sqrt(1−beta²), g_R=sqrt(1−beta²). Logcosh record: z_L=atanh beta, g_L=1−0.5 ln(1−beta²)−beta atanh beta. Both individual records satisfy the derivative and integral relation. Their hybrid z_R with g_L violates the point identity for beta!=0, but a coarse interval can conceal this mismatch. For beta=.1,.2 the mean z_L lies between the root endpoint values. For beta=.6,.62, the mean z_L lies below the lower root endpoint because atanh(.62)<.75=z_R(.6). At e_g1=e_g2=1e−5 and e_z1=e_z2=.001 the intervals remain separated. Test both arms numerically with high precision. This is a finite measurement obstruction requiring no numerical differentiation. It is also compatible with P024's independent finite p,U loop test. The next graph can optimize finite receiver placements and compare uncertainty in source amplitude, velocity calibration and clock response normalization.
