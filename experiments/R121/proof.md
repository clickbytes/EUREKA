# R121 · Endpoint information and the cost of a rare high speed

## Record and comparison class

In one inertial lab, let P be the fraction-of-time law of $u=v/c\in[0,1)$, $h(u)=\sqrt{1-u^2}$ and $\gamma=1/h$. On an ideal massive trajectory $Y=\tau/T=\int h\,dP$. The **stipulated mathematical record** consists of exact $m=\mathbb E u$, $q=\mathbb E u^2$ and the whole dimensionless curve $K_P(t)=\int(u-t)|u-t|\,dP$ on $[0,1]$. The variable $t$ in this kernel is a threshold, not lab time. No particular detector or implementation on a clock is assumed. The first two moments are time averages, not averages along the path. Atomic laws can be represented by piecewise constant speeds with instantaneous changes. No acceleration or spatial closure constraint is imposed.

Write $\delta=\|K_P-K_Q\|_\infty$ for two candidates with matched moments. P069 proves an unrestricted sharp exponent $1/4$ at every interior pair. The key identity for smooth $f$ on the relevant support interval $[0,V]$ is

$$
\int f\,d(P-Q)=\frac14\int_0^V f'''(t)(K_P-K_Q)(t)\,dt.
$$

Matched moments make the difference vanish outside the interval. Its third distributional derivative is $-4(P-Q)$. Smooth extension near the endpoints justifies the formula even with atoms.

## F01 · Hard cap

For fixed $0<V<1$, $h''(t)=-(1-t^2)^{-3/2}$ and $h'''(t)<0$ for $t>0$. Thus the error is bounded by $[(1-V^2)^{-3/2}-1]\delta/4$. The constant diverges as $V$ tends to one, so this is not uniform in the cap.

## F02 · Linear sharpness

For any $m^2<q<Vm$, choose four equally spaced points strictly between 0 and V. Assign signed weights $(1,-3,3,-1)/4$. The positive and negative parts are probability laws with equal first two moments and a nonzero target gap by the nonzero third derivative of $h$. For each part use a fixed small mixture weight $\alpha$ and the same compensating law to match $(m,q)$. Its required moments $a,b$ remain in $a^2<b<Va$ by interiority. Mass $a^2/b$ at $b/a$ and the rest at zero suffice. Mix one resulting law toward the other by any factor $\theta\in(0,1)$. Both target contrast and scan distance scale by $\theta$. The scan distance is positive because an identically zero curve has zero third distributional derivative. This rules out any higher power. At $q=m^2$ the law is a point mass. At $q=Vm$ it is supported on $\{0,V\}$ by $\mathbb E[u(V-u)]=0$, with weights fixed by the mean. Both boundaries have zero ambiguity.

## F03 · Mean Lorentz factor as an upper budget

Replace the hard cap by the constraint $\mathbb E\gamma\le G<\infty$ on both laws, with no supplied exact gamma moment. Use $h_r=\sqrt{h^2+r}$ for $0<r\le1$. Pointwise

$$
0\le h_r-h=\frac r{h_r+h}\le \frac r2\gamma .
$$

The difference in the two smoothing biases is at most $rG/2$ because each is nonnegative. P069 bounds the smooth part by $\delta/(2r^{3/2})$. With $r=(\delta/G)^{2/5}$, for $0<\delta\le1$ and $G\ge1$ this gives
$$
|\Delta Y|\le G^{3/5}\delta^{2/5}.
$$

Zero follows by a limit. This argument uses a bound on the mean, without assigning a finite maximum speed below c.

## F04 · How much budget is needed?

Fix $m^2<q<m$. Put $z=q/m$ and $w=m^2/q$. The law $L=(1-w)\delta_0+w\delta_z$ has these moments and uniquely minimizes the mean gamma. To see it, interpolate $\gamma$ with a quadratic $p$ matching the value at zero and the value and derivative at $z$. The Hermite remainder at any other $u>0$ is
$$
\gamma(u)-p(u)=\gamma'''(\xi)u(u-z)^2/6>0
$$
for some $\xi$ strictly between zero and $\max(u,z)$. Indeed subtract a multiple of $t(t-z)^2$ to create the extra zero at $u$ and apply Rolle's theorem three times, counting the double zero at $z$. Here $\gamma'''(t)=3t(3+2t^2)/(1-t^2)^{7/2}$. The quadratic expectation is fixed by the record. Consequently
$$
G_* = 1+w(\gamma(z)-1).
$$
A budget below $G_*$ is inconsistent, equality forces L and any larger budget has slack. With $G=1$ only rest is possible regardless of moments. For zero variance, the unique speed m itself must satisfy the budget. The boundary $q=m>0$ requires speed one and is infeasible for massive support.

## F05 · Matching lower bound with slack

Use P069's four signed atoms $1-jd$ for $j=1,2,3,4$ with normalized weights $(1,-3,3,-1)/4$. Each arm has mean gamma at most $1/\sqrt d$, because $h(1-d)=\sqrt{2d-d^2}\ge\sqrt d$ and all speeds are smaller or equal. Mix each with weight $\alpha=C\sqrt d$ into a common compensating two-point law as in F02. Choose $0<C<G-G_*$. The compensator depends on $d$ but is identical for both candidates at each scale. Its moments tend to $m,q$ and its mean gamma tends to $G_*$ by continuity. The full mean gamma is at most $C+G_*+o(1)<G$ for sufficiently small $d$.

The original scan separation was $3d^2/4$ and the original absolute target gap was asymptotic to $c_0\sqrt d$, with $c_0=(6+\sqrt2-3\sqrt6)/4>0$. After dilution the scan separation is exactly $3Cd^{5/2}/4$ and the target contrast is asymptotic to $Cc_0d$. Eliminating the continuously variable $d$ proves a matching lower bound of order $\delta^{2/5}$ for every fixed interior pair with slack. Under bounded additive full-curve noise $\epsilon$ in the ambient sup norm the minimax absolute error is half the modulus at $2\epsilon$ by P069. Thus all three exponents transfer to worst-case recovery. No optimal prefactor is claimed. An exactly measured gamma moment would be a different record.
