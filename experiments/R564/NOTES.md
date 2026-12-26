# R564 · Phase flow of one real square

E-521 · Conditional analytical result · Plan: `PLAN.md` at `fa5de0413608d4588228b06740c3a5d8e4b70ccc`. Scope is the five frozen targets BI1–BI5. No observations, simulations, scans, or source-lab scripts were used.

## Model and phase bound (BI1)

On a proper-time interval let a nonzero real homogeneous mode satisfy
\[
 x''+3H(t)x'+Q(t)x=0,\qquad 0<Q(t)\leq \Omega^2,
\]
where $H$ is continuous, $Q$ is continuous, and $\Omega>0$ is a fixed reference angular frequency. $Q$ may vary with time (and can encode a time-dependent mass); no constancy of mass is used. Put $z=x'/\Omega$ and define the continuously lifted phase by $x=r\cos\theta$, $z=-r\sin\theta$, $r>0$. Nonzero initial data stay nonzero by uniqueness. Direct differentiation gives
\[
 \theta'=\Omega\frac{z^2}{x^2+z^2}+\frac{Q}{\Omega}\frac{x^2}{x^2+z^2}
       +3H\frac{xz}{x^2+z^2}.
\]
The first two terms are a convex combination of $\Omega$ and $Q/\Omega$, hence lie in $(0,\Omega]$. Since $|xz|/(x^2+z^2)\leq1/2$,
\[
 0<\theta'\leq \Omega+\tfrac32|H|.
\]
This is the requested bound, and it is sharp as a uniform upper bound: at a point with $|x|=|z|$ and $Q=\Omega^2$, the upper expression is attained when $H xz>0$. A useful tighter pointwise bound is the displayed exact formula; for example, if $Q<\Omega^2$ or $xz$ has the opposing sign, it is strictly below the envelope. The sign of $\theta'$ is positive even for either sign of $H$.

For any interval $I=[a,b]$, define $\Delta_I=\Omega(b-a)+(3/2)\int_a^b|H(t)|dt$. Then $0<\theta(b)-\theta(a)\leq\Delta_I$. This statement is invariant under a time-origin shift: only the interval and the values of $H,Q$ on it enter. At a turning point $x'=0$, $z=0$, so $\theta'=Q/\Omega>0$; no division by velocity or phase-coordinate singularity occurs. At a zero crossing $x=0$, $\theta'=\Omega$. Reversing the sign of the whole real solution adds $\pi$ to $\theta$ and changes no square.

## What this implies for a square (BI2, BI3)

The measured mode contribution is $s(t)=A x(t)^2$ with fixed $A>0$. Its stationary points satisfy $x'=0$ or $x=0$. Positive $Q$ makes zeros simple; between consecutive zeros there is a turning point, and the phase increases monotonically. In phase coordinates, zeros are $\theta=\pi/2+k\pi$ and turning points are $\theta=k\pi$. Therefore an interval with $\Delta_I<\pi$ cannot contain two distinct zeros, two distinct turning points, or a zero and turning point separated by a full phase half-turn. More generally, any proposed ordered sequence of extrema whose required phase advance is at least $\pi$ is excluded whenever the corresponding support interval has $\Delta_I<\pi$.

This is not a claim that every high-low-high-low *gate average* requires a fixed phase advance. For arbitrary nonnegative normalized gate weights, averages depend on both weight shape and width; a broad gate may straddle extrema. A valid robust box statement is the following elementary one. If each gate $G_j$ is supported in $I_j$, the pointwise square lies in a declared interval $[m_j,M_j]$ throughout $I_j$, and its additive signed error is bounded by $e_j$, then the recorded value lies in $[A m_j-e_j,A M_j+e_j]$. Thus a strict ordered contrast is guaranteed only when the corresponding interval boxes are disjoint by a positive margin. For a common error bound $e$, a sufficient strict high-low contrast is $A m_H-e>A M_L+e$ (equivalently $A(m_H-M_L)>2e$). Equality is not exclusion. No common gate shape, translation template, or symmetry is assumed.

For four ordered nonoverlapping gates, a shape-free sufficient condition for excluding a strict alternating pattern is that the entire union from the first to last support has $\Delta<\pi$ and each proposed high/low assignment is certified by disjoint boxes as above: the underlying square cannot supply two distinct successive zero/turning transitions in that span. If the box condition is absent, the phase bound alone does not order the gate averages. This limitation is essential; narrowness or a common profile cannot be silently inferred from nonnegative normalization.

The zero-frequency branch is not included in $0<Q$. If $Q=0$ identically and $H$ is regular, $x'=C\exp(-3\int Hdt)$ has at most one sign unless $C=0$, so $x$ is monotone or constant; its square can have at most one interior stationary point. Isolated or extended zeros of $Q$ require separate uniqueness/regularity assumptions and are not covered by this branch.

## Strict branch and challenge (BI4, BI5)

The phase inequality is strict on its lower side; in particular, a nonzero solution cannot pause at a turning point when $Q>0$. The exclusion condition itself uses strict separation: $A(m_H-M_L)>2e$. At equality the closed uncertainty boxes touch, so exclusion is not proved. This handles the equality branch without changing it into a strict claim. In a static background $H=0$, the span budget reduces to $\Delta=\Omega(b-a)$; the same theorem and turning-point cases apply. No matter-era identification $H=2/(3t)$ is needed.

Challenge to a premise that fails: a premise asserting that a strict four-gate high-low-high-low pattern alone proves multiple modes, for arbitrary normalized nonnegative gates, is false without an additional gate-localization/box-separation condition. Broad supported gates can average across a turning point, and a free additive baseline plus bounded signed errors can erase an arbitrarily small contrast. The exact demand on that premise is to supply, for each claimed pair, intervals $[m_j,M_j]$ valid over every permitted gate support and prove $A(m_H-M_L)>2e$; alternatively it must impose a quantitative maximum support width and derive those bounds from the ODE. Without this, the transfer from point-extrema order to observed gate order is obstructed.

The arbitrary-center and turning-point controls are addressed analytically above. The exact symbolic replay checks the phase derivative, the convex-combination envelope, and the sharpness/equality cases. It does not certify physical truth of the oscillator or the measurement map.
