# R217 · Independent review of curvature and inverse claims

Reviewed F01–F03 against the frozen [plan](PLAN.md) cf6864148e13ad9b7e909998f624f950d072827f, [tidal derivation](tidal.md), [inverse derivation](inverse.md) and [prior action](../R177/force.md). Source STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, S2–S3 in `docs/theory.md` and `proofs/scale.py`. The two scale fields are smooth, positive, prescribed and share one metric. Reviewed claim status is conditional.

## F01 · Hessian and endpoints

Starting independently from ln m_i = ln Λ + ln(a_i+b_i exp δ), the first derivative with respect to δ of the second term is f_i. The second derivative is a_i b_i exp δ/(a_i+b_i exp δ)^2 = f_i(1−f_i). This expression is valid also when either coefficient vanishes, since the nonzero row gives a strictly positive denominator. By the scalar Hessian chain rule,

    Hess ln(m_i/m_j) = (f_i−f_j)[H+(1−f_i−f_j)g⊗g],

where g=dδ, H=Hess δ. This verifies the factored sign and the pure-row branches. In an orthonormal spatial frame g has units m^−1, H and g⊗g have units m^−2. The tensor g⊗g is nonnegative as a quadratic form on real vectors, including spatial rest vectors; no positivity follows for its Lorentzian trace. The Hessian is symmetric because the Levi-Civita connection is torsion-free. The nonlinear contribution alone vanishes at f_i+f_j=1, and its coefficient may change sign independently of the overall contrast.

## F02 · Projection and deviation conventions

Set u·u=−c² and P=I+u⊗u♭/c². For h=ln(m_i/m_j), the action gives ΔA=−c²P(grad h). The common initial velocity extension u is required when differentiating this difference. Differentiating the projector gives

    (∇_ξ P)grad h = (u h)∇_ξ u/c²
                     + u ⟨∇_ξ u,grad h⟩/c².

Since ∇_ξ u is orthogonal to u, projecting the derivative yields

    P∇_ξ ΔA = −c²P(Hess h)^♯(ξ) − (u h)∇_ξ u.

The second term survives unless the velocity extension is locally parallel or u h vanishes. No general symmetry of the projected response tensor follows with this term included. The initial-rest flat laboratory comparison uses a constant velocity extension and satisfies the reduction exactly.

For the curvature convention R(X,Y)Z=∇_X∇_Y Z−∇_Y∇_X Z−∇_[X,Y] Z, torsion-freeness and [u,ξ]=0 give ∇_u ξ=∇_ξ u. Thus ∇_u² ξ=∇_u∇_ξ u=R(u,ξ)u+∇_ξ A. This sign is correct. The commuting relation holds for the connecting vector Lie-transported by each smooth congruence with its own synchronized proper-time parameter. When comparing two species at release, the two congruences must have the same initial u and ξ at the event and the same specified initial velocity variation. Curvature then contributes the same tensor to both equations and cancels. Arbitrary spatial projection of an evolved connecting vector need not commute with u. Comparing evolved trajectories, distinct metrics, independently chosen spatial velocities or different events does not justify this cancellation. The cited derivation includes these restrictions. The cancellation therefore gives a local test on the force response and not an autonomous tidal evolution law.

A rest-space restriction of the spacetime Hessian can differ from the intrinsic Hessian of a chosen curved release slice by a normal-gradient term. In particular a spatially constant ratio on a curved slice need not have vanishing restricted spacetime Hessian when its normal derivative is nonzero. The flat static formula and the locally parallel covariant extension avoid conflating these interpretations.

## F03 · Algebraic sufficiency and attainable fractions

Two distinct normalized contrasts T_1,H+k_1Q and T_2,H+k_2Q at the same event obey k_1−k_2=f_2−f_1. Solving entry by entry gives the stated Q=(T_1−T_2)/(f_2−f_1) and H=T_1−k_1Q. For any measured symmetric matrices the inversion always defines some symmetric H,Q. A necessary additional condition on Q is positive semidefinite and rank ≤1. It is also sufficient to factor Q=g g^T with real g, unique up to sign when Q≠0. Rank one alone permits a negative eigenvalue, so the sign control is necessary.

