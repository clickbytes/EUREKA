# R116 proof · A common modulus of reconstruction

Let $X$ be a state space, $R:X\to S$ a record in a metric space, and $Y:X\to\mathbb R$ a bounded target. On nonempty record-near pairs define
\[
\omega(\delta)=\sup\{|Y(x)-Y(x')|:d_S(Rx,Rx')\le\delta\}.
\]

**T01 · Exactness and uniform continuity.** If $X$ is compact and $R,Y$ are continuous, every sequence of pairs with $d(Rx_n,Rx'_n)\to0$ has a subsequence converging to $(x,x')$ with $R(x)=R(x')$. If $Y$ is constant on every exact record fibre, then $Y(x)=Y(x')$; continuity gives $|Y(x_n)-Y(x'_n)|\to0$. Hence $\omega(\delta)\to0$. The exact-fibre condition is necessary for this modulus to vanish at zero. Compactness cannot be dropped: on $X=(0,\infty)$ take $R(x)=x$, $Y(x)=\sin(x^2)$. With $a_n=\sqrt{2\pi n+\pi/2}$ and $b_n=\sqrt{2\pi n+3\pi/2}$, $|a_n-b_n|\to0$ but $|Y(a_n)-Y(b_n)|=2$. The target is bounded and exactly determined, yet not uniformly continuous in the record.

**T02 · Deterministic noise minimax theorem.** For observation $s$ and tolerance $\delta$, let $Z_s=\{Y(x):d(Rx,s)\le\delta\}$ be nonempty and bounded, with $a=\inf Z_s$, $b=\sup Z_s$. For any estimate $t$, worst absolute error is $\sup_{z\in Z_s}|z-t|\ge(b-a)/2$; the midpoint $t=(a+b)/2$ attains supremum risk $(b-a)/2$. Endpoints need not be attained: for $Z_s=(0,1)$ the minimax supremum risk is $1/2$, although no feasible target realizes either endpoint. If $Z_s=\varnothing$, reject the record; if unbounded, no finite absolute-error guarantee exists. In a normed record space, any two records within $2\delta$ share their midpoint as a possible observation. Thus the worst-case risk over observations is exactly
\[
\frac12\sup_{d(Rx,Rx')\le2\delta}|Y(x)-Y(x')|=\omega(2\delta)/2.
\]
The factor two is from two independent errors of size $\delta$ with opposite signs. Without midpoint-compatible record balls, the expression remains an upper bound but need not be sharp.

**T03 · Composition.** For compatible maps $G:S\to T$ and $H:T\to\mathbb R$ with moduli $\omega_G,\omega_H$ on the actual intermediate ranges, the triangle-free substitution gives $\omega_{H\circ G}(r)\le\omega_H(\omega_G(r))$. This is an upper bound, not generally a sharp modulus. On $[0,1]$, $G(x)=x^2$ has modulus at most $2r$, while $H(y)=\sqrt y$ has modulus $\sqrt r$. Their composition is $x$, whose modulus is $r$, strictly smaller than $\sqrt{2r}$ for small $r$. A composition across different state spaces or records is not licensed by exponents alone.

**T04 · Measurement examples.** P054/F01 gives the conditional smooth angular target bound $|\Delta\langle A\rangle|\le\delta\|A'''\|_1/4$. P054/F04 shows unrestricted band mass can retain contrast tending to $1/3$ while scan distance tends to zero; P054/F05 gives worst-case risk at least $1/6$ in the small-noise limit. Under P063's density cap, the optimized band bound is $(6^{1/3}/2)L^{2/3}\epsilon^{1/3}$. P059/F02 gives $W_1\le6\delta^{1/3}$ under matched moments and full calibrated scan. On the common mathematical class of laws on $[0,1]$ satisfying those P059 moment/scan premises, P062/F03 then gives $|\Delta E h|\le\sqrt{12}\,\delta^{1/6}$ for $h(u)=\sqrt{1-u^2}$. This composition is conditional on both premises and is not an empirical clock claim or a sharpness result. The smooth, density-capped, and unrestricted band exponents describe different target/state classes.

**T05 · Extra channel.** Adding a deterministic record component refines each feasible set, so its target range cannot widen and its minimax radius cannot increase. Strict improvement occurs for P016's states $(a,b)\in\{(1/2,1/2),(0,1),(1,0)\}$ with record $r=(a+b)/2=1/2$ and target $Y=(a^2+b^2)/2$. The old target set is $\{1/4,1/2\}$, with radius $1/8$. The extra channel $a$ distinguishes the constant state from the two mixed states and makes the target exact, radius zero.

## Coordinator review

For the composition control the exact modulus of the square map on [0,1] is 2r−r² for 0≤r≤1, attained at 1 and 1−r. Thus composing the exact moduli still overestimates the identity modulus for every 0<r<1. Scaling the record metric by a>0 and replacing Y by bY+c changes the modulus to |b|ω(δ/a). Independent candidate-specific scalar offsets in [−B,B] replace the record distance by max(0,d−2B) after minimizing over offsets. This gives ω(δ+2B), with no such penalty after an exactly common offset is removed by differencing.

The [separately frozen direct follow-up](direct/RUN-001.md) improves the compatible-law bound from one sixth to a sharp quarter power. The smooth angular bound above assumes matched moments and the full scan. P063's optimized estimator requires its stencil to fit inside the available scan.
