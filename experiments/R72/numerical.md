# R72/T02 · Regular-center constant-w TOV test of SIRA's 2.6 guard

## Scope and input

This is the R72/T02 development control for `w=0.01, 0.05, 0.10`, using the actual regular-center TOV equations in normalized `G=c=1` units and the linear equation of state `P=w ε`. Central energy density is set to `ε_c=1`; the overall density scale only fixes the radius and mass units. The integration stops at a finite prefix `r=e^4`, where pressure is still strictly positive. It is not a complete star with vacuum boundary. Its outer boundary may be supported by an exterior medium; no claim about that matching is made. The measured prefix pressure and mass refer only to the region `0<=r<=R`.

SIRA's pinned `models.py` (SHA `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f`) labels `PAIR_K_MAX=2.6` as fitted empirical guard, not a bound. Its pair widening lowers the Newtonian pressure-route mass endpoint by `1/(1+2.6w_max)`. Here `w=P/ε` is constant and thus exactly known across the prefix, so no pressure-only estimate of w is involved. The test compares the exact TOV mass to the purported corrected lower endpoint, not merely to a fit coefficient.

## Equations and regular center

With `m` in geometrized length units,

`dm/dr=4πr²ε`,

`dP/dr=-(ε+P)(m+4πr³P)/[r(r-2m)]`, `ε=P/w`.

The Newtonian pressure inversion accumulator is `m_N²(R)=8π∫_0^R r⁴(-dP)`. Independently, the exact R70/T05 identity is `m²(R)=8π∫_0^R r⁴(-dP)Q`, where `Q=[ε/(ε+P)][m/(m+4πr³P)][1-2m/r]`. Both accumulators are integrated alongside the TOV system. In log radius `z=ln r`, the ODE uses `dm/dz=4πr³ε`; initialize at `r0=exp(-8)` with regular series `m=4πε_c r0³/3+O(r0⁵)` and `P=P_c-2π(ε_c+P_c)(ε_c/3+P_c)r0²+O(r0⁴)`. The code uses the displayed leading regular terms; decreasing r0 is an available further convergence check.

## Result

The refined RK4 runs at `z_R=4` retain `P(R)>0` and `2m(R)/R<1` for all three w values. Numerical outputs are:

| w | P(R) | 2m/R | m | m_N | m_N/m | 1+2.6w | excess | identity residual | refinement |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | 4.99863428402e-9 | 0.038241800635 | 1.0439657843 | 1.07520387735 | 1.02992252573 | 1.026 | 0.003922525729 | 8.54e-14 | 3.29e-14 |
| 0.05 | 1.02665252457e-7 | 0.156263221372 | 4.26584140257 | 4.87588269070 | 1.14300608733 | 1.130 | 0.013006087326 | 8.36e-14 | 4.66e-15 |
| 0.10 | 3.30806438998e-7 | 0.251948284789 | 6.87795512675 | 8.74717236052 | 1.27176932669 | 1.260 | 0.011769326685 | 8.62e-14 | 1.87e-14 |

All rows have positive edge pressure, and maximum prefix compactness is below 1. Since `m_N/(1+2.6w)>m` in each row, the widened lower mass endpoint is too high and does not contain the TOV mass.

The singular T01 ratio tends to `sqrt(1+6w+w²)` and exceeds `1+2.6w` for `0<w<5/36`. At the three tested values the singular limiting ratios are approximately 1.029611, 1.141052, and 1.268858; the regular finite-prefix ratios are slightly larger (by 0.000312, 0.001954, and 0.002911 respectively). The regular numerical solution independently tests whether the discrepancy survives a regular center. The finite-prefix experiment shows it does. Because the prefix has nonzero edge pressure, it tests the integral identity on an interior segment. It does not assert SIRA's full-star matching assumptions are met or that a real equation of state has constant w.

## Reproduction and limits

Run `.venv/bin/python experiments/R72/numerical_check.py`. It reports actual endpoint values, `m_N/m`, guard divisor, horizon margin, accumulator residual, refinement change, and pass/fail for the guard. Refinement is checked by halving the log-radius step. The acceptance tolerance is `1e-8` for the normalized identity residual and `1e-5` for the ratio refinement difference. The finite differences from the guard are larger than the refinement error by at least 0.0039 versus a refinement difference below 4e-14. The numerical result tests a conditional mathematical counterexample; it is not data or an empirical statement about SIRA's polytrope corpus.

Coordinator tightened the refinement assertion from the initial
1e-5 to the frozen 1e-8 tolerance. Actual differences were already
well below 1e-8. Independent center-radius convergence follows in R74.
