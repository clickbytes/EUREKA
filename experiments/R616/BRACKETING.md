# R616b · Sampling force on both sides of each clock reading

**E-572, follow-up · 31 December 2026.** [Protocol](EXTENSION.md) · [First result and definitions](NOTES.md) · [Exact tests](bracket.py) · [Replay](RUN-001.md)

At one tenth of a gate spacing, replacing a delayed force sample by the mean of equally early and late samples reduces the **worst timing term** by a factor of $39/4=9.75$ in this model. This ratio says nothing about total measurement precision. It costs a second calibrated record at every gate and the result arrives later.

## 1. Sharp delay law including overlapping windows

Keep the R616 proper-time coordinate in seconds, point gates $t_i=(-a,0,a)$, $a>0$, weights $c_i=(1,-2,1)$, constant nonzero $h$, gains $k,d$ and affine biases. Suppose each force reading in the residual is replaced by $[\eta(t_i-b)+\eta(t_i+b)]/2$, $b\ge0$. This requires a calibrated schedule or equivalent archived data. For $|\beta''|\le M$ almost everywhere and $\beta'$ absolutely continuous, let $P_a(x)=(a-|x|)_+$. The kernel for the source error, before multiplying by $kdh$, is

$$
K_{a,b}(x)=P_a(x)-\frac{P_a(x-b)+P_a(x+b)}{2}.
$$

In fact $K_{a,b}=K_{b,a}$ since $P_a=D_a f$ for $f(x)=(x)_+$, $K_{a,b}=-D_b D_a f/2$ and the two second differences commute. Write $m=\min(a,b)$, $L=\max(a,b)$. The exact timing envelope is $|kdh|M J_2$ with

$$
J_2=\int |K_{a,b}(x)|\,dx
=2m^2-\frac{2}{3}(2m-L)_+^2 .
$$

To see this, compare $P_m$ of area $m^2$ with its two half-height copies shifted by $\pm L$, of total area $m^2$. If $L\ge2m$ their interiors do not intersect. Otherwise on the positive half-line the overlap runs from $L-m$ to $m$. The central and right graphs cross at $(L+m)/3$. Their minimum over that interval is a triangle of height $(2m-L)/3$ and base $2m-L$. Subtract twice that area on each half-line. The extremal curvature can be taken as $+M$ inside $|x|<(a+b)/3$ and $-M$ outside for overlapping interiors. In the disjoint case change sign at $m$. Both choices align the curvature with the signed kernel wherever it is nonzero. When $b=0$ the difference vanishes identically.

| $b/a$ | One delayed sample, $J/a^2$ | Two bracketing samples, $J_2/a^2$ |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1/10 | 39/200 | 1/50 |
| 1/2 | 7/8 | 1/2 |
| 1 | 3/2 | 4/3 |
| 2 | 2 | 2 |

For $0<b\le a/2$ the budget changes from $2ab-b^2/2$ to $2b^2$. The improvement disappears for $b\ge2a$. Times are in seconds, both kernel areas in seconds squared. No common affine part contributes.

## 2. Known offsets that differ at every gate

At clock time $t_i$ let actual force times be $t_i-r_i$ and $t_i+s_i$ with known $r_i,s_i\ge0$. Use

$$
\widehat\eta_i=\frac{s_i\eta(t_i-r_i)+r_i\eta(t_i+s_i)}{r_i+s_i}.
$$

If either offset is zero, use the coincident sample. If both are zero, any normalized combination at that same time reproduces the signal. The weighted time equals $t_i$, so all affine terms are reproduced within each gate. For a unit point evaluation minus this interpolation, the kernel is a negative triangle with base $r_i+s_i$ and depth $r_i s_i/(r_i+s_i)$. Thus

$$
|T|\le |kdh|\frac{M}{2}\sum_i|c_i|r_i s_i.
$$

This is [R377 F04](../R377/NOTES.md) applied before combining gates. It is sharp if adjacent windows have disjoint interiors, since then the three curvature signs can be chosen independently. Overlap can reduce the exact bound. At $a=1$ s, the pairs $(1/5,1/4),(1/3,1/5),(0,1/7)$ s give $11/120$ s² by both the signed kernel and a direct extremal history. A lone off-centre sample cannot interpolate an arbitrary affine function by itself.

