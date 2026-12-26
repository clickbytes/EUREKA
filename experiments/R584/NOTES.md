# R584 · A finite two-material clock retains the five-window margin

E-541 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Exact controls](check.py) · [Output](results.txt) · [Independent challenge](review.md)

**For a fractional square in a dimensionless mass-scale ratio, the designed pair of R570 still alternates strictly after applying the full finite two-mass response.** Its raw log margin shrinks in proportion to the absolute difference of the two reference fractions. The original smallness conditions even accommodate the stated perturbation of the second mode's weight.

## CC1 · Put the square in the ratio before taking a clock log

Use [R546](../R546/NOTES.md), [R570](../R570/NOTES.md) and [the joint-premise audit](../R579/review.md) at EUREKA da20c7f. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, [S2](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L68) and [N12](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L159) motivate the comparison. Adopt constant material coefficients $m_i=a_i\Lambda+b_i v$ and $R=v/\Lambda=R_*(1+S)$, with positive reference masses and fixed reference ratio $R_*>0$. Take p and q to be $b_i R_*/(a_i+b_i R_*)$ for numerator and denominator at the field origin. These are **reference** shares. The instantaneous shares can change. Assume $p,q\in[0,1]$ and $K=p-q\ne0$. At an epoch the common scale cancels. Relative to the reference, the ratio of masses is $(1+pS)/(1+qS)$. The raw log level with a single free instrument line is

$$Y(t)=a_0+c_0t+K F(S),\qquad F(z)=\frac{\ln(1+pz)-\ln(1+qz)}{p-q}.$$

This branch postulates that the sum of two positive squares changes the fractional ratio R. It requires a response for the reference scale if only v is specified. The distinct prescription $R=R_*e^S$ would replace z by $e^S-1$ and needs a separate analysis. S2 alone supplies neither a finite clock calibration nor the additive pair.

Use [BO1–BO3](../R570/NOTES.md) on one proper-time solution with known positive epoch $t_c$, $\omega t_c=n\pi$ and $\lambda=2+1/(2n)$ for integer $n>0$. Put $x=2\omega(t-t_c)$, $\beta=1/(2\omega t_c)$, $d=\omega L$, $U=41/20$ and

$$S=A(t_c/t)^2[\sin^2(\omega t)+b\sin^2(\lambda\omega t)],\quad
b=\frac{1/2-d^2/6}{\lambda^2/2-6\beta^2-\lambda^4 d^2/6},\qquad C=(b\lambda^4-1)/24.$$

Frequencies are angular per unit proper time, A, b and S are dimensionless and the two squares have no cross term. Impose $2\le\lambda\le2.01$, $0<\beta\le10^{-3}$, $512\beta^3\le d\le1/100$, $0<A\le1/1000$, $A\beta^2\le d^2/500$. These include the fractional-clock conditions of BO4.

## CC2 · Curvature cost of the new line

Take $x/d$ within $1/20$ of each of $(-2,-\sqrt2,0,\sqrt2,2)$ on its own row, indexed from zero. The [R570 quartic argument](../R570/NOTES.md) uses $6/25<b<13/50$, $11/100<C<7/50$ and the reference $\ell(x)=A[b-2b\beta x-Cd^4]$. It yields $(-1)^j(S-\ell)>A d^4/20$ over each entire window. Allow also a shift $|\Delta b|\le d^2/1000$ in the second weight while keeping A fixed. Call the new signal $S_*$ and change the reference to $\ell_*=\ell+A\Delta b(1-2\beta x)$. The BO5 residual cost is at most $5A|\Delta b|d^2$. Thus

$$(-1)^j(S_*-\ell_*)> (1/20-1/200)A d^4,\qquad 0\le S_*<2A,\quad 0<\ell_*<A.$$

The upper and lower level bounds use $|x|\le Ud$ and $|\Delta b|\le10^{-7}$. Put $D=(1+pz)(1+qz)$ for $0\le z\le 2A$. Direct differentiation gives

$$F'(z)=1/D\ge (1+2A)^{-2},\qquad
F''(z)=-\frac1D\left(\frac p{1+pz}+\frac q{1+qz}\right),\qquad |F''(z)|\le2.$$

Use the **tangent** $T(x)=F(\ell_*(0))+F'(\ell_*(0))\ell_*'(0)x$ with prime on the line taken in x. The level conversion preserves signed margin up to the factor $(1+2A)^{-2}$. The tangent remainder has magnitude at most $(2A|b+\Delta b|\beta U d)^2$ by Taylor's theorem. Its curvature allowance doubles the one-denominator cost used in BO4. Since $(1+|\Delta b|/b)^2<1.001$, division by $A d^4$ gives the lower bound

$$\frac{1/20-1/200}{1.002^2}-\frac{1.001[2(13/50)U]^2}{500}>\frac1{25}.$$

The original restriction on $A\beta^2/d^2$ suffices. Over the five supports the raw witness $J=a_0+c_0t+K T(x)$ therefore obeys

$$\operatorname{sgn}(K)(-1)^j(Y-J)>|K| A d^4/25.$$

Its slope in proper time is $c_0-2K A(b+\Delta b) F'(\ell_*(0))/t_c$. This line is an auxiliary comparator. A rival can fit its own offset and slope independently.

