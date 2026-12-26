# R548 · What is lost by exponentiating a time-averaged log clock?

E-505 · 2026-12-26 · execution of the frozen [plan](PLAN.md) at `4abb883`. Conditional transfer calculation prompted by STO `theory.md` notation; it assigns no unique finite averaging convention to that text.

## AS1 · Log average and fractional response

Let $Y(t)$ be a calibrated dimensionless log clock ratio and let $k\ne0$ be a fixed dimensionless response calibration. Define the positive scale ratio relative to a fixed reference by $s(t)=\exp(Y(t)/k)$. For a proper-time exposure $w(t)\ge0$, $\int w(t)dt=1$, compare
$$\langle s\rangle_w=\int w(t)e^{Y(t)/k}dt,\qquad s_{\log}=\exp\!\left(\frac{\langle Y\rangle_w}{k}\right),\quad \langle Y\rangle_w=\int wYdt.$$
Because $y\mapsto e^{y/k}$ is strictly convex for either sign of nonzero $k$, Jensen gives $\langle s\rangle_w-s_{\log}\ge0$. Equality holds exactly when $Y$ is constant almost everywhere under the exposure measure. The gate has units time$^{-1}$; all log and scale ratios and the gap are dimensionless. A known reference scale $s_*$ multiplies both terms and the gap by $s_*$. An unknown additive log offset also multiplies the absolute gap by its exponential, so an absolute gap needs a fixed calibration zero.

## AS2 · Sharp range-and-mean enclosure

Suppose $Y\in[y_-,y_+]$ under the gate, with $y_-<y_+$, and write $\mu=\langle Y\rangle_w$. Convexity puts the graph below the endpoint chord. Thus
$$e^{\mu/k}\le\langle e^{Y/k}\rangle_w\le \frac{y_+-\mu}{y_+-y_-}e^{y_-/k}+\frac{\mu-y_-}{y_+-y_-}e^{y_+/k}.$$
Both endpoints are sharp: a constant record at $\mu$ attains the lower bound, while a two-point exposure on $y_-,y_+$ with weights matching $\mu$ attains the upper bound. If exposures must have integrable time densities and $Y(t)$ is continuous, the two-point upper extremum may not be attained; it is the sharp supremum approached by gates concentrated near endpoint times. For $y_-=y_+$ the gap is identically zero. The gap is nonnegative, so its absolute value is the same gap.

## AS3 · Maximum gap when the mean is unknown

For fixed endpoints define $A=e^{y_-/k}$, $q=(y_+-y_-)/k$, and $p=(\mu-y_-)/(y_+-y_-)\in[0,1]$. The sharp upper gap at mean fraction $p$ is
$$G(p)=A\left[(1-p)+pe^q-e^{qp}\right].$$
When $q\ne0$, $G''(p)=-Aq^2e^{qp}<0$. Its unique maximum is at
$$p_* =\frac{\ln((e^q-1)/q)}{q}\in(0,1),\qquad G_{\max}=A\left[(1-p_*)+p_*e^q-e^{qp_*}\right].$$
The ratio inside the logarithm is positive for either sign of $q$. For $q=0$, the interval collapses and $G_{\max}=0$. This optimizes over the unknown mean while holding the endpoint log values fixed. If only the range width is known but the additive log zero is unbounded, the absolute gap has no finite uniform bound: shifting $Y$ by $c$ multiplies it by $e^{c/k}$. A relative gap, divided by $e^{\mu/k}$, is offset-invariant.

## AS4 · Same mean does not fix the fractional average

On a gate $t\in[0,T]$ with $w=1/T$, compare a constant log $Y_1(t)=k\mu$ with the continuous record $Y_2(t)=k[\mu+a(2t/T-1)]$, where $a\ne0$ is dimensionless. Both have mean $k\mu$, hence the same exponentiated mean $e^\mu$, but
$$\langle e^{Y_1/k}\rangle_w=e^\mu,\qquad \langle e^{Y_2/k}\rangle_w=e^\mu\frac{\sinh a}{a}>e^\mu.$$
Thus a time-averaged log does not identify the mean fractional response, even for a smooth same-mean family. With a fixed calibration zero and specified log endpoints, AS2–AS3 give a sharp absolute bound. If instead $L=Y/k$ is Lipschitz with constant $B$ (time$^{-1}$) on an exposure interval of duration at most $T$, its range is at most $BT$. For an offset-invariant control, Hoeffding's inequality gives $\langle e^{L-\langle L\rangle}\rangle-1\le e^{(BT)^2/8}-1$. An absolute ceiling still needs a bound on the log baseline. To verify the last inequality, set $F(r)=\ln\langle\exp(r(L-\langle L\rangle))\rangle$. Then $F(0)=F'(0)=0$ and $F''(r)$ is the variance of L under positive weights proportional to $w e^{rL}$. Its value is at most $(BT)^2/4$ by bounding the second moment around the range midpoint. Integrating twice up to $r=1$ gives the result. Without an independent range or regularity restriction the time average alone gives no such small-gap conclusion.

## AS5 · One-percent scale range and first-order limit

For a fixed calibration with $L=Y/k=\ln s$ and fractional scale $s-1\in[0,0.01]$, the endpoint logs are $0$ and $q=\ln(1.01)$. Here $A=1$,
$$p_*=\frac{\ln(0.01/\ln(1.01))}{\ln(1.01)}\approx0.5004145968,$$
and the sharp maximum absolute gap between the gate-mean scale and the scale formed from the mean log is
$$G_{\max}= (1-p_*)+1.01p_*-e^{q p_*}\approx1.2437896463\times10^{-5}.$$
The corresponding relative gap is about $1.2376118492\times10^{-5}$. This is an exact convexity bound on a one-percent range, not a measured correction. The calibration factor $k$ enters through $L=Y/k$; if $k=0$ the scale cannot be reconstructed, and if $k$ or the additive zero is uncertain the stated numerical range is not calibrated. At first order in small $L$, both responses are $1+\langle L\rangle+O(L^2)$ and agree; the difference starts at second order (locally $\tfrac12\operatorname{Var}(L)$). The bound applies only to normalized nonnegative exposures contained within the stated scale range and common proper-time convention.

## Scope

Exponentiating the mean log and averaging the positive scale ratio are distinct operations. The exact inequality does not identify which convention the STO text intends, nor does it validate a clock model. Nonnegative normalized exposure and calibrated log zero are required for the stated absolute bound; signed gates, unnormalized weights, changing response, or averaging across unmatched clocks require separate treatment. Reproduce with `.venv/bin/python -B experiments/R548/check.py`.
