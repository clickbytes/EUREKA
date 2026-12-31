# R616 · How far can timing alone move the clock and free-fall test?

**E-572 · 31 December 2026 · Conditional analytical result.** [Frozen plan](PLAN.md) · [Run record](RUN-001.md) · [Exact controls](check.py) · [Prior transfer R591](../R591/P188.md) · [Follow-up using two force samples](BRACKETING.md)

A delayed acceleration record can mimic disagreement with the clock even if both obey precisely the same field law. A single bound on the field's curvature gives a sharp timing budget when the entire acceleration sequence slips together. If just one gate slips, that budget can become unbounded. Both statements concern the signed comparison below, under specified calibration assumptions. Neither tests new data.

## 1. What the two instruments compare

Take the small-signal model of [R591, L1–L6](../R591/P188.md). In one laboratory proper-time coordinate in seconds let $Z=\ln(v_H/\Lambda_{\rm QCD})$, $U=\Phi/c^2$, and $\beta(t)=\partial Z/\partial U$ be effectively uniform along both spatial paths. The potential difference $h=U_2-U_1$ is constant over the collection interval. After ordinary metric, propagation and acceleration corrections, use

$$
y(t)=A+Bt+k h\beta(t),\qquad
\eta(t)=C+Dt+d\beta(t).
$$

Here $y$ is a log contrast of positive clock ratios, $\eta$ is the signed differential acceleration divided by a common nonzero background acceleration, $k$ is a signed transition gain and $d$ the signed difference of material sensitivities in the inward convention of R591. All are dimensionless. $B,D$ have units $\mathrm{s}^{-1}$ and represent affine instrument drifts in their own actual time tags. The two impulse responses, gains and geometry must be established independently. Any spatial variation of the slope, transmission delay beyond the stated shift or higher-order term requires its own bound. No gravitational clock term is subtracted twice.

Choose $a>0$, $D_a f(t)=f(t-a)-2f(t)+f(t+a)$. This uses the three nonzero weights of a five-level comparison in R591, with explicit unnormalised weights $(1,-2,1)$. Compare the clock sequence centred at zero with the entire force sequence delayed by $\delta$. Then

$$
T=d D_a y(0)-kh D_a\eta(\delta)
=kdh\big[D_a\beta(0)-D_a\beta(\delta)\big].
$$

Both affine drifts drop out. A constant $h$ and the second difference deliberately suppress constant and linearly evolving physical slopes too. This design cannot measure a static slope. We ask how large a false discrepancy the timing difference alone can produce.

## 2. A sharp bound for any finite signed mismatch

Write the bracket as $L\beta=\sum_i q_i\beta(t_i)$. Allow any absolutely continuous $\beta'$ with $|\beta''|\le M$ almost everywhere on the whole closed span $[l,r]$, including gaps. $M$ is an independent prior in $\mathrm{s}^{-2}$. Leave the affine part of $\beta$ free.

* A finite uniform bound requires $\sum_i q_i=0$ and $\sum_i q_i t_i=0$. Otherwise arbitrary constants or linear functions already make $L$ unbounded, even for $M=0$.
* When both vanish, integrate twice from $l$. The affine terms disappear and the remainder is

$$
L\beta=\int_l^r K(s)\beta''(s)\,ds,\qquad
K(s)=\sum_i q_i(t_i-s)_+,\qquad (x)_+=\max(x,0).
$$

Therefore $\sup |L\beta|=M\int_l^r |K(s)|\,ds$. The inequality is attained by integrating $\beta''=M\,\mathrm{sign}(K)$ twice, and with the opposite sign. Scaling these histories fills the whole interval. $K$ has units of seconds. The integral has units of seconds squared. This is the second-order Peano kernel construction. The proof here admits an almost-everywhere bound, including a jump of curvature.

A missed outer force gate of weight 1 costs the zeroth moment. Moving only that gate by $\epsilon$ leaves the mass zero but changes the first moment by $-\epsilon$. Even with zero instrument drifts, $\beta(t)=b t$ then leaks $-b\epsilon$ into the bracket. “Unbounded” refers to the curvature-only mathematical class. Any physical limit on amplitude or drift restricts this class and requires a separate calculation. A reader with a known linear range must also respect it.

## 3. Exact cost of one common delay

A second difference has kernel $P_a(s)=(a-|s|)_+$. The mismatch has kernel $P_a(s)-P_a(s-\delta)$. Each triangle has area $a^2$. For $b=|\delta|\le2a$, their pointwise minimum has height $a-b/2$ and area $(a-b/2)^2$. Otherwise there is no overlap. Subtract twice this common area to obtain the exact envelope

$$
\sup |T|=|kdh|\,M\,J(a,b),\qquad
J(a,b)=\begin{cases}
2ab-b^2/2,&0\le b\le2a,\\
2a^2,&b\ge2a.
\end{cases}
$$