## CC3 · Gate order and two acquisition paths

Take normalized nonnegative compact proper-time weights strictly ordered inside the five windows. An arithmetic average of Y uses the true centroid for J. A log after averaging the ratio uses $\ln\langle e^Y\rangle$ with the whole baseline inside the average. At reference slope s this latter image of J equals its value at a translation center plus $\ln\langle e^{s u}\rangle$ for relative displacement u. A common translated shape gives one common shift for any fixed s. It may be arbitrarily distributed within the allowed windows. A known unequal shape also allows an exact per-row reference image for the sign argument. The four-reading fit for the ratio branch requires the common-shape premise.

In both branches the same acquisition applied to J preserves the strict signed margin on each compact support by order and constant addition. For $K<0$ the orientation reverses. Each hypothesis can spend a closed level budget $E=|K|A d^4/100$ in raw log units. An additional combined line-image cost up to E still leaves $3E<4E$ and strict alternation. On measured rows charge rival error and relevant image error only. A compatible rival would need alternating point signs relative to J, and therefore four distinct interior roots. Exclusion requires the one-carrier shape theorem for this **finite** ratio law, assessed in [R582](../R582/NOTES.md). The single-denominator result of [R569](../R569/NOTES.md) alone does not settle that extension. Similarly a shorter interpolation conclusion uses the specific strength and gate assumptions of [R583](../R583/NOTES.md).

## CC4 · Illustrative raw levels on one continuous band

Take [R570 BO5](../R570/NOTES.md) at its nominal weight, 31,557,600 s per proper year, $H_*=67.4/(977.8\times10^9)$ per year, $t_c=2/(3H_*)$, $n=1200$, $\mathcal N=6H_*^2(0.315)(0.0085)=2A\omega^2(1+\lambda^2 b)$. Use the conditional [R513 units](../R513/check.py) for the R579 prior with endpoints $\omega_-$ and W derived from $7.4\times10^{-30}$ and $5.08\times10^{-29}$ eV via $6.582119569\times10^{-16}$ eV s. This fixes a normalization with $\mathcal N$ in inverse proper years squared. A physical density constraint requires a field gain and an independent normalization. For $p=3/4$, $q=1/4$ the raw log allowances are half those in unit response.

| Outer span | A approximately | Raw per-side E rounded down | Raw margin exceeds four times this value |
|---|---:|---:|---:|
| 10 proper years | $1.2560\times10^{-10}$ | $9.06\times10^{-36}$ | $3.624\times10^{-35}$ |
| 40 proper years | $1.2560\times10^{-10}$ | $2.3195\times10^{-33}$ | $9.278\times10^{-33}$ |

These are log mass-ratio units. For a raw positive ratio with ideal value r, a closed error $|r_{\rm reported}/r-1|\le E/(1+E)$ suffices because $\ln(1+E)\le E$ and $1+E/(1+E)\le1+E$. This conversion refers to a positive ratio measured before its final logarithm. The arithmetic mean of logs uses its own reported log error. Swapping the two shares reverses the instantaneous orientation. Averaging the inverse ratio before taking a log generally changes the rows beyond a sign.

The [exact replay](check.py) bounds $\pi$ using Machin's identity and alternating series. In both examples $\omega_-<\omega<\lambda\omega<W$ with **$W>3\omega$**. With $t_\pm=t_c\pm UL/2$, the whole hull obeys $\omega_- t_->4$ and $W(t_+-t_-)+\ln(t_+/t_-)<10^{-4}$. It also obeys $WUL/2<1/1000$, $\omega_-t_c>3000$, $(W-\omega_-)t_c>2\pi$. The normalized strength $\mathcal N/W^2$ is below $8/(9\cdot1000)$ and the low-edge scale $\mathcal N/\omega_-^2<10^{-9}$. The rows have separate tuned weights for each span. These numerical premises alone establish no one-field fit. A common response map and free comparator resources must still be checked. Retuning b at fixed A changes the resource cost by $2A\omega^2\lambda^2\Delta b$. Under a fixed energy normalization one must recompute A and the margin at the revised weight.

## CC5 · Blind and uncertain branches

Equal p and q give a constant material ratio. The formal normalized limit $S/(1+qS)$ does not restore a dark instrument. At $A=0$ the ideal level is affine and E vanishes. At very small nonzero fraction difference the raw level tolerance collapses proportionally, even though the calibrated derivative box stays finite. For positive S and shares in the stated box both mass factors are positive at either orientation. A sign-changing driver or a negative coefficient can produce a pole or violate the uniform tangent estimates. A signed denominator is inadmissible in the positive-ratio proof.

Free common affine drift leaves the crossing inference valid when its gate image is known. Unbounded drift together with independent timing uncertainty precludes a uniform timing charge from the pair slope alone, as in [R578](../R578/NOTES.md). A common change of coordinate origin must transform the dynamics, phases, gates and comparator together. An unknown physical origin fails to ensure the prescribed phases. Independent clock resets, support escape, a tied margin, evolving response coefficients or unmodeled cross terms require new bounds. This construction establishes a conditional separation scale for an assumed clock and mode pair. It supplies no calibrated source observation, sensitivity claim or empirical evidence for a new field.
