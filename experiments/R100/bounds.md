# R100/T03–T04 · Mass-phase integrand and sharp history bounds

## Lab-coordinate integrand

For a positive-energy timelike target state with lab energy $E(t)>0$ and momentum $\mathbf p(t)$,
\[
M^2c^4=E^2-c^2|\mathbf p|^2,\qquad
\frac{d\tau}{dt}=\frac{Mc^2}{E}=\sqrt{1-\frac{c^2|\mathbf p|^2}{E^2}}.
\]
Under the explicitly stipulated Compton mass-phase model, the phase-energy integral is
\[
I:=\hbar\Phi=\int Mc^2\,d\tau
=\int_0^T\left(E-\frac{c^2|\mathbf p|^2}{E}\right)dt.
\]
The integrand is positive for finite timelike speed and has units J; $I$ has units J s. It is the Legendre path energy $H-\mathbf p\cdot\mathbf v$ for the relativistic dispersion $H=E(\mathbf p)$ and its Hamiltonian velocity $\mathbf v=c^2\mathbf p/E$. Thus the same expression is the matched-path phase-energy rate used in R91/P044 under its plane-wave phase premise. Integrating rest energy $Mc^2$ against coordinate time alone would omit the proper-time factor.

Controls: at rest $\mathbf p=0$, the integrand is $E=Mc^2$. At fixed E and speed $u=|\mathbf v|$, it is $E(1-u^2/c^2)$. It tends to zero as $u\to c^-$ at fixed E, but remains positive for every timelike state. A null state with $M=0$ is outside the positive-timelike target class.

## Sharp bounds from integrated records

Suppose the reduced history record gives
\[
A=\int_0^T E\,dt>0,\qquad \mathbf B=\int_0^T\mathbf p\,dt.
\]
Weighted Cauchy–Schwarz, componentwise and summed, gives
\[
\int_0^T\frac{|\mathbf p|^2}{E}dt\ge\frac{|\mathbf B|^2}{A},
\qquad I\le A-\frac{c^2|\mathbf B|^2}{A}.
\]
Equality holds exactly when $\mathbf p/E$ is constant almost everywhere, equivalently a fixed velocity on the history. This requires $c^2|\mathbf B|/A<c$ for a positive timelike equality witness.

Now impose the speed cap $|\mathbf v|\le V<c$. Pointwise,
\[
I\ge (1-V^2/c^2)A.
\]
The class is nonempty only if $c^2|\mathbf B|/A\le V$; this follows by integrating $|\mathbf p|\le EV/c^2$. Under that feasibility condition, both bounds are sharp in the relaxed measurable-profile class. The upper witness is the constant-velocity history with $\mathbf v_*=c^2\mathbf B/A$ and any positive energy profile integrating to A. For the lower witness, set the speed equal to V throughout and mix two opposite velocities along $\widehat{\mathbf B}$ (or any opposite pair if $\mathbf B=0$): choose time-energy weights
\[
\lambda_\pm=\frac12\left(1\pm\frac{c^2|\mathbf B|}{VA}\right)
\]
at $\mathbf v=\pm V\widehat{\mathbf B}$. Use constant lab energy $E=A/T$ and corresponding durations $T\lambda_\pm$. Their integrated momentum is $\mathbf B$ and $I=(1-V^2/c^2)A$. At V=0 feasibility forces $\mathbf B=0$ and the two bounds coincide at $I=A$. If $\mathbf B=0$ with V>0, the equal-duration opposite-speed mixture attains the lower bound. These witnesses are allowed profiles, not derived photon-emission histories.

The observed interval is therefore
\[
(1-V^2/c^2)A\le I\le A-c^2|\mathbf B|^2/A,
\quad A>0,\quad c^2|\mathbf B|\le VA.
\]
Both endpoints have units J s. The interval can collapse, for example when $V=0$ or when the feasible mean speed reaches V. Adding the independent sensor $C_p=\int c^2|\mathbf p|^2/E\,dt$ fixes $I=A-C_p$ exactly. The total energy and momentum integrals alone generally leave a nonzero interval.

## Verification and scope

`bounds_check.py` verifies the relativistic integrand, unit-consistent bounds, feasibility condition, equality witnesses, collapsed/zero-momentum limits and exact sensor identity. Rational dimensionless controls are checked at 50 digits. The profile optimization allows unrestricted measurable timelike states under a pointwise speed cap; it does not prove reachability under any emission, recoil or material law. Phase is conditional on the stated Compton action model, not an operational clock claim.

Correction record: an initial lower-bound attempt applied Jensen to the mean velocity without retaining the pointwise speed cap. The sharp lower bound depends on V and is attained by endpoint-speed mixtures. The corrected feasible class and equality construction are stated above.
