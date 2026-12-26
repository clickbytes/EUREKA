# Independent review · R515

Scope: `NOTES.md`, checked against R513's offset and affine minimax results and by direct gate / nuisance algebra. No simulation was used.

## Mandatory corrections

1. **Correct the nuisance cancellation condition in M4.** With the stated model `x1 = a1 h1 S + b1 N1 + e1`, `x2 = a2 h2 S + b2 N2 + e2` and statistic `P=b2*x1-b1*x2`, its nuisance term is

   `b1*b2*(N1-N2)`,

   not a term that vanishes iff `b2*N1=b1*N2`. For nonzero `b1,b2`, cancellation is iff `N1=N2`; if either coefficient is zero, the product makes the cancellation branch degenerate and the signal coefficient must be checked separately. For a common constant nuisance and equal `b1=b2`, equal normalized gates give `N1=N2`, so the claimed cancellation holds; unequal centered rectangles need not cancel a time-varying common nuisance. The displayed quadratic counterexample is correct for `b1=b2=1` and gives the stated residual. Update the iff statement and checker to match the actual projection algebra.

## Confirmed derivations

- Averaging the log harmonic gives complex transfer `G(2 omega)`; a centered rectangle gives signed `sinc(omega delta)`. Its zeros at nonzero `omega delta=n pi`, continuous zero-width limit, and small-width expansion are correct. A negative sinc is only a phase shift of pi; threshold magnitudes use its absolute value.
- Replacing `U` by `V=U|sinc(omega delta)|` preserves R513's exact worst-phase thresholds for identical known gates. The three-reading constant-offset and four-reading independent-affine-trend expressions, their aliases, equality overlap, and small-spacing leading orders agree with R513. The fixed-spacing small-gate multiplier is `1-(omega delta)^2/6+O((omega delta)^4)`.
- The `kappa*t^2` mismatch witness has centered-rectangle averages `kappa*delta_j^2/12`; it demonstrates that a common source does not imply equal channel averages under unequal gates. Applying the same normalized kernel to both channels is a valid remedy for any integrable common nuisance.

## Optional clarification

Write the nuisance part of the projected statistic explicitly before stating its cancellation condition. Also distinguish equal gate averages from equal gate widths: equal widths are sufficient for matched centered rectangular gates, while the actual algebraic condition is equality of the nuisance averages (when both `b_j` are nonzero).
