# R512 · Four clock readings can test a specified field history

E-469 · 2026-12-26 · [plan](PLAN.md) · [check](check.py) · [output](results.txt) · [review](review.md) · [run](RUN-001.md)

**Four exact readings can reject the quadratic model even when its offset, phase and amplitude are unknown.** The coefficients of the differential equation and the observation times must be specified independently. Singular sampling calls for a different test. With noise, exact failure is insufficient for rejection.

## J1–J2 · General time dependence

Use [R511](../R511/NOTES.md) at EUREKA 0929183 for the calibrated dimensionless reading, homogeneous equation and input pins. Let a and b be two independent dimensionless solutions. For instance choose initial states (1,0) and (0,1/τ) for a fixed time unit τ. Linearity gives $\sqrt{g/2}\,\phi=ax+by$ with constant dimensionless x,y. Then

$$Y_i=Y_*+a_i^2 X+2a_i b_i Z+b_i^2 W,\quad (X,Z,W)=(x^2,xy,y^2).$$

Subtract the first row from the others. Solve the resulting linear system for X,Z,W. The exact feasibility criterion is that its solution set contains a point with

$$X\ge0,\qquad W\ge0,\qquad XW=Z^2.$$

Necessity follows by squaring. For X positive take $x=\sqrt X$, $y=Z/x$. Otherwise Z vanishes and $x=0$, $y=\sqrt W$ works. Recover the offset from the first reading. This includes the zero field. The global sign is lost. With three independent differences the point is unique before checking the constraint. Any extra observations must fit the same coefficients. A rank deficiency alone decides neither feasibility nor identifiability on the constrained set.

## J3 · Constant damping and equal spacing

For constant H and $\omega>3|H|/2$, define $\nu=\sqrt{\omega^2-9H^2/4}$, $r=e^{-3HT}$, $\theta=2\nu T$. For spacing T and indices 0 through 3, squaring the decaying sine and cosine modes gives

$$Y_j=Y_*+r^j(A+B\cos j\theta+D\sin j\theta),\quad A\ge0,\quad A^2=B^2+D^2.$$

Here $A=(X+W)/2$, $B=(X-W)/2$, $D=Z$ for the damped cosine and sine basis. The determinant for columns in order offset, A, B, D is

$$2r^3(r-1)[(r-1)^2+2r(1-\cos\theta)]\,(1-\cos\theta)\sin\theta.$$

This follows by replacing the last two columns by complex powers with bases $r e^{\pm i\theta}$ and using the Vandermonde product, or by [direct expansion](check.py).

## J4 · Counterexamples and zero branches

- For r = 1/2 and θ = π/2 the four readings $5+r^j$ give A = 1, B = D = 0 uniquely. They violate the equality. The tuple (5,−5,3,4) of coefficients passes the equality but violates positivity. The tuple (5,5,3,4) passes both.
- At θ = 2πn a pure sine field can vanish at all samples even with damping. At θ = (2n+1)π and r ≠ 1 constant readings require A+B and A−B both zero by comparing equal parities. The constraint forces D = 0 too.
- At H = 0 with nonzero sin θ the offset and A share a column. Write $d_j=Y_{j+1}-Y_j$. The exact test reduces to $d_2-2\cos\theta\,d_1+d_0=0$ since differences are harmonic. Conversely the first two differences determine B,D, then $A=\sqrt{B^2+D^2}$ and the offset follows. The singular linear fit therefore still permits a test.

## J5 · Short baselines

The leading determinant as T approaches zero is

$$-3H[(3H)^2+(2\nu)^2]\,(2\nu)^3 T^6.$$

For constant H at the R511 reference value and four readings ten years apart (30 years total), the determinants at the two free mass endpoints are approximately −3.72 × 10⁻³⁵ and −5.67 × 10⁻³¹. The columns approach dependence rapidly. These dimensionless numbers depend on the basis. They are neither condition numbers nor detection thresholds. Evaluate small differences with expm1 and half angles. A real test would intersect the error region of the calibrated readings with the constrained predictions, including finite exposure and clock drift.

Reproduce with `python -B experiments/R512/check.py`. The finite reading criterion tests a specified quadratic oscillator and does not distinguish it from other mechanisms producing the same records.
