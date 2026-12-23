# R169 · One calibrated transfer can outperform two beats

Use q=|cp| in J, r=√(1−β²), with β a speed ratio in this note. State i has U_i=M_i+J_i fixed independently, 0≤J_i<U_i. Adopt R159 absolute compensation B_i=J_i as a model assumption. In J,

    L=−Ur−J(1−r)²/2,       q=β[(U−J)/r+J],       H=qβ−L.

Since ∂q/∂β=(U−J)/r³+J>0, the positive branch is unique. Signed momentum is restored by reflection.

## 1. A response at fixed momentum

The envelope derivative is

    (∂H/∂J)_{q,U}=(1−r)²/2=:K(q;U,J).

Thus H increases strictly with J at q>0, starting at √(U²+q²). The excluded endpoint J→U gives the supremum U+q²/(2U) if q≤U and q+U/2 otherwise. Indeed the limiting Legendre objective is U+qβ−Uβ²/2 on [0,1] and the convergence is uniform. At q=0 all readings equal U. Near zero the sensitivity is q⁴/(8U⁴)+O((q/U)⁶) for fixed J/U. This test assumes an absolute H reference. By contrast at fixed nonzero β the energy derivative is 1−1/r+β²/2<0 while the derivative of H−qβ is K>0. Holding the wrong variable reverses the sign.

## 2. A transfer plus one beat

Let Q=U₂−U₁>0, J₁=x, J₂=x+j with 0≤j≤Q. For a common nonzero measured speed ratio b, t=√(1−b²), a matched transfer gives

    Y=ΔH−bΔq=tQ+j(1−t)²/2,       j=2(Y−tQ)/(1−t)².

Longitudinal signed impulses and the same velocity orientation are required. No free edge correction is assumed. The beat is a separate trial at a common nonzero q. At fixed β>0 the increase in q from state 1 to 2 is β[(Q−j)/r+j]>0. Hence at equal q the second state is slower and its K is strictly smaller. Consequently

    d[H₂(q)−H₁(q)]/dx = K₂−K₁ < 0.

For x∈[0,U₁) both internal states have positive M, including j=0 and j=Q. The parameter value x=U₁ is excluded. The compatible beat range is the interval from the limiting value at U₁ (excluded) to the value at zero (included). Every interior reading fixes x uniquely. At the excluded endpoint use the limiting expression in §1 for state 1, and also for state 2 if j=Q. At q=0 the beat is Q for all x. Unknown q calibration invalidates the inversion. For R164's example U₁=81/70 J, U₂=151/70 J, b=3/5 and Y=81/100 J give j=1/2 J. At q=54/35 J the gap 513/700 J occurs at x=0. Thus the absolute J pair is (0,1/2) J in this restricted family.

## 3. Two same-momentum beats alone can be ambiguous

Let x=J₁, y=J₂ independently. At q and 2q the beat Jacobian has rows (−K₁,K₂) evaluated at the two momenta. Nonzero determinant gives local invertibility. The sign need not be fixed, even with 0<y−x<Q. Here is an exact existence proof of a fold in the measured mapping.

Use numerical values in joules with U₁=1, U₂=2. Define D(q,x,y)=H₂−H₁. Near q=0 the implicit speed is analytic, uniformly near (x,y)=(3/4,3/2) on a compact interior neighborhood. With z=q/U and a=J/U,

    β=z−(1−a)z³/2+O(z⁵),
    K=z⁴/8 [1+(2a−3/2)z²+O(z⁴)].

Compare the q-beat with its value at the stated central pair. Divide the difference by q⁴/8 and extend analytically to q=0. At zero its level set is y=3/2+16(x−3/4), since its partial derivatives are −1,1/16. The implicit function theorem supplies smooth exact level curves y_q(x) for all sufficiently small q. On them y_q'=K₁(q)/K₂(q). The derivative of the second beat along this first level equals

    K₁(q) [K₂(2q)/K₂(q)−K₁(2q)/K₁(q)].

Dividing the bracket by 48q² leaves, at q=0,

    (y₀(x)−3/2)/4 − (2x−3/2) = 2(x−3/4).

This zero has positive slope. The implicit function theorem gives a nearby strict minimum of the second beat for each sufficiently small q>0. Every level just above the minimum and within both local branches therefore gives two distinct admissible pairs with exactly the same two beats. Their increments differ since y_q' remains near 16. The series proves a local sign change for the exact functions, not a coincidence of truncated predictions. Thus a matched transfer adds information a second beat can miss.

Finally, if absolute compensation or the functional family is dropped, an even Hamiltonian bump with double zeros at the measured momenta and a fourth-order zero at rest preserves the finite energies, slopes and rest curvature. Choose small amplitude on compact domains as in R160/four.md. This changes unmeasured responses even if the two-parameter inversion succeeds.

## 4. Which clock?

The [time-matters first-order formula](../../related/time-matters/proofs/D1-068.md) gives a normalized response b₀+(1−b₀)D after rest normalization. Adopting D=t=√(1−b²) is an extra premise. At a local transfer dU, b₀=dJ/dU and absolute compensation predict a conjugate response t+b₀(1−t)²/2. Their difference (affine minus conjugate) is b₀ b²/2. This vanishes at rest or b₀=0. For a common measured process and state the falsifier is therefore

    R_affine − (∂H/∂U)_p − b₀ b²/2 = 0

when comparing the two separately calibrated predictions. If both are asserted to give the same physical rate, their equality demands b₀ b²=0. A finite j/Q represents a path average, not automatically the local b₀. A constant b₀ or independent pointwise calibration is needed to substitute it. The fixed-p beat here means ΔH=ℏΔφ/T after phase unwrapping, independent timing, maintained coherence, packet overlap and removal of path, recoil and reference phases. It is not the fixed-velocity transfer. At J₁=J₂=0 the SEED norm branch gives H_i=√(U_i²+q²), while the fixed-speed moving calorimeter gives Y=tQ, consistent with the separate measurements. Pinned paths, equations and exclusions are also in P097/README.md and R160/clock.md.

## 5. Error and exchange

For fixed measured j and q, intersect a closed beat error interval with the range in §2, then invert the decreasing map, exchanging endpoints and keeping any open end. On a calibrated compact x interval, let μ=min(K₁−K₂)>0. An error radius δφ at known time T gives an x radius at most ℏδφ/(Tμ) around an exact compatible reading. With a bounded transfer error δY the j radius before clipping is 2δY/(1−t)². Propagate it through the beat using |∂D/∂j|=K₂≤1/2, taking μ over all admissible intermediate parameters. The resulting conservative numerator is ℏδφ/T+δY/(1−t)². If phase winding is unknown take the union over possible integers. The near-rest and zero-q limits lose conditioning. No laboratory error distribution is assumed.

P098 excludes a particular exchange explanation for persistent ideal channels. It neither certifies the Legendre law nor provides a clock generator. If an unknown exchange term contaminates Y, the premise of §2 must be restored by a measured correction or an independent bound. An exchange assignment alone supplies no independent beat prediction.

[R202/F03 review](../R202/F03.md) clarifies the open parameter boundary, derives both inverse sensitivities and distinguishes the two calibration procedures.
