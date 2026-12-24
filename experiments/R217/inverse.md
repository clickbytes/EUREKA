# R217/F03 · Two composition contrasts determine the local ratio curvature

[Frozen plan](PLAN.md) cf6864148e13ad9b7e909998f624f950d072827f. STO S2–S3 ([pinned source](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py), revision 27f8d868ed16cc121bd908dd641cb5859611d6a4), with the timelike action from [R177/F03](../R177/force.md). Use a static flat laboratory, prescribed positive smooth scales in kg, dimensionless fixed nonnegative response coefficients, noninteracting test probes, and identical initial rest velocities. All derivatives and measurements below refer to the same event in the same Cartesian axes.

## Independent forward check

Let `r=v/Lambda>0`, `delta=ln(r)`, `q=grad(delta)`, `H=Hess(delta)`, and `Q=q q^T`. The species mass is `m_i=Lambda(a_i+b_i r)`. The known dimensionless fraction is `f_i=b_i r/(a_i+b_i r)` in [0,1]. For nonzero row (a_i,b_i), differentiating f gives `d f_i=f_i(1-f_i)d delta`. In particular this holds on the pure-scale endpoint branches. Subtract the common log mass derivative:

```text
grad ln(m_i/m_j) = (f_i-f_j) q
Hess ln(m_i/m_j) = (f_i-f_j)[H+(1-f_i-f_j) Q].
```

The first relation follows from S2. The second follows by product differentiation, using `f_i(1-f_i)-f_j(1-f_j)=(f_i-f_j)(1-f_i-f_j)`. The sign in the curvature correction may be positive, negative, or zero. Equal fractions kill both contrasts. A spatially stationary ratio (q=0) at a point can have nonzero H. Spatial constancy on a neighborhood gives both q=0 and H=0. One constant ratio along a curve only constrains its derivative along that curve.

From the mass action, `a_i=-c^2 grad ln(m_i)` at rest, so the differential acceleration D_ij and its spatial Jacobian J_ij satisfy

```text
D_ij = -c^2 (f_i-f_j) q
J_ij = -c^2 (f_i-f_j) [H+(1-f_i-f_j) Q].
```

Both signs are fixed by acceleration toward decreasing mass. The common contribution from Lambda cancels. Differentiating the acceleration *after* taking the rest-release limit is legitimate because every neighboring release is set at rest in one static inertial frame. J is a spatial gradient of an initial acceleration in s^-2. It is not the full evolving relative acceleration of two trajectories. In curved spacetime the corresponding covariant derivative of the force difference includes the derivative of the common velocity projector unless that derivative is made zero at the event. A general worldline deviation also depends on geometry, trajectory velocity, and the variation of the force with velocity.

## Inverse at one event

Choose distinct calibrated fractions f0, f1, f2 (ordered labels are optional). For i=1,2 define

```text
T_i = -J_i0/[c^2 (f_i-f0)],     k_i = 1-f_i-f0
T_i = H + k_i Q
Q = (T_1-T_2)/(f2-f1)
H = T_1-k_1 Q.
```

The determinant of the coefficient matrix with rows (1,k1),(1,k2) is k2-k1=f1-f2. No division by a gradient component is needed. All matrices H,Q,T_i have units m^-2; q has units m^-1. Small pair contrasts amplify observation errors; near-coincident f1 and f2 the curvature inversion independently loses conditioning.

The following exact tests apply to the inverse under the stated premises.

- T_1 and T_2 are symmetric. Q is symmetric positive semidefinite with rank at most one. A negative trace or an eigenvalue below zero obstructs the model. Rank one alone is insufficient because a negative rank-one matrix cannot represent a real gradient outer product.
- Q=0 implies q=0. Otherwise Q=lambda e e^T with unit e and positive lambda, so q=+/-sqrt(lambda)e. Second-order data alone leave this sign ambiguous. If first-order releases are measured, every normalized -D_ij/[c^2(f_i-f_j)] must agree with the same q and its exact outer product must equal Q. For equal-fraction pairs use D_ij=J_ij=0 without dividing.
- If only two distinct fractions are available, the second-order equation contains H and Q in one linear combination. With no first-order data, arbitrary q can be chosen and absorbed by changing H. With first-order data one nonzero fraction contrast already determines q and one second-order contrast then determines H. If all fractions coincide, every differential measurement vanishes for this model regardless of q,H, and no ratio jet is recovered.

For consistency of the local inverse, these constraints are sufficient within the static flat model, provided the fractions are attainable with the given coefficients and ratio at the event. Given any compatible q and symmetric H, choose a local coordinate X from the event, delta(X)=delta0+q^T X+X^T H X/2, choose any positive smooth Lambda, and set v=Lambda exp(delta). The two derivatives and the fields are realized exactly. No gravitational source or field equation is inferred.

## Exact witness and controls

Take dimensionless coordinates X/ell, with ell a positive laboratory length. At the event let r=1, rows (4,1),(1,1),(1,4) and fractions (1/5,1/2,4/5). Let ell q=(2,-1,0) and ell² H=[[3,1,0],[1,-2,2],[0,2,1]]. Then

```text
ell² Q = [[4,-2,0],[-2,1,0],[0,0,0]]
ell² T_1 = [[21/5,2/5,0],[2/5,-17/10,2],[0,2,1]]
ell² T_2 = [[3,1,0],[1,-2,2],[0,2,1]].
```

Here the second contrast has k2=0, whereas k1=3/10. Independent differentiation of the positive mass profiles recovers the above gradients and Hessians exactly. Exchanging labels preserves both normalized matrices and the recovered H,Q. A negative rank-one Q and a positive rank-two Q each violate different inverse constraints. Using Q=0 with nonzero q is another obstruction. Reproduce with `.venv/bin/python experiments/R217/inverse.py`.
