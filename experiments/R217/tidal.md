# R217/F01–F02 · Composition curvature and neighboring release gradients

[Plan](PLAN.md) cf6864148e13ad9b7e909998f624f950d072827f. Source STO S2–S3, E2 and `proofs/scale.py` at 27f8d868ed16cc121bd908dd641cb5859611d6a4. EUREKA [R175/F02](../R175/action.md), [R176](../R176/RUN-001.md), [R177/F03](../R177/force.md) and P031/F01–F02 at base 987dd05b4b823e9975eeaefc20c3f0b4e9d692c8. All scale fields are prescribed, smooth and positive. The two-origin coefficients are constant, nonnegative and not both zero in a row. Write the mass scales in kg, or convert energies to kg by the same fixed c². Use one background metric and the timelike point action.

## F01 · Second derivative of the mass ratio

Let $r=v/\Lambda>0$, $\delta=\ln r$, $m_i=\Lambda(a_i+b_i r)$, and $f_i=b_i r/(a_i+b_i r)$. Then $0\le f_i\le1$ and

$$
d\ln(m_i/m_j)=(f_i-f_j)d\delta,\qquad
df_i=f_i(1-f_i)d\delta.
$$

The latter also holds for pure scales ($a_i=0$ gives $f_i=1$ and $b_i=0$ gives $f_i=0$). With the Levi-Civita connection and the dimensionless ratio $h_{ij}=\ln(m_i/m_j)$,

$$
\begin{aligned}
\nabla^2 h_{ij}
&=(f_i-f_j)\nabla^2\delta+
[f_i(1-f_i)-f_j(1-f_j)]\,d\delta\otimes d\delta\\
&=(f_i-f_j)
\big[\nabla^2\delta+(1-f_i-f_j)d\delta\otimes d\delta\big].
\end{aligned}
$$

Every term has dimension inverse length squared when spacetime coordinates are in metres. The coefficient of the outer product inside the brackets may be positive, zero or negative. It vanishes when $f_i+f_j=1$. The product tensor is positive semidefinite on a rest-space slice, but the complete Hessian has no universal sign. The row contrast itself changes sign under index exchange. If the rows are proportional, $f_i=f_j$ at every positive $r$ and the entire derivative vanishes. If $r$ is constant on a neighborhood, both derivative orders vanish even when $\Lambda$ varies. A stationary point of $r$ alone removes only the outer product, leaving the Hessian term. Treating the fractions as constants when differentiating would incorrectly erase this response curvature.

## F02 · Static spatial response and covariant comparison

In one flat inertial frame, compare all probes at zero spatial velocity on a common release slice. The point action gives coordinate acceleration at rest $\mathbf{a}_i=-c^2\boldsymbol\nabla\ln m_i$, where the logarithmic derivative is understood relative to a fixed mass unit. For all spatial indices $p,q$,

$$
\partial_q(a_i^p-a_j^p)=-c^2\partial_p\partial_q h_{ij}.
$$

Thus the differential release gradient is symmetric, in s⁻². Its trace is $-c^2(f_i-f_j)[\nabla^2_{\rm Lap}\delta+(1-f_i-f_j)|\boldsymbol\nabla\delta|^2]$. Here $\nabla^2_{\rm Lap}$ denotes the Euclidean Laplacian. This spatial result also holds instantaneously for time-dependent scales if the probes are released at rest on the same flat-frame time slice. It does not imply a relation for arbitrary velocities or later separation. A finite separation $\xi$ measured in metres approximates the acceleration change by the local gradient times $\xi$ at first order.

In curved spacetime use one metric of signature $(-+++)$, a common future-directed four-velocity $U$ with $g(U,U)=-c^2$, and the orthogonal projector $P^\mu{}_{\nu}=\delta^\mu{}_{\nu}+U^\mu U_\nu/c^2$. The prior R177 action variation gives $A_i=\nabla_U U=-c^2P\,\mathrm{grad}\ln m_i$ for species $i$ at that event. Two species evaluated at the same event and velocity have

$$
\Delta A_{ij}=-c^2P\,\mathrm{grad}h_{ij}.
$$

To differentiate this response at release, specify a common velocity extension on the initial slice, with spatial variation along $\xi$ orthogonal to $U$. Then

$$
P\nabla_\xi\Delta A_{ij}
=-c^2P(\nabla^2 h_{ij})^\sharp(\xi)-(U h_{ij})\nabla_\xi U.
$$

Indeed $\nabla_\xi P$ contains two terms from differentiating $U\otimes U^\flat/c^2$. Projection annihilates the one parallel to $U$ and $g(U,\nabla_\xi U)=0$. With a locally parallel extension ($\nabla_\xi U=0$ at the event), the first term alone survives, so an orthonormal spatial basis measures the restricted spacetime covariant Hessian. The same reduction holds if $U h_{ij}=0$. A general rotating or expanding velocity extension with a nonzero temporal log-ratio derivative retains the second term. If the initial slice is curved, its intrinsic Hessian need not equal the restricted spacetime Hessian without the appropriate normal-derivative correction.

With curvature convention $R(X,Y)Z=\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z$, a smooth congruence of each species obeys $\nabla_U\nabla_U\xi=R(U,\xi)U+\nabla_\xi A$ for commuting $U,\xi$. In an initial comparison with matching $U$, $\xi$, and spatial velocity extension, the background curvature term $R(U,\xi)U$ is identical and cancels in the species difference. The acceleration difference and its derivative still depend on the prescribed scale ratio and metric. For arbitrary later times the two congruences can have different positions, velocities, and separation vectors, so this cancellation is not a general relative-motion evolution equation. Species-specific metrics, external forces, self-gravity of probes and varying composition rows are outside the protocol.

## Exact controls

Run `.venv/bin/python experiments/R217/tidal.py`. The control differentiates the logarithmic mass ratios independently, including mixed spatial derivatives, takes pure-scale and proportional-row branches, and tests a nonconstant common scale. It checks the coefficient sign with rational fractions, a stationary point with nonzero curvature, and the rest-frame projected derivative using an explicitly normalized local velocity extension. The geometric comparison is the tensor derivation above. It is not a field equation, an empirical prediction independent of the action, or a curvature measurement without additional calibration.

The initial exact test used structural equality for an unreduced proportional-row quotient, then for a constant ratio with an unreduced common scale. Both produced failed assertions even though the residuals simplify to zero. The corrected test cancels the quotients before taking derivatives. A third structural comparison of an expanded and a factored rest-frame force derivative failed. Comparing the simplified residual rather than formula shape fixed the control. No mathematical claim was changed.
