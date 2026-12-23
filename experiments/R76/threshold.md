# R76 · T02 exact convex collapse threshold for C-0003 sphere

**Status:** exact variational result for the source's uniform-sphere toy energy, not GR and not a realistic stellar-structure model. Inputs follow pinned mass-confusion `analysis/scales.py` (CODATA 2022 constants as hard-coded there), including its charge-1 Coulomb coefficient.

## Reduction to one dimensionless radius variable

For electron number `N=M/(mu_e m_p)`, uniform density `n=3N/(4πR³)`, define `x=p_F/(m_e c)=ħ(9πN/4)^(1/3)/(m_e c R)`. Let

`alpha_A=ħ(9π/4)^(1/3)/(m_e c)` and `A_N=alpha_A N^(1/3)`, so `R=A_N/x`.

The source's total kinetic energy is `N m_e c² F(x)`, where

`F(x)=3/x³ integral_0^x t²(sqrt(1+t²)-1)dt`
`=3/(8x³)[x(2x²+1)sqrt(1+x²)-asinh(x)]-1`.

Dividing the source terms by N and substituting `R=A_N/x` gives `C/N = x (0.9 αħc/alpha_A)` and `W/N = x (0.6 G mu_e²m_p² N^(2/3)/alpha_A)`, where `alpha_A=ħ(9π/4)^(1/3)/(m_ec)` and `A_N=alpha_A N^(1/3)`. Hence energy per electron for the continuous relativistic kinetic law is

`E/N = m_e c² F(x) - B(N)x`,
`B(N)=[0.9 αħc + 0.6G mu_e²m_p² N^(2/3)]/alpha_A`.

No electron rest energy is included in E, consistent with `e_kin` in `scales.py`.

The integral form `F(x)=3 integral_0^1 u²(sqrt(1+x²u²)-1)du` gives

`F''(x)=3 integral_0^1 u⁴/[1+x²u²]^(3/2) du >0` for finite x>=0.

Also `F(0)=F'(0)=0`, `F(x)=3x²/10+O(x⁴)` at low x, and `F(x)=3x/4-1+o(1)`, `F'(x)->3/4` at high x. Thus the energy is strictly convex in x. Its derivative is `m_e c²F'(x)-B(N)`, strictly increasing from `-B(N)` to `3m_ec²/4-B(N)`.

## Exact finite-radius existence and threshold

A unique finite-radius stationary point, necessarily the global minimum, exists iff `0<B(N)<3m_ec²/4`. At equality, derivative is negative at every finite x and approaches zero from below: there is no finite stationary point; the infimum is approached only as R→0 (x→∞). Above equality, E/N→−∞ as x→∞, the source model collapses without a minimum. This distinguishes the marginal endpoint from strict runaway collapse.

Since B(N) increases monotonically with N, the critical number solves `B(Ncrit)=3m_ec²/4`. Writing `A_N=α_A N^(1/3)` with `α_A=ħ(9π/4)^(1/3)/(m_ec)`,

`Ncrit = [( (3/4)m_ec² α_A - 0.9 αħc )/(0.6G mu_e²m_p²)]^(3/2)`,
`Mcrit=mu_e m_p Ncrit`.

A positive numerator is required; if it were nonpositive, even the N→0 Coulomb slope would meet/exceed the high-x kinetic slope, and there would be no finite-radius minimum at any mass. With the pinned constants it is positive. Numerical values (50-digit evaluation): `Mcrit=6.83688604274662 M_sun` for `mu_e=1`, and `1.70922151068666 M_sun` for `mu_e=2`, using source `M_sun=1.989e30 kg`.

## Comparison with source grid and rounded rows

The source scans 300 logarithmic masses `10^(10+21.5i/299) kg` and labels the last mass with an interior radius minimum as “last stable.” The exact thresholds fall between grid points:

- `mu_e=1`: last stable grid mass `5.887448074 M_sun`, next `6.947578208 M_sun`; saved row rounds to `5.887`.
- `mu_e=2`: last stable grid mass `1.565583565 M_sun`, next `1.847492177 M_sun`; saved row rounds to `1.566`, and C-0003 rounds this to about `1.57`.

The grid result is a lower grid sample, not the analytic threshold. **R205/F04 correction.** The previous 9.16% comparison at 838088e used an inaccurate percentage. Relative to the saved mass 1.566, the threshold is about 9.15% higher. Relative to the grid value 1.56558356528 from the R76 log, it is about 9.17% higher. The denominator in each case is the quoted grid mass. The source evaluates a quadratic approximation below x = 0.001. The [R205 proof](../R205/F04.md) explains why that switch leaves the minimizer and threshold unchanged for the given constants. For the last stable grid point, the unique stationary root remains finite: the check solves it and compares its radius with the source search interval. The next grid point has B>3m_ec²/4 and has no finite stationary root, independent of the source's finite log-radius search. The source's maximum-radius and radius-at-fixed-mass rows are different observables and are not recomputed here.

## Limits and scope

This argument concerns the exact relativistic ideal Fermi-gas mean plus the source's Newtonian uniform-sphere terms `-C-W`. The Coulomb coefficient is the source's charge-1 prescription even for `mu_e=2`; changing composition/ionic charge changes the threshold. No GR/TOV correction, nonuniform density, nuclear interactions, finite temperature, rotation, or observed-star calibration enters. The source itself calls the model crude and explains its excess over the observed white-dwarf limit partly through uniform density and Coulomb assumptions. This derivation narrows the interpretation of its grid collapse row; it does not claim a new stellar limit.

## Verification

A first draft incorrectly divided both per-electron attraction coefficients by `A_N` without tracking the additional `N^(1/3)` in `A_N`; this was corrected to the displayed `alpha_A` form above. An initial asymptotic sign assertion was also reversed and corrected. The final check records the analytic threshold residual rather than requiring floating equality.

`threshold_check.py` uses 50-digit quadrature for F and F', checks strict convexity through the positive integral representation, evaluates both analytic thresholds with the exact source constants, verifies stationary-root existence below and absence at/above threshold, and reconstructs the neighboring source mass-grid rows. Tolerance for normalized numerical checks is 1e-8.
