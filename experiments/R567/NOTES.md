# R567 · Local mass witness under the conditional energy normalization

E-524 · 2026-12-26 · [Plan](PLAN.md) at fa5de04 · [Controls](check.py) · [Run record](RUN-001.md) · [Complete output](results.txt) · [Review](review.md). Conditional local-scale comparison for the regular R565 pair.

## Model, units and signed parameter domain

In one proper-time frame let the dimensionless response be

\[ y(t)=y_0+A(t_c/t)^2\{\sin^2(\omega t)+b\sin^2(3\omega t)\},\quad A>0,\ b>0. \]

Here \(t,t_c,L\) have time units, \(\omega\) inverse-time units, and \(A,b,y_0\) are dimensionless. Both mode weights have positive common sign. Put \(\beta=(2\omega t_c)^{-1}\), \(d=\omega L\), and choose \(\omega t_c=1200\pi+\pi/4\). Thus \(\beta>0\), and the specified development witness is

\[b=\frac{1-2\beta-d^2/2}{3+2\beta-27d^2/2}.\]

On \(0<\beta\le10^{-3}\), \(16\beta^2\le d\le10^{-2}\), both numerator and denominator are positive (the numerator is at least \(1-.002-.00005\), denominator at least \(3-0.00135\)); hence this is a positive pair. It is not a fitted parameter. The exact conditional energy premise is

\[2\omega^2 A(1+9b)=N=6H_0^2(0.315)(0.0085),\qquad A=\frac{N}{2\omega^2(1+9b)}.\]

The factor 9 is the squared frequency ratio. This fixes a conditional amplitude; it does not supply an observation or a lower bound for real fields.

## BL1 · Frequency and envelope bookkeeping

Use the [R565](../R565/NOTES.md) positive pair at 6d6221a and the illustrative constants of [R511](../R511/NOTES.md) and [R513](../R513/check.py) at EUREKA 6507683. Write $H_*=67.4/(977.8\times10^9)$ per Julian year. The putative matter clock gives $t_c=2/(3H_*)$ near 9.67 billion years. For each preselected total central span $2L$ use

$$\omega=\frac{1200\pi+\pi/4}{t_c},\quad
\beta=\frac{1}{2\omega t_c},\qquad d=\omega L,\qquad
N=6H_*^2(0.315)(0.0085).$$

All angular frequencies use radians per year. The conversion $m=\hbar\omega$ in the stated natural-unit convention gives approximately $8.13\times10^{-30}$ and $2.44\times10^{-29}$ eV for the pair. Both lie inside the conditional R513 labels. This relies on a freely oscillating homogeneous field and fixed expansion. $N\simeq7.63\times10^{-23}$ yr$^{-2}$ is an assumed combined response budget. Using it for two fields needs the explicit gain relation in the plan. The initial weights would have squared ratio $9b$ in calibrated field units when extrapolating the two regular branches. One cannot read b directly as an initial amplitude ratio.

## BL2 · Exposure centers and widths

The proper centers are at $t_c+(-L,-L/2,L/2,L)$. Each support radius is at most $L/40$ and the largest full width is $L/20$. With $x=2\omega(t-t_c)$ the radius in x is $d/20$. In the half-phase $\omega(t-t_c)$ it is $d/40$. The [original draft](https://github.com/clickbytes/EUREKA/blob/9cae43a/experiments/R567/NOTES.md) interchanged these two phase coordinates. All readings here are bounded on the full supports including their outer edges. No second aperture error is charged once those intervals are used.

## BL3 · Proper-time calculation in calibrated units

The table uses $\omega\simeq3.899\times10^{-7}$ per Julian year and $\beta\simeq1.3260\times10^{-4}$. It follows that $16\beta^2<2.82\times10^{-7}$, below both chosen d. At the positive normalization above, $A=N/[2\omega^2(1+9b)]$. The two durations are different coefficient designs. The small change in b matters.

| Center span | Full exposure width allowed | d | b | A | Sufficient closed error per side $A d^3/8$ |
|---|---:|---:|---:|---:|---:|
| 10 yr | 0.25 yr | $1.94936\times10^{-6}$ | 0.33321547576 | $6.279\times10^{-11}$ | $5.81\times10^{-29}$ |
| 40 yr | 1 yr | $7.79745\times10^{-6}$ | 0.33321547584 | $6.279\times10^{-11}$ | $3.72\times10^{-27}$ |

For a conservative reported tolerance round downward, for example $5.0\times10^{-29}$ and $3.0\times10^{-27}$. The normalized log square response assumes unit sensitivity. Multiply each absolute error by the magnitude of the signed log sensitivity for a calibrated frequency ratio. The supplied table gives sufficient separation on the specified pair. The [R566](../R566/NOTES.md) uniform Taylor estimate gives a sufficient budget for **overlap** in the composite fit. The intervening accuracy range is unresolved. The 40-year tolerance grows by nearly 64 at fixed calibration. The coefficient ratio was retuned on purpose.

## BL4 · How accurately must the two-mode witness be tuned?

For the same reference A and proper-time phase, replace b by $b+\delta b$ and re-center the level at x zero. The change in the normalized square after subtraction is

$$
\frac{A\delta b}{2}\frac{-\sin(3x)-2\beta x-\beta^2 x^2}{(1+\beta x)^2}.
$$

Its magnitude is at most $(16/5)A d|\delta b|$ on all supports, using $|x|\le41d/20$ and the frozen timing ranges. If $|\delta b|\le d^2/64$, the change is below $A d^3/16$. This permits absolute ratio deviations of roughly $5.94\times10^{-14}$ and $9.50\times10^{-13}$ in the two designs. In the exact log-quadratic law the common offset absorbs the moved center, and the known gain multiplies the remaining budget. If the total envelope is fixed and A is recalculated, the entire signal rescales by the positive ratio $(1+9b)/(1+9b+9\delta b)$ and the tolerances should use the revised A. For the fractional shift compare levels to the revised central point before taking log. A common response magnitude below $2A$ retains the R565 slope factor.

With core margin $A d^3/2$, the coefficient deviation above, the fractional transfer factor at least $9/10$ and both measurement boxes $A d^3/8$, the surviving margin above a common reference is at least $(9/10)(1/2-1/16)-2/8>1/8$ in units of $A d^3$. Allocate any extra drift or timing uncertainty jointly within this slack. An added time-linear calibrated drift with derivative D contributes at most $41L|D|/40$ over the complete interval relative to its center. For example $|D|\le A d^3/(10L)$ uses less than this remaining per-level slack by itself. A clock timestamp error can be charged by requiring the actual support, including the shift, to fit the allowed radius. A constant gain error common to all point records merely rescales the separation. Arbitrary per-row gain drift acting on an absolute carrier needs an independent error bound.

## BL5 · What is missing from an apparatus?

The nominal signed drift scale in [R511](../R511/NOTES.md) is in inverse years. The [archived slopes](../R529/NOTES.md) come from other exposure histories. Neither specifies the closed dimensionless reading errors and common transfer required here. The matter-era angular frequency, coherent phase alignment with the specified epoch, positive composition weights and conditional gain budget are model choices. A local comparison would require the raw clock levels or their calibrated joint inequalities, proper transfer of both sensitivities and the readout law over each timing window. The square signal can be reduced arbitrarily by lowering A. No positive guaranteed separation follows without strength information.
