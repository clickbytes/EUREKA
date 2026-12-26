# R536 · Separating a constant mass term from a density term

E-493 · [plan](PLAN.md) · [run](RUN-001.md) · [check](check.py) · [review](review.md)

**An expanding model can identify two frequency coefficients and the clock offset from one ideal record. Even a unique answer can come from two independent field components.** This is an exact identifiability result. It supplies no present-day sensitivity estimate.

## AG1 · Prescribed background

Use the [R535 operator](../R535/NOTES.md) at 0272c9b with the R511 clock normalization and no free source. Let $a>0$ be a known dimensionless scale factor, normalized at a specified reference epoch, at least three times continuously differentiable in the same proper time as the clock. Take $H=a'/a$, $r=a^{-3}$, $Q=\mu+\kappa r$. Both $\mu=m^2$ and $\kappa$ have units of inverse time squared in natural units. Assume nonnegative coefficients for the physical example. The identity itself permits other signs. This density law is an added homogeneous premise. In particular a local experiment need not sample the cosmological density.

Because $r'=-3Hr$, the coefficient of $y-y_0$ in R535 is $12H\mu+6H\kappa r$. Define

$$L_0 y=y'''+9Hy''+(3H'+18H^2)y'.$$

## AG2–AG3 · Linear measurements with a product constraint

At any epoch there is one row of a linear system

$$M=(4y'+12Hy,\quad r(4y'+6Hy),\quad -12H,\quad -6Hr),$$
$$M(\mu,\kappa,p,q)^T=-L_0y,\qquad (p,q)=y_0(\mu,\kappa).$$

All entries have inverse time units before integration. To avoid clock derivatives multiply each row by an R535 test function and integrate. The first two entries become integrals of $y$ against $-4\psi'+12H\psi$ and $-4(r\psi)'+6Hr\psi$. The last entries integrate directly. The right side is the negative adjoint moment with $Q=0$. This implementation assumes access to the weighted record. See [R537](../R537/NOTES.md).

An exact fit to the selected linear tests with a physical offset exists precisely when the solution space intersects the allowed coefficient range and

- $\mu q=\kappa p$ for $(\mu,\kappa)\ne(0,0)$, using $p/\mu$ or $q/\kappa$ as available, or
- $p=q=0$ at the origin, where the offset is free.

For example, $(0,0,1,0)$ passes the cross product and fails the original model. Rank four gives at most one lifted answer. Lower rank requires the intersection test. A shift $y\mapsto y+d$ adds $(\mu d,\kappa d)$ to the last two unknowns and leaves the physics unchanged. Errors in y affect **both** sides of the system, so this rank calculation cannot be used as an uncertainty estimate.

## AG4 · An expanding positive control

Measure proper time in a fixed unit T and write t for its positive numerical value. Set $a=t^{2/3}$, $TH=2/(3t)$, $T^2\mu=1$, $\kappa=0$. The exact solution $x=\sin(t)/t$ gives $y=7+x^2$. With numerical derivatives, the four rows at $\pi,2\pi,\pi/2,\pi/4$ in that order have determinant $-98304/\pi^{11}$. The unique numerical answer is $(1,0,7,0)$. Thus a zero density coefficient can be distinguished from trading mass for density. The epoch order and time units matter for the determinant.

The same existence claim holds for smooth finite gates. Choose nonnegative unit-integral test functions around each epoch with support shrinking to that epoch. By continuity the integrated rows converge to the point rows, so for sufficiently small positive widths the determinant remains nonzero. This argument makes no assertion about conditioning. Small widths amplify noise through weight derivatives. Continuous dependence of linear ODE solutions on smooth coefficients on this compact positive-time interval also preserves nonzero determinant for sufficiently small positive $\kappa$ with fixed initial data.

## AG5 · Two different failures

For a static $a=1$, each row is $(4y',4y',0,0)$, so only $\mu+\kappa$ can be recovered for a changing compatible record. A constant record makes the entire row zero. At an isolated $H=0$ a single row loses its offset columns, while other epochs can retain them.

Return to the expanding example and take $y=7+(\sin^2 t+\cos^2 t/2)/t^2$. The two quadratures both solve the same field equation. The squared sum satisfies all R535 linear tests, and the same four rows now have determinant $-41856/\pi^{11}$ with the same unique coefficients. Yet with $z=y-7$ the [state determinant](../R538/NOTES.md) is

$$z(z''+3Hz'+2Qz)/2-(z')^2/4=1/(2t^4)>0$$

in numerical units. A single square would give zero. No alternative offset or parameter choice in this family restores single-field compatibility. The extra determinant constraint has physical content even after the clock offset and both frequency coefficients are identified.

This is conditional on the adopted readout. A nonzero environmental coefficient alone does not determine a coupling without the density normalization and the source model. The same separation is unavailable for an arbitrary unknown function $Q(t)$.
