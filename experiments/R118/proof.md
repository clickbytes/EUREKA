# R118 · Exact classification and a noisy repair

Take $H=Uf(z)$, $z=pc/U\ge0$, fixed $U>0$ in joules, dimensionless $k=1-b\in(0,1]$. Write $x=kz$, $y(x)=1+k(f(z)-1)$, $p_*=y'=f'$ (normalized speed, distinct from momentum $p$), $R=y-xp_*$. Then $R=b+kg$ for $g=f-zf'$. Assume $y(0)=1$, $p_*(0)=0$ and $y\in C^1$ on a connected interval starting at zero. Reflect evenly for negative momenta. SEED supplies the norm at $k=1$ as an extra postulate. P022/F03 generalizes its readout. Neither kinematics nor the speed cap alone implies this constraint.

## F01–F03 · Classify every exact solution

Let $h=\sqrt{1+x^2}$. The postulate $p_*^2+R^2=1$ implies $|y|\le h$ by Cauchy–Schwarz. On the open set $|y|<h$, solving the quadratic gives

$$
p_*=\frac{xy\pm\sqrt{1+x^2-y^2}}{1+x^2}.
$$

The two values never meet there. Continuity fixes one branch locally, hence $p_*$ is differentiable. Differentiating the norm gives $p_*'(p_*-xR)=0$. The second factor is the signed square root in the numerator above and cannot vanish on this set. Thus every component of the strict gap is an affine line. This uses no cancellation of curvature.

At a contact $|y|=h$ the vector $(p_*,R)$ is $\pm(x,1)/h$. A gap beginning at contact $a$ must therefore continue as $\pm(1+ax)/h(a)$. Such a line cannot touch either envelope again because

$$
h(x)^2-\frac{(1+ax)^2}{1+a^2}=\frac{(x-a)^2}{1+a^2}.
$$

Every gap has a left endpoint in the domain, including the possible endpoint zero. It must extend to the right boundary. The preceding contact interval starts at $+1$ and cannot switch sign. Thus every solution follows the positive root up to $a$ and its tangent thereafter, including a flat solution when $a=0$ and the pure root when there is no gap. In particular a negative exact response or delayed onset cannot occur. Convexity follows from this classification.

An interior join has left curvature $(1+a^2)^{-3/2}>0$ and right curvature zero. Under $C^2$ only flat and root survive. Strict convexity alone within $C^1$ selects the root, as does a limiting slope of one on the half-line. The speed cap alone allows every tangent. These statements concern the observed $R$. The unscaled derivative $g=(R-b)/k$ can be negative.

## F04–F05 · Uniform residual versus uniform reconstruction

For $0<u<1$, $y_u=\sqrt{1+u^2x^2}$ has squared-norm error at most $1-u^2$, yet $(h-y_u)/x\to1-u$. Even smooth strict convexity allows an unbounded vertical error on the half-line without a terminal-slope condition.

Now assume $C^1$ convexity, $p_*(0)=0$, $p_*(\infty)=1$, and $|p_*^2+R^2-1|\le\epsilon<1$ globally. Every slope $s\in[0,1)$ occurs. Tangents sharing a slope have the same intercept by convexity. Denote it by $R_s$ and put $r_s=\sqrt{1-s^2}$. Then $|R_s^2-r_s^2|\le\epsilon$. For $R_s\ge0$, $|R_s-r_s|\le\sqrt\epsilon$. For $R_s<0$ a zero occurred at some earlier slope $s_0\le s$, so $r_s\le\sqrt\epsilon$. Also the intercept is nonincreasing with contact location. Indeed the supporting-line inequality at the later point evaluated at the earlier point gives $R_2\le R_1-x_1(s_2-s_1)$. Later responses stay negative and their magnitudes are bounded in the limit by $\sqrt\epsilon$ since the slopes tend to one. Thus $|R_s-r_s|\le2\sqrt\epsilon$ even on this branch.

Each graph equals the supremum of its supporting lines over the common slope set. If slope one is reached at finite location, its line is the limit of earlier supporting lines by continuity. Therefore $\|y-h\|_\infty\le2\sqrt\epsilon$, improving to $\sqrt\epsilon$ for nonnegative $R$. Divide by $k$ for the original dimensionless $f$ error. No optimality claim. This conclusion requires a global residual and the limiting slope. It cannot certify unobserved high momenta from finite samples.

## Direct controls

The shifted family $1-d+\sqrt{x^2+d^2}$ has limiting slope one. Setting $t=d/\sqrt{x^2+d^2}$ gives residual $(d-1)(t-1)((d+1)t+1-d)$ bounded in magnitude by $2|d-1|$ for the tested $d=0.99,1.01$. Its limiting response $1-d$ tests both signs. The failed delayed candidate $\sqrt{1+(x-1)^2}$ after a flat start at one gives residual $-1/2$ at two. All are development controls.