The result is even in delay, monotone until saturation and continuous at contact. For an unknown delay with $|\delta|\le b_{\max}$ use $J(a,b_{\max})$. A triangle inequality that ignores shared evolution would always pay $2a^2$. If both channels use the same translated positive normalized exposure in a linear reader, averaging the shifted residual over that exposure keeps the point bound valid on the expanded span. The [follow-up](BRACKETING.md) gives the exact answer for a common rectangular profile. A log after averaging a positive ratio has another response. See [R382 F04](../R382/NOTES.md) and R591 L3.

| $b/a$ | $J/a^2$ | Fraction of the separate-channel budget |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1/2 | 7/8 | 7/16 |
| 1 | 3/2 | 3/4 |
| 2 | 2 | 1 |
| 3 | 2 | 1 |

## 4. Counterexamples to two tempting inferences

**A clean quadratic calibration can conceal a delay.** Every quadratic has the same second difference wherever the window sits. Yet for $\delta\ne0$, set $u=t-\delta/2$ and choose

$$
\beta(t)=-\frac{M}{2}\,\mathrm{sign}(\delta)\,u|u|.
$$

This attains $+MJ$ in the bracket since its curvature follows the sign of the kernel wherever that kernel is nonzero. Even a smooth cubic $\beta(t)=Mt^3/[6(a+b)]$ obeys the bound over all six times and their span. Its bracket is $-Ma^2\delta/(a+b)$. Timing validation needs sensitivity to changing curvature. A small nonzero scaling of either witness also produces a small-signal counterexample for nonzero gains and $M>0$.

**Agreement does not select Objectivity.** Consider another scalar with the same effective field history and propagation, the same clock response $k$ and two body charges $q_A,q_B$ chosen so that $q_A-q_B=d$. This gives the identical $y$ and $\eta$ after the same transfer, hence identical $T$ at every offset, including the worst case. This is an observational equivalence within the specified first-order reader. It does not construct an ultraviolet theory or imply that arbitrary scalar models have these charges. An independent restriction on the couplings or field equation could break the equivalence. If any of $k,d,h$ vanishes the joint signal is dark. A known sign reversal changes the orientation, leaving the budget unchanged. A calibration error in the sign lies outside the calculation.

## 5. What can be rejected?

Let $|e|\le E$ be an independent deterministic bound on all remaining additive errors of the scalar residual, including any charged linearization remainder. Reject the stipulated joint model and error budget on this statistic only if

$$
|T_{\rm obs}|>|kdh|M J(a,b_{\max})+E.
$$

Equality can be attained with unrestricted affine part, the allowed extreme shift and aligned errors. This sharpness assumes independent attainable intervals. Additional constraints from the raw readings can narrow the admissible set. Standard deviations cannot be substituted for deterministic bounds without a coverage argument. Passing this check does not establish a source or a mechanism. A failure could implicate the transfer, timing or the curvature prior. In particular a timing budget cannot remove a charge-matched rival.

[Fischer et al., Table 1 and p. 13](https://arxiv.org/pdf/physics/0311128#page=13) report a hydrogen frequency change of $-29\pm57$ Hz over 44 months. [Touboul et al., MICROSCOPE](https://arxiv.org/abs/2209.15487) report Ti and Pt differential acceleration in dimensionless form, $[-1.5\pm2.3\ {\rm (stat)}\pm1.5\ {\rm (syst)}]\times10^{-15}$. Their [orbital sessions](https://arxiv.org/pdf/2209.15487#page=3) and that laboratory interval do not provide the two calibrated trains in one environment. These summaries supply neither the shared derivative bound nor a timing budget for this test. No numerical constraint on $Z$ follows here.

## Provenance and next decision

The prior [STO-Atlas method LAW-000051](https://github.com/clickbytes/STO-Atlas/blob/542fd306ce64fb00f13c92e71190e4ee8c5cacc4/generated/LAW-000051.md) already identifies the missing joint record. [R377 F04](../R377/NOTES.md) treats one interpolation under curvature control. R616 prices the **difference** of translated second differences using their common history. For the mathematical precedent see [TU Delft, Applied Numerical Analysis, Theorem 7.3](https://aerodynamics.lr.tudelft.nl/~rdwight/ana/Notes/Notes_2024.pdf#page=99). [Damour and Donoghue, Table 1](https://arxiv.org/pdf/1007.2792#page=29) illustrate composition-dependent scalar charges. The exact matched response above is an assumption on the rival. Literature coverage is selective and no priority is claimed.

Next obtain both instruments' actual exposure functions and an independent drift or curvature calibration. First inspect the two moments of the mismatch. If either survives, price that missing amplitude or slope before interpreting a discrepancy. If both cancel, integrate the actual kernel. This remains a method study with no change to STO, P188, atlas law counts or the P190 programme.
