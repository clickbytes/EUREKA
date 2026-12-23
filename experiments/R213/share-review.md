# Independent review: fixed common action share for n windows

## Scope and pinned inputs

This review addresses R213/F04 under the frozen plan [PLAN.md](PLAN.md) at EUREKA `391383180ada744e0d996dc0c4d168468e70014f`. It takes the positive action inclusion and exclusion and corrected ratio conventions from [P103 rev. 1](../../papers/P103/paper.tex), whose two window construction is the $n=2$ control. The preceding action review is R212 execution `4efbc8a`; the plan also identifies P102 execution `22f17e2`. The named external comparison pin is SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4`; no formula from that repository is needed for this action result.

The conclusion is conditional on $n\ge2$ windows $W_i=E_i\cup I$ sharing exactly the common part $I$, with all $E_i$ and $I$ pairwise disjoint, positive finite actions in both energy channels, and one fixed calibration. The $x_i=B_i/A_i>0$ are exact corrected constituent ratios and $u$ is the union ratio. The common first channel share is $r=A_I/A_U\in(0,1)$; the unmeasured intersection ratio $h=B_I/A_I$ is positive. Ratios and $r$ are dimensionless. This does not infer a proper duration or add a physical response law. The three clock response laws, stable species factors and post integration gains remain stipulated inputs in the source model, not results of this calculation.

## Normalized action equations

Normalize the union first channel action to $A_U=1$. Put $w_i=A_i/A_U$. Then
\[
 w_i>r,\qquad \sum_{i=1}^n w_i=1+(n-1)r.
\]
The strict inequalities encode positive exclusive first channel actions. Set $q_i=x_iw_i$, the corrected second channel action in window $i$, relative to $A_U$. Additivity across the union and the $n$ windows gives
\[
 u=\sum_i q_i-(n-1)rh.
\]
Positive exclusive second channel actions require $rh<q_i$ for every $i$, hence $0<rh<\min_i q_i$. For each admissible weight vector $w$, the attainable union ratios therefore form the open interval
\[
 \sum_i x_iw_i-(n-1)\min_i(x_iw_i)<u<\sum_i x_iw_i.
\]
The upper endpoint is approached as $h\downarrow0$ and is never attained.

## Sharp lower infimum

Let $C=1+(n-1)r$. In the closure $w_i\ge r$, the minimum lower endpoint is the convex optimization problem
\[
 \min_{q_i\ge rx_i,\;\sum_iq_i/x_i=C}
     \left[\sum_iq_i-(n-1)\min_iq_i\right].
\]
Define $c_*>0$ by
\[
 \sum_i\max\!\left(r,\frac{c_*}{x_i}\right)=C.
\]
The left side is continuous, equals $nr<C$ at $c_*=0$, and grows without bound, so $c_*$ exists uniquely. The candidate $q_i^*=\max(rx_i,c_*)$ satisfies the constraint and has minimum $c_*$.

For completeness, its global minimality follows from the convex KKT conditions. Let $S=\{i:c_*>rx_i\}$, $k=|S|$, and $J=\sum_{i\in S}1/x_i$. On the active set $q_i^*=c_*$, choose a subgradient of the minimum with weights
\[
 p_i=\frac{1-\lambda/x_i}{n-1},\qquad
 \lambda=\frac{k-n+1}{J}\quad(i\in S),
\]
and $p_i=0$ outside $S$. These weights sum to one and are nonnegative; at the lower bound coordinates $i\notin S$, $1-\lambda/x_i\ge0$. Thus the objective subgradient is balanced by the equality constraint multiplier and nonnegative lower bound multipliers. This certifies the global minimum. Equality cases $c_*=rx_i$ can be assigned to either adjacent active set and give the same objective.

It follows that the sharp lower infimum is
\[
 L(r)=\sum_i\max(rx_i,c_*)-(n-1)c_*.
\]
Strict positivity makes this an infimum, not an attained endpoint: the equality configuration either has an exclusive weight at $r$, or has $rh=\min_iq_i$. Both violate strict positive exclusive action. Every $u>L(r)$ below the upper supremum is attainable by continuity on the connected parameter domain $w_i>r$, $\sum_iw_i=C$, and $0<rh<\min_i(x_iw_i)$.

## Sharp upper supremum

The linear expression $\sum_i x_iw_i$ on the closed simplex $w_i\ge r$, $\sum_iw_i=C$ is maximized by assigning the remaining weight $1-r$ to a largest $x_i$. Therefore
\[
 U(r)=r\sum_i x_i+(1-r)\max_i x_i.
\]
The positive shared B action subtracts $(n-1)rh>0$, so this is again a strict supremum. The exact fixed $r$ feasible interval is
\[
 \boxed{L(r)<u<U(r).}
\]
For $n=2$, solving the one variable active set equation recovers P103's lower endpoint $\max(rb,(1+r)ab/(a+b))$ and upper endpoint $b+ra$ for $a\le b$.

## Non-monotone example

At $r=1/10$, compare $x=(1/2,8,8)$ with $x'=(1,8,8)$, increasing only the first constituent ratio. For $x$, the active set solution is $c_*=1/2$, giving
\[
 L=\frac{11}{10},\qquad U=\frac{177}{20}.
\]
For $x'$, $c_*=24/25$, giving
\[
 L'=\frac{24}{25}<\frac{11}{10},\qquad U'=\frac{89}{10}.
\]
Thus the lower endpoint is not monotone in each constituent ratio for $n=3$, even though the upper supremum is coordinatewise nondecreasing. This refutes a direct extension of the two window monotonicity shortcut.

There are exact positive interior realizations with $u=2$. For $x$, take $w=(9/10,3/20,3/20)$ and $h=17/4$; for $x'$, take $w=(24/25,3/25,3/25)$ and $h=22/5$. In each case $\sum_iw_i=6/5$, every $w_i>r$, $rh<\min_i(x_iw_i)$, and $u=\sum_i x_iw_i-2rh=2$. An exact point $w=(101/1000,101/1000,998/1000)$ and $h=1/1000$ for $x$ gives $u=88423/10000<U$, approaching the upper supremum while retaining positive exclusive actions.

## Reproduction

Run from the repository root:

```sh
python experiments/R213/share-review.py
```

The script uses exact rational arithmetic. It checks the $n=2$ reduction over a finite rational control set, the $n=3$ active set values, non monotonicity, both positive interior witnesses, and an upper supremum approach. These controls check the derived identities under the declared premises; they do not establish an empirical law or acceptance of the model.
