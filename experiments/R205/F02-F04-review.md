# R205 · Independent review of F02 and F04

## E-014 · Pressure intervals and a historical calculation

Compared [R74 enclosure](../R74/enclosure.md), [sensor formulas](../R74/sensor_check.py), [stored records](../R74/results.txt) and [P027](../../papers/P027/paper.pdf).

For nonnegative intervals the propagated lower and upper node sequences are both nonincreasing. If ordered pointwise, each sequence itself satisfies all intervals. This proves monotone node feasibility only. The TOV identity requires a compatible static solution. In normalized units, $\chi=2m/r$ on a cell with $r_i>0$ is bounded above by twice the cumulative upper mass at the outer node divided by $r_i$. If density is nonincreasing and positive, its outer-node lower bound applies throughout the cell. Along with the inner pressure upper bound this gives a valid local ratio cap. If any needed bound fails, zero remains a valid lower contribution. The central cell has zero lower radial weight. A failed compactness estimate cannot establish a horizon.

For the upper squared mass sum the coefficients of interior readings are $r_{i+1}^4-r_i^4>0$. The terminal coefficient is negative, so taking the propagated upper sequence with only the final value replaced by its lower limit maximizes the sum. This assignment remains monotone. Independent maximal drops give a valid but potentially larger sum, as the exact 51 versus 49 witness shows. The original sensor code uses the looser positive drop bound in its compactness calculation and the collected coefficients for the reported mass upper endpoint.

The stored zero-error control has 2049 nodes over 2048 intervals. The quoted mass falls below the empirical lower endpoint while the density upper endpoint exceeds that same lower endpoint. This verifies the arithmetic of the overlap claim. The 128-interval figures round outwards from logged decimals. The ODE integration and its error were not independently reproduced. Conditional inequalities for an admissible profile do not certify a numerical trajectory.

## E-016 · Variational threshold

Compared [R76](../R76/threshold.md), [P029](../../papers/P029/paper.pdf) and mass-confusion at 81f9c6d, source analysis/scales.py lines 72–117. $x=A_0 N^{1/3}/R$ is a bijection of positive radii onto positive $x$. Both attractive energies enter with minus signs. Dividing by $N$ leaves a slope in joules, with $A_0$ in metres. Convexity holds in $x$ for the analytical integral. It is not necessary to assume convexity in radius.

The derivative integrand of $F$ is strictly less than $3t^3$ for $t>0$ and increases to it. Its limiting integral is $3/4$. The corresponding square-root difference satisfies $0<\sqrt{1+x^2t^2}-xt\le1$ and tends to zero for $t>0$. Dominated convergence therefore gives $F-3x/4\to-1$. At critical slope there is a finite unattained infimum, whereas a larger slope drives the energy to minus infinity. The source quadratic approximation below $10^{-3}$ has derivative at most $3/5000$, less than even the dimensionless Coulomb slope. The analytical integral is strictly below this quadratic for positive $x$ by $\sqrt{1+s}<1+s/2$. Switching onto the analytical branch therefore steps down in exact arithmetic and cannot create an earlier minimum.

The ratio of critical masses is exactly four between $\mu_e=1$ and 2. Percent differences using 1.566 and 1.56558356528 as denominators round respectively to 9.15% and 9.17%. The exact mass-grid brackets concern the continuous threshold. They do not prove the finite radius search's classifications or an observational stellar limit.

## Decision and replay

**Conditional pass** for the [F02 analytical enclosure](F02.md) and [F04 variational threshold](F04.md), with the revised scope and rounding. The first F04 trial's rejected decimal bracket is documented in its note. Both exact scripts passed on independent replay. No upstream scripts or historical ODE integrations were run.

~~~sh
.venv/bin/python -B experiments/R205/F02.py
.venv/bin/python -B experiments/R205/F04.py
~~~
