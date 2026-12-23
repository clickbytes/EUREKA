# R199 · Positive weights for three count rows

## F01 · Remove the common window gain

Use the [frozen assumptions](PLAN.md). In each independent window let $L=g\int\Lambda\,d\tau$ and $V=g\int v\,d\tau$ in J s. The common gain $g$ is positive and dimensionless. Stable positive effective factors $h_A,h_B,h_C$ in Hz/J give counts in cycles,

$$
A=h_A L,\qquad B=h_B V,\qquad C=h_C(L+V).
$$

Thus every window obeys $C=\alpha A+\beta B$ with the **same** dimensionless $\alpha=h_C/h_A>0$ and $\beta=h_C/h_B>0$. Conversely, choose any $h_C>0$, set $h_A=h_C/\alpha$, $h_B=h_C/\beta$, and take $L=A/h_A$, $V=B/h_B$. Constant energies $L/(gT)$ and $V/(gT)$ realize the counts at any positive duration $T$ and gain $g$. Scaling all factors together inversely scales the inferred actions. The gain and the unscaled integrals also cannot be separated in each window.

One window always admits $\alpha=C/(2A)$ and $\beta=C/(2B)$. If $B=kA$ throughout, require $C/A=d$ constant. Any $0<\alpha<d$ then works with $\beta=(d-\alpha)/k$. Otherwise two independent columns determine the pair uniquely, subject to strict positivity and every remaining equation.

## F02 · Reconstruct true counts inside the box

Exponentiate each closed log interval into a positive count interval. Suppress the window index and set $P_\pm=\alpha A_\pm+\beta B_\pm$. The necessary and sufficient test for the fixed positive pair is

$$
P_-\le C_+,\qquad C_-\le P_+.
$$

Choose $C=\max(P_-,C_-)$. When $P_+>P_-$ let $z=(C-P_-)/(P_+-P_-)$, otherwise let $z=0$. In either case $0\le z\le1$. For $D=A,B$ take $D=D_-+z(D_+-D_-)$. This realizes $C$ even for a single point of contact. The product assumption allows these simultaneous choices. Closed data intervals allow contact but cannot turn a zero weight into a positive one.

## F04 · Rescue threshold

For a uniform log half-width $\varepsilon\ge0$ set $q=e^{2\varepsilon}$. By F02 the nominal weighted sum must be between the nominal mixed count divided by $q$ and that count multiplied by $q$. For $A=(1,1)$, $B=(1,2)$, $C=(2,5)$ use $s=\alpha+\beta>0$ and $t=\beta/s\in(0,1)$. Then

$$
2/q\le s\le 2q,\qquad 5/q\le s(1+t)\le 5q.
$$

Hence $5/q<4q$. Conversely for $4q^2>5$ choose

$$
s=2q,\qquad t=\frac{5}{4q^2}.
$$

Now $s(1+t)=2q+5/(2q)$ exceeds $5/q$ and is below $5q$. Apply F02 to recover actual counts. The infimum $\ln(5/4)/4$ is excluded. At equality even in the closed relaxation one needs $s=2q$, $t=1$, hence $\alpha=0$. In contrast $C=(2,3)$ fits at zero error with $\alpha=\beta=1$.