## 3. Unknown or erroneous time tags

For each clock gate take an arbitrary normalized linear combination of force observations, using weights $p_{ij}$ at actual times $u_{ij}$. Write $e_i=\sum_jp_{ij}u_{ij}-t_i$ and $S=\sum_i c_i e_i$. The source mismatch measure is $\mu=\sum_i c_i[\delta_{t_i}-\sum_j p_{ij}\delta_{u_{ij}}]$, where $\delta_t$ denotes a point mass. Its zeroth moment vanishes and its first moment is $-S$. With force bias $C+Dt$ the exact first-order residual is

$$
T=-kh D S+kdh\int\beta\,d\mu.
$$

For nonzero $kdh$, $S=0$ is necessary and sufficient for a uniform curvature-only bound with free affine drift. This does **not** make the quadratic small-delay benefit automatic. For a force train stretched from spacing $a$ to $a+\epsilon>0$, the offsets $(-\epsilon,0,\epsilon)$ give $S=0$. The kernel is now the difference of two concentric nested triangles. Its area in absolute value is $|2a\epsilon+\epsilon^2|$, attained by $\beta(t)=Mt^2/2$ up to the factor $M$. A small time-scale error reintroduces a leading linear term.

When $S\ne0$, one needs extra information. At the left endpoint $l$ of the actual time span suppose $|\beta'(l)|\le V$ and $|D|\le D_0$. With $K(s)=\int(t-s)_+d\mu(t)$ and $r$ the right endpoint, integration from $l$ gives the conservative bound

$$
|T|\le |kh|\left[(D_0+|d|V)|S|+|d|M\int_l^r|K(s)|\,ds\right].
$$

The first term needs a time calibration in seconds and slope bounds in inverse seconds. For uncertain actual tags, maximize over their full allowed joint set. If $d=0$ but $khDS\ne0$, the source is dark and an instrument term still leaks. Independent clock timing errors would need another drift term and a new measure.

## 4. Exposure width matters

Suppose all samples are **linear averages** of the reader with exactly the same translated rectangular exposure of half-width $w$ seconds. Include all exposed times in the curvature prior. Positive normalized averaging convolves the point kernel with a probability density, so its absolute integral cannot increase. For a one-sided delay $b\ge0$ put $R=P_a*\rho_w$, with $\rho_w$ uniform on $[-w,w]$ or a point mass for $w=0$. The average of the even triangle is even and nonincreasing for positive arguments. For $w>0$ its derivative is $[P_a(x+w)-P_a(x-w)]/(2w)\le0$ there. Hence the sharp area is

$$
\int |R(x)-R(x-b)|\,dx=2\int_{-b/2}^{b/2}R(x)\,dx .
$$

For $a=1$ s and $b=1/2$ s, half-widths $0,1/4,1$ s give $7/8,5/6,95/192$ s² respectively. The tests integrate the truncated powers and also substitute the extremal history directly into each rectangular average.

For symmetric bracketing with $b+w\le a/2$, the three triangles of width $2b$ centred at the clock gates still have disjoint interiors after widening. Their separate signed areas are preserved. The sharp value remains $2b^2$. Larger widths can mix opposite signs. Different response profiles between gates or channels require the measured signed kernel. A logarithm of an averaged positive ratio generally differs from an average of its log, as in [R382](../R382/NOTES.md).

## 5. When the cure is expensive

A centred interpolation waits for the later observation and generally requires two exposures. Positive weights sum to one, so a common per-sample deterministic error bound remains valid per interpolated gate. Splitting a fixed exposure budget may worsen the underlying per-sample errors. The model supplies no measured precision gain.

If only later times $t+1$ s and $t+1.1$ s are available, the unique affine extrapolation weights are $11,-10$. Oppositely signed raw errors of magnitude $E$ then give $21E$ at that gate, even though a line is reproduced exactly. The penalty diverges when two same-side samples nearly coincide at fixed offset. The charge-matched scalar of R616 still reproduces every such linear reduction. The next practical requirement is a calibrated, common time base and the raw impulse responses of both instruments. None of these control values is an experimental measurement.
