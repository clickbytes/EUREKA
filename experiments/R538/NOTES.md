# R538 · Can a linear clock equation certify a single field?

E-495 · 2026-12-26 · analytical execution of the frozen five-target plan. No measurement availability or empirical reconstruction is claimed.

## AI1 · State moments for a squared field

Let t be common proper time, H(t) have units t⁻¹, Q(t) have units t⁻², and x(t) be a dimensionless homogeneous field coordinate satisfying

\[
\ddot x+3H\dot x+Qx=0.
\]

Assume a calibrated dimensionless log ratio y has a known offset y₀ and positive square normalization absorbed into x, so z=y−y₀=x². Then z is dimensionless, ż has units t⁻¹ and z̈ has units t⁻². Define

\[
M[z]=\begin{pmatrix}
z & \dot z/2\\
\dot z/2 & (\ddot z+3H\dot z+2Qz)/2
\end{pmatrix}.
\]

For an actual single field this is exactly

\[
M[z]=\begin{pmatrix}x^2&x\dot x\\x\dot x&\dot x^2\end{pmatrix}.
\]

It is positive semidefinite and rank at most one, with determinant zero. Its entries are state moments, not direct measurements of the sign of x.

## AI2 · Induced third-order equation and determinant transport

Write the entries as m₀=z, m₁=ż/2, m₂=(z̈+3Hż+2Qz)/2. The single-field moment equations are

\[
\dot m_0=2m_1,\qquad
\dot m_1=m_2-3Hm_1-Qm_0,\qquad
\dot m_2=-2Qm_1-6Hm_2.
\]

Eliminating m₁,m₂ gives the induced equation

\[
\boxed{\dddot z+9H\ddot z+(3\dot H+18H^2+4Q)\dot z+(12HQ+2\dot Q)z=0.}
\]

The equation is linear and also admits rank-two moment trajectories. For any solution define Δ=det M=m₀m₂−m₁². The moment equations give

\[
\dot\Delta=\dot m_0m_2+m_0\dot m_2-2m_1\dot m_1=-6H\Delta,
\qquad
\Delta(t)=\Delta(t_0)\exp\!\left(-6\int_{t_0}^t H(s)\,ds\right).
\]

Thus rank-one or rank-two status is transported; the third-order law alone does not impose rank one. With scale factor a(t) satisfying H=ȧ/a, Δa⁶ is constant. The zero-determinant case remains zero across any regular interval, including zeros of x; no division by z or x is used.

## AI3 · Necessary and sufficient one-epoch test, including zeros

Assume H,Q are continuously differentiable and z is a C³ solution of the boxed equation on an interval. At any epoch t₀, a real single-field square representation z=x² by a solution x exists if and only if M[z] at t₀ is positive semidefinite and has rank at most one. For a symmetric 2×2 matrix this is equivalent to

\[
z(t_0)\ge0,\qquad
S(t_0)\equiv\frac{\ddot z+3H\dot z+2Qz}{2}\bigg|_{t_0}\ge0,
\qquad
\Delta(t_0)=zS-\frac{\dot z^2}{4}=0.
\]

Sufficiency: factor the PSD rank-one matrix as (x₀,v₀)(x₀,v₀)ᵀ, solve the second-order field equation with x(t₀)=x₀, ẋ(t₀)=v₀, and note that x² and z solve the same third-order linear equation with the same initial z,ż,z̈. Uniqueness gives z=x² throughout the interval. The simultaneous sign reversal (x₀,v₀)→(−x₀,−v₀) is unobservable in z.

The zero branches are explicit. If z(t₀)>0, Δ=0 forces S= ż²/(4z)≥0, so the determinant test suffices. If z(t₀)=0, Δ=0 forces ż(t₀)=0; the remaining condition is S=z̈/2≥0. Strictly positive z̈ is a genuine zero crossing with x=0 and ẋ≠0. If z̈=0, the state is x=ẋ=0 and uniqueness gives the trivial field. If z̈<0, no real square state exists. Negative z, or z=0 with nonzero ż, is impossible. A turning point with x≠0 and ẋ=0 has z>0, ż=0, S=0 and passes the test.

## AI4 · Rank-two false positive at fixed offset

For H=0, Q=ω²>0, choose two independent oscillator solutions x₁=A cos(ωt), x₂=A sin(ωt), A≠0, and set z=x₁²+x₂²=A². This positive constant solves the induced third-order equation, but

\[
M[z]=\begin{pmatrix}A^2&0\\0&\omega^2A^2\end{pmatrix},
\qquad \det M=\omega^2A^4>0.
\]

It is rank two and cannot be the square of one real oscillator. The fixed, known offset matters: a linear third-order equation accepts this false positive, while the moment test rejects it.

## AI5 · What an unknown offset can hide

For a candidate offset change c, replace z by z+c. The induced operator L obeys

\[
L[z+c]=L[z]+c(12HQ+2\dot Q).
\]

Therefore a fixed unknown offset is not generally a free symmetry: if 12HQ+2Q̇ is not identically zero, at most one offset can make the trajectory solve the induced equation. In a constant oscillator (H=0, Q=ω²), the constant shift is a symmetry. For the rank-two witness, z+c=A²+c and Δ=ω²(A²+c)². The only offset making it rank at most one is c=−A², which reduces it to the trivial zero field; no offset creates a nonzero one-field constant solution. In an expanding background with constant Q>0 and H nonzero on an interval, the coefficient is 12HQ≠0, so a nonzero offset shift spoils the third-order equation. If instead Q̇=−6HQ, constant shifts preserve that equation; the rank test still must be checked and need not pass.

The condition and offset analysis are mathematical properties of the harmonic model. An unknown clock zero, unknown calibration, varying alpha response, unequal gates or extra drivers can prevent constructing z in the first place. None is repaired by the third-order equation.

Reproduce with `.venv/bin/python -B experiments/R538/check.py`. The checker verifies the induced equation, determinant law, zero branches, the rank-two witness and the offset obstruction without time integration or simulation.
