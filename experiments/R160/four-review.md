# Independent review · R160 arm E

## Result

The four-speed divided-difference claim and the rational coefficient check are correct. For nodes `(4/5,3/5,1/2,1/3)`, the interpolation remainder factor is

    |(r4-r1)(r4-r2)(r4-r3)|/3! = 7/2025.

The bound applies to the residual from the quadratic interpolant through the first three readings when `Y` is `C^3` on the closed interval and `sup|Y'''|≤K`. The coefficient has no units because `r` is dimensionless, so the bound has units J when `K` is in J. It is not a bound on a physical effect unless the regularity premise covers the fully calibrated observable and its errors.

The cubic witness is also exact: adding `a∏_{i=1}^3(r-r_i)` leaves the first three values fixed, changes the fourth by `a∏_{i=1}^3(r4-r_i)`, and gives third divided difference `a`. Since each `r_i` is dimensionless, `a` has energy units.

## Legendre witness review

For `H0(p)=sqrt(M^2 c^4+c^2 p^2)`, `H0''=M^2c^6/H0^3>0` for `M>0`. With `p_i=M c sqrt(1-r_i^2)/r_i`, each sampled state has `v_i=H0'(p_i)=c sqrt(1-r_i^2)`. The even polynomial `phi=∏(p^2-p_i^2)^2` has both value and first derivative zero at every `±p_i`; hence adding `epsilon phi` preserves the sampled energies and velocities exactly while changing the function off the finite node set. Its dimensions are momentum^16, so `epsilon` has units J/(kg m/s)^16 if SI mass units are used.

The script sets `M=1` implicitly in its `p_i` list (the declared symbol `M` is not used there); this is a valid normalized witness but should be read as a 1 kg mass scale, or changed to include the factor `M`. The markdown's generic `p_i` statement is correct. The strict-convexity estimate is valid on each compact interval. If global strict convexity is desired, choose `epsilon>0` sufficiently small: `phi''` is positive for sufficiently large `|p|` by its positive degree-16 leading term, and on the remaining compact interval the positive baseline Hessian has a positive minimum, so a small positive coefficient preserves it. This gives a proper strictly convex superlinear Hamiltonian and a global Legendre transform. For the stated compact-domain claim, the local Legendre map already follows from the positive Hessian.

## Independent execution

`python experiments/R160/four.py` passes. No algebraic or bound failure found. No measurements or global calibration bound are established; the arm correctly leaves physical interpretation conditional.
