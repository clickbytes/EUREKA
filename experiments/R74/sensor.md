# R74/T02 and T05 · Sampled pressure enclosures and paired sensor records

## Freeze, data generation and source

This evidence uses the R74 plan frozen at `a26c012` and the regular-center `P=wε` prefix at `w=0.05`, `ε_c=1`, `G=c=1`, `R=e^4`. It uses the motion agent's autonomous sampler `experiments/R74/autonomous_check.py` as the shared profile generator; the SIRA pressure and density enclosure expressions are independently implemented here, with no upstream code executed or modified. The prefix has nonzero edge pressure and is not matched to vacuum. TOV mass and pressure integrals refer to the enclosed prefix only.

Sensor widths are declared before the tests: exact-sensor phase first; then pressure and energy-density intervals each have symmetric relative half-width `0.2%` about their synthetic sample values. Locations are exact. These are designed synthetic interval sensors, not measured data. For the interval phase, every kept reading includes the true value by construction. SIRA's `profile_bounds` computes the lower and upper Riemann-Stieltjes sums from monotone pressure readings with r⁴ weights; `density_bounds` assumes density stays between its endpoint readings within each cell. Its pair widening multiplies only the pressure lower mass by `1/(1+2.6 w_max)`. The pinned source comment (`SIRA c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f`, `models.py`) explicitly calls 2.6 fitted/empirical, not a bound.

## Independently reproduced finite-sample expressions

For exact pressure samples `(r_i,P_i)` with `P_i` nonincreasing, the squared pressure route satisfies

`mP_lo²=8π Σ r_i⁴(P_i−P_{i+1})`,
`mP_hi²=8π Σ r_{i+1}⁴(P_i−P_{i+1})`.

For bounded pressure sensors `[P_i^-,P_i^+]`, propagate monotone lower bounds backwards and upper bounds forwards as SIRA does. The low optimizer takes the greatest feasible terminal pressure as a floor and sets the other values to their lowest feasible values above that floor; the high optimizer maximizes each signed coefficient over its interval. The code reproduces the source coefficient form. For exact density sensors, each cell's monotone density enclosure integrates `min(ε_i,ε_{i+1})` and `max(ε_i,ε_{i+1})` over `4π(r_{i+1}³-r_i³)/3`; with interval sensors use the smallest lower endpoint and largest upper endpoint. This is the source's cell-monotonicity assumption and does not assume globally monotone density.

T02 compares the SIRA lower pressure endpoint divided by `1+2.6w_max` with the actual regular TOV mass at finite sample counts. The code reports the exact sample resolution and gap. T05 compares empirical widened pressure and density intervals for overlap, then compares a conditional certified pressure lower endpoint from R74/T03–T04: use `wbar_i=P_i^+/ε_{i+1}^-` (the outer-node lower density bound, since density is nonincreasing), `η<=3wbar_i`, and a conservative compactness cap from cumulative pressure upper bounds `χ_i<=2mN_hi(r_{i+1})/r_i`. Nonincreasing density is an explicit premise supplied by the generating constant-w TOV model; ±0.2% interval sensors alone do not prove global monotonicity near the centre. If `χ_i>=1` the certified cell lower contribution is zero and flagged; otherwise its factor is `Qbar_i=(1+wbar_i)(1+3wbar_i)/(1-χ_i)`, and its lower squared-mass contribution is `8π r_i⁴ ΔP_i^-/Qbar_i`. The center cell has zero lower contribution because `r_0=0`. Upper pressure mass remains the SIRA upper endpoint, since `Q<=1`.

## Recorded numerical outcome

Run `.venv/bin/python experiments/R74/sensor_check.py`. The shared ODE sampler's 64-interval actual mass changes by less than 1e-8 under a factor-two integration refinement. For exact pressure sensors, the guard transition appears between 1024 and 2048 intervals:

| Pressure intervals | Readings | Actual mass | Newtonian P lower | Guard lower | Guard lower − actual |
|---:|---:|---:|---:|---:|---:|
| 32 | 33 | 4.26584140256 | 3.22957042908 | 2.85802692839 | −1.40781447417 |
| 64 | 65 | 4.26584140256 | 3.96741883478 | 3.51099011928 | −0.75485128329 |
| 128 | 129 | 4.26584140256 | 4.39801107205 | 3.89204519650 | −0.37379620606 |
| 256 | 257 | 4.26584140256 | 4.63072087504 | 4.09798307525 | −0.16785832731 |
| 512 | 513 | 4.26584140256 | 4.75170395788 | 4.20504775034 | −0.06079365222 |
| 1024 | 1025 | 4.26584140256 | 4.81338858520 | 4.25963591611 | −0.00620548646 |
| 2048 | 2049 | 4.26584140256 | 4.84453378535 | 4.28719804013 | +0.02135663757 |

For the predeclared ±0.2% pressure and density intervals at 32, 64 and 128 intervals, all records contain the actual prefix mass in the density enclosure. Empirical widened pressure and density intervals overlap at every tested resolution; the conditional certified alternative also overlaps:

| Intervals | w_max | Empirical pressure interval | Density interval | overlap | Certified pressure interval | overlap |
|---:|---:|---:|---:|:---:|---:|:---:|
| 32 | 0.0502004 | [2.851439, 7.387839] | [2.969978, 6.851564] | yes | [2.244548, 7.387839] | yes |
| 64 | 0.0502004 | [3.501376, 6.008707] | [3.506957, 5.337537] | yes | [3.031753, 6.008707] | yes |
| 128 | 0.0502004 | [3.880245, 5.420165] | [3.850371, 4.759697] | yes | [3.473341, 5.420165] | yes |

The exact numerical output is authoritative for the result record. SIRA sample resolution is reported separately from ODE refinement. A finite sensor grid is not promoted to a continuous pressure certificate unless the stated between-sensor monotonicity and supplied density bounds hold.

## Limits

The regular TOV prefix does not satisfy a vacuum surface boundary condition because P(R)>0. Pair overlap is a compatibility check on synthetic same-profile records, not independent evidence that the object is in hydrostatic equilibrium. The certified factor depends on independent energy-density intervals and nonincreasing density, and is distinct from SIRA's empirical 2.6 policy. No empirical model comparison or literature-priority conclusion follows.

Coordinator review: the old certified comparison used the cumulative upper pressure mass at the inner node r_i. A whole-cell upper compactness needs the outer-node cumulative upper mass divided by the inner radius. This index was corrected in the checker and the final values below supersede the earlier certified-column values. The finite-resolution empirical guard discrepancy is independent of that correction.

Final rerun with corrected whole-cell compactness index:
32 intervals certified [2.01972126030,7.38783915800];
64 [2.93141783559,6.00870700266];
128 [3.42570568429,5.42016543678].
At 1024 exact intervals density [4.21097305664,4.32190308964]
overlaps empirical pressure; overlap also occurs at 2048 exact
intervals density [4.23825979039,4.29372133948], even though the
empirical lower pressure endpoint misses the integrated TOV mass.
All final controls passed.