For data containing first-order contrasts, reconstruct g from any nonzero fraction difference and require all other contrasts to agree with it, including Q=g g^T. A zero Q with nonzero first-order contrast fails. Additional pair contrasts, if measured independently, must reproduce the recovered H,Q. In particular three pair observations must close under J_ik+J_kj=J_ij when measured in the same axes and sign convention. If only two distinct fractions are available, first-order data recover g and remove the second-order ambiguity; the three-fraction condition is required for the proposed second-order-only reconstruction.

The fraction premise matters. For fixed rows a_i,b_i both positive, each calibrated fraction must satisfy r=a_i f_i/[b_i(1−f_i)] for the same finite positive r. A pure Higgs row a_i=0 has f_i=1, a pure strong row b_i=0 has f_i=0. Interior rows cannot attain these endpoint fractions at finite positive r. Arbitrary independently assigned fractions need not admit a common mass law. Given attainable fractions and compatible derivatives, the quadratic local δ field and arbitrary positive Λ in the inverse proof establish local sufficiency. A smooth profile constructed at one event does not establish a globally consistent field or dynamics.

The two exact controls were replayed successfully with `.venv/bin/python experiments/R217/tidal.py` and `.venv/bin/python experiments/R217/inverse.py`. I found no sign or rank error. The restrictions on hypersurface Hessians and common initial velocities are important to retain when publishing condensed equations. This was an independent derivation and scope review, not a numerical simulation or empirical validation.

## Suggested separate next protocol · Charged probes and scale gradients

Extend the prescribed timelike mass action to a charged probe under an explicitly stipulated external, minimally coupled electromagnetic four-potential. The action is

    S_i = −c²∫ m_i dτ + q_i ∫ A_μ dx^μ.

Use x⁰=ct, SI units, charge q_i in C, A_μ in V s m^−1 and F=dA with F_{μν}=∂_μ A_ν−∂_ν A_μ. The second term has units J s. Variation with fixed endpoints should give

    m_i ∇_u u = −c²P grad m_i + q_i F^♯(u).

Here the spatial components of F^♯(u) in the rest tetrad equal the electric field under the stated convention. Its contraction with u vanishes by antisymmetry, preserving normalization. This is a candidate for a separate protocol. The STO mass law alone does not stipulate this electromagnetic coupling.

Five linked targets for that study:

1. Independently derive the charged variable-mass force from the action and check signs, units, gauge invariance for fixed endpoints and the neutral limit.
2. At common initial u and identical calibrated mass functions m_i for an ideal matched pair with charges ±q_i, derive the charge-even acceleration mean −c²P grad ln m_i and charge-odd half-difference q_i F^♯(u)/m_i. Check that the assumption of matching mass functions cannot be inherited merely from opposite charge labels.
3. For neighboring initial rest releases, differentiate both channels and recover the R217 Hessian from the charge-even composition contrast. Show the odd derivative contains both the field gradient and inverse-mass gradient, so constant external field alone does not generically imply constant odd acceleration.
4. Ask whether two species in the same nonzero rest electric field provide their mass ratio through the charge-odd half-differences d_i and d_j. Candidate relation m_i/m_j = |q_i/q_j| |d_j|/|d_i|, with a vector collinearity and charge-sign condition. Establish zero-field, unknown charge and unmatched-velocity obstructions. If composition rows are calibrated, consider the F04 inverse.
5. Check whether a universal conformal mass reparameterization preserves the charged action when A is held fixed, and distinguish this passive external-field case from dynamical Maxwell fields and sources. A nonzero scalar force can fail to be identified by one charged species; establish exactly when matched charge reversal or calibrated multiple charges are sufficient.

The result would connect S2–S3 to electromagnetic metrology and produce a second route to ratio estimation independent of mass-proportional clock calibration. Every premise above is proposed for review. Actual charged matter, opposite charge preparations, electromagnetic self-energy, spin and radiative effects need separate modeling before claiming an experimental discriminator.
