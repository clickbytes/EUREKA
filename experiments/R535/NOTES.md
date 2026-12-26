# R535 · Testing dynamics by weighting the record

E-492 · [plan](PLAN.md) · [run](RUN-001.md) · [checks](check.py) · [review](review.md)

A known signed weight can test an oscillator equation without differentiating the clock observations. Two such weights suffice to eliminate one constant offset when at least one responds to it. The test can reject the model. A passing pair alone cannot certify even the linear equation.

## AF1 · A linear equation for a square

Take the homogeneous proper-time model in [R511](../R511/NOTES.md) at EUREKA e22584e. Absorb the positive constant readout sensitivity into a real dimensionless field $x$ so the calibrated log reading is $y=y_0+x^2$. Require a constant offset, no other drives and $x''+3Hx'+Qx=0$, with $H$ twice continuously differentiable and $Q=\omega^2$ continuously differentiable. These coefficients must be supplied or tested separately. The following algebra also permits zero frequency.

Write $z=x^2$. Then $z'=2xx'$ and $z''=2(x')^2-3Hz'-2Qz$. Differentiation and elimination of $(x')^2$ gives

$$Lz=z'''+A z''+B z'+C z=0,$$
$$A=9H,\qquad B=3H'+18H^2+4Q,\qquad C=12HQ+2Q'.$$

The coefficient units are inverse time to powers 1, 2 and 3. No division at a node or turning point occurs. This linear equation also holds for a sum of squares propagated by the same law. The [single-field test](../R538/NOTES.md) needs another constraint.

## AF2–AF3 · Move derivatives onto chosen functions

On a closed observation interval choose a dimensionless $C^3$ function $\psi$ with $\psi,\psi',\psi''$ zero at both endpoints. Define

$$w=-\psi'''+(A\psi)''-(B\psi)'+C\psi,\quad
I=\int wy\,dt,\quad c=\int w\,dt=\int C\psi\,dt.$$

Three integrations by parts give $I=\int\psi Ly\,dt=y_0c$. Both moments have units of inverse time squared. The boundary expression is $\psi y''+(A\psi-\psi')y'+(\psi''-(A\psi)'+B\psi)y$ and vanishes by construction. The clock data enter only through a weighted integral. The weight generally takes both signs.

For a collection with $c_1\ne0$, every $R_j=c_1 I_j-c_j I_1$ must vanish. This condition is also sufficient for one common offset to fit those linear tests, namely $I_1/c_1$. If all $c_j=0$, require all $I_j=0$ directly. This includes $H=0$ with constant $Q$ and the more general $Q'+6HQ=0$. A gate may also be insensitive by cancellation. A small $c_1$ gives an ill-conditioned offset.

## AF4 · Errors and completeness

If the pointwise reading error is bounded by $\epsilon$, the exact worst error in a single residual is $\epsilon\int|c_1w_j-c_jw_1|dt$ for arbitrary measurable error, attained by its signed weight. This accounts for shared samples. With separately recorded moments and absolute error budgets $e_j$, use $|c_1|e_j+|c_j|e_1$. These bounds omit errors in $H,Q$ and gate timing. A larger observed residual excludes the stated exact model at those budgets. Small pairwise residuals need not imply joint feasibility under one common error function.

If a single offset passes every smooth compactly supported test, then $Ly-Cy_0=0$ in distributions. For smooth records this follows directly by choosing a nonnegative test where a continuous nonzero residual has one sign. In contrast, finite averages require a [representability or error analysis](../R537/NOTES.md). Clock slopes from different historical windows do not supply these moments.

## AF5 · Exact two-gate witness

Use numerical time $t$ in a fixed unit $T$ on $[1,2]$, with $TH=1/t$ and $T^2Q=1/t^2$. Use dimensionless derivatives in this example. Here $L=t^{-3}(t\,d/dt+2)^3$. The choice $x=\sqrt3/t$ solves the field equation. Take $\psi_j=t^{j+2}(t-1)^3(2-t)^3$ for $j=1,2$. Direct integration gives

$$c=(2/35,3/35),\qquad I[7+3/t^2]=7c,\qquad R_2[t]=3/9800,\quad R_2[t^2]=8/3675.$$

A term proportional to $t$ is visible. The perturbation $t^2-64t/9$ gives exactly zero residual, although $L$ applied to it divided by $C$ is nonconstant. No change of offset makes it a solution. Scaling it down preserves positivity around the original square on this interval. This is a finite-test obstruction at zero noise.
