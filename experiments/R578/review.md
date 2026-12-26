# R578 · Independent aperture and timing audit

E-535, local BW1–BW5 files supplied after EUREKA 6000246, [R570 BO2–BO5](../R570/NOTES.md), [R573 BR1–BR5](../R573/NOTES.md) and STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Conditional mathematical pass. No mandatory correction found.

## What produces the false signs?

For either sign of nonzero $\kappa$, the map $\kappa\ln\langle e^{Y/\kappa}\rangle$ is increasing and translation equivariant. On a line the shift from the true centroid is $\kappa\ln M(s/\kappa)$. The sign is that of $\kappa$ by Jensen, and equality of the shifts over an open range of slopes fixes the compactly supported displacement measures by their moments. One slope only fixes one moment-generating value. A line with a free intercept absorbs any shift common across all rows.

The uniform moment at twice the half-width divided by that at the original half-width is $\cosh(sh/\kappa)$. At $|s|h/|\kappa|=\ln2$ the factor is $5/4$. The wide rows give the positive residual for positive calibration, and the narrow rows do so for negative calibration after subtracting the **midpoint of the two offsets**. The resulting apparent margin is $|\kappa|\ln(5/4)/2$. The supports stay disjoint under the stated spacing. The same dark affine input has zero residual under comparison to its true gate images. A centroid-only analysis can therefore make a false exclusion. This example already occurs at the allowed dark boundary.

## Uncertainty accounting

The convex chord bound at centered displacements gives $1\le M(z)\le\cosh(zh)$ and hence a shape correction of magnitude at most $s^2 h^2/(2|\kappa|)$. The factor of two improvement uses a free shared comparator intercept and a known common sign. A bound on the relative density alone controls the ratio of positive line integrals between $1-\rho$ and $1+\rho$, including arbitrarily large tilt. A time coupling controls the same image difference by $|s|\tau$. These are alternative descriptions of a mismatch when applied to the same fault.

The margin for a predicted pair exceeds $4E$ and two level allowances plus one combined image allowance cost $3E$. A comparison with actual reported rows charges only the rival and the comparator uncertainty relevant to those rows. This assumes calibrated levels, matched acquisition order for each hypothesis and its comparator, one proper origin and actual supports inside the proven windows. The calibration $\kappa$ in the exponent and the signal coefficient k play different roles. Knowing the centroid is sufficient for the arithmetic image alone. No slope-independent bound on independent translations follows from a trial tangent with uncontrolled baseline drift.

## Units and replay

The proper-time derivative of the BO2 line is $-2Ab/t_c$. The derivative of the fractional tangent adds a divisor $1+A(b-Cd^4)$. Applying the gain and then adding the baseline drift gives BW4. With zero drift and unit gain, the translation in seconds reduces to $31557600\,t_c d^4/(200b)$ when $t_c$ is in Julian years. Independent evaluation at 70 decimal working digits gives $8.8109500120\times10^{-8}$ and $2.2556032030\times10^{-5}$ seconds. Both displayed downward budgets fit. The clock level is dimensionless, its slope is inverse time and the cost is a proper duration. The pair is retuned for each span. These figures price the comparator alone, with no inference about achieved synchronization, instrument performance or timing outside the support model.

From the repository root, `.venv/bin/python -B experiments/R578/check.py` exited 0 with all seven printed lines matching [results.txt](results.txt). The run preserves the failed unexpanded BW5 control in [the log](RUN-001.md). The rational enclosures support BW4. The compact moment and order arguments are analytical.
