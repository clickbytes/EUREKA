# R200 · Constructing two exposures and their union

Under the [frozen plan](PLAN.md) 1f25e00, use the [R199 response law](../R199/RUN-001.md) with one change to the window geometry. Columns $1,2$ cover disjoint proper-time events and column $U$ covers their exact union. All three gains may differ. Here $U$ is column 3 of [F01](F01-F05.md). The [STO comparison](sources.md) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 does not establish the proposed response law.

## F02 · Exact readings

For true positive cycle counts define $x_j=B_j/A_j$ and $y_j=C_j/A_j$. The common gains cancel within each ratio. The positive response factors $\rho_A,\rho_B,\rho_C$ in Hz/J give a single dimensionless line

$$
y_j=\alpha+\beta x_j,\qquad
\alpha=\rho_C/\rho_A>0,\quad\beta=\rho_C/\rho_B>0.
$$

Write $L_i=\int_i\Lambda\,d\tau$ and $V_i=\int_i v\,d\tau$ in J s. Both actions add before the gains act. Since $A_i/g_i=\rho_A L_i$, the required mixture weight is
$\lambda=L_2/(L_1+L_2)=1-\theta\in(0,1)$. Dividing the sum of the two gain-corrected columns by its first entry gives

$$
(x_U,y_U)=(1-\lambda)(x_1,y_1)+\lambda(x_2,y_2).
$$

It is a fraction of the first action. Unequal energies can make it different from the duration fraction.

* **Distinct $x_1,x_2$.** Compute $\beta=(y_2-y_1)/(x_2-x_1)$ and $\alpha=y_1-\beta x_1$. Require both positive, $y_U=\alpha+\beta x_U$, and $\lambda=(x_U-x_1)/(x_2-x_1)\in(0,1)$. This covers reversed order. Contact with either end would remove one positive action.
* **Equal $x_1,x_2$.** Require $x_U=x_1$ and $y_1=y_2=y_U$. All three columns are then proportional. Choose $\alpha=y_1/2$, $\beta=y_1/(2x_1)$ and $\lambda=1/2$, for example. Any $0<\lambda<1$ works. Thus equal pure ratios alone are insufficient, while a common point permits genuine positive exposures.

### Sufficiency in physical units

Choose any $g_U>0$ and set

$$
g_1=\frac{g_U A_1}{(1-\lambda)A_U},\qquad
g_2=\frac{g_U A_2}{\lambda A_U}.
$$

The first gain-corrected row adds by construction, the second by the $x$ mixture and the third by the common line. Choose any $\rho_C>0$, set $\rho_A=\rho_C/\alpha$, $\rho_B=\rho_C/\beta$. For either constituent take any finite $T_i>0$ in seconds and constant positive energies in joules,

$$
\Lambda_i=\frac{A_i}{g_i\rho_A T_i},\qquad
v_i=\frac{B_i}{g_i\rho_B T_i}.
$$

Integrating these same histories for $T_U=T_1+T_2$ with gain $g_U$ recovers the union counts. There is no independent union history.

The planned columns $(1,1,2),(1,2,3),(1,3,4)$ satisfy the line with unit coefficients but give $\lambda=2$. Replacing the union by $(2,3,5)$ gives $\lambda=1/2$ and permits all gains equal. Doubling just that union yields $(4,6,10)$, still feasible with $(g_1,g_2,g_U)=(1/2,1/2,1)$, impossible with equal gains.

## F03 · Project one box at fixed positive calibration

Exponentiate the closed log intervals relative to one cycle. In a single column abbreviate the resulting positive count bounds by $A^\pm,B^\pm,C^\pm$. For a candidate $x>0$ the required $y=\alpha+\beta x$ is positive. One **shared** first count must lie in

$$
[A^-,A^+]\ \cap\
[B^-/x,B^+/x]\ \cap\
[C^-/y,C^+/y].
$$

Compare every lower endpoint to every upper endpoint. The two comparisons involving $B$ and $C$ yield

$$
\alpha B^-\le (C^+-\beta B^-)x,\qquad
(C^--\beta B^+)x\le\alpha B^+.
$$

Reject $C^+\le\beta B^-$ because $\alpha B^->0$. In the second inequality a nonpositive coefficient makes the constraint automatic. Combining the remaining comparisons gives the exact closed interval $I=[\ell,u]$,

$$
\ell=\max\left\{\frac{B^-}{A^+},\ \frac{C^-/A^+-\alpha}{\beta},\ \frac{\alpha B^-}{C^+-\beta B^-}\right\},
$$

$$
u=\min\left\{\frac{B^+}{A^-},\ \frac{C^+/A^--\alpha}{\beta},\ \frac{\alpha B^+}{C^--\beta B^+}\ \text{only if }C^->\beta B^+\right\}.
$$

Reject $\ell>u$. A singleton is allowed. At **any** retained $x$ choose $A=\max(A^-,B^-/x,C^-/y)$, then $B=xA$ and $C=yA$. The preceding comparisons ensure all three counts belong to their original intervals. This eliminates the scale without assigning independent errors to ratios.

### Joint decision

Require all three projected intervals nonempty. Accept exactly in the following cases.

1. For a common point, $\max_j\ell_j\le\min_j u_j$. Take the same $x$ in all three columns.
2. For either $(i,j)=(1,2)$ or $(2,1)$, require $\ell_i<u_j$, $\ell_i<u_U$ and $\ell_U<u_j$. These conditions are necessary for $x_i<x_U<x_j$. To attain them take $x_i=\ell_i$, $x_j=u_j$ and
   $x_U=\min\{u_U,\max\{\ell_U,(\ell_i+u_j)/2\}\}$. The midpoint is strictly between the outer values. If an endpoint of $I_U$ replaces it, that endpoint is also strictly between by the corresponding strict comparison.

Lift each selected $x$ using the common-count formula above. The product box permits all three lifts simultaneously. Use the specified $\alpha,\beta$ throughout, including in the common-point branch. Compute $\lambda$ and gains as in F02. This meets both the response and addition constraints using one set of nine true counts. Conversely any physical realization gives these intervals and one of the two orders or the common point.

### An obstruction inside the uncertainty box

Keep $(1,1,2),(1,2,3)$ fixed. They force $\alpha=\beta=1$. Suppose the union has $A_U\in[1,2]$, $B_U\in[2,4]$, $C_U=3$. The [independent-window test](../R199/construction.md) passes since $(1,2,3)$ is allowed. Even separate ratio ranges $[1,4]$ and $[3/2,3]$ contain the apparent midpoint $(3/2,5/2)$. But that point requires $A_U=6/5$ and $B_U=9/5<2$. In fact $A_U+B_U=3$ forces both lower endpoints and $I_U=\{2\}$. Only contact at the second constituent is possible, so the joint test rejects.

Widening just $C_U$ to $[3,4]$ gives $I_U=[1,3]$. Now $x_U=3/2$ lifts to $(4/3,2,10/3)$ and the gains $(3/2,3/2,1)$ realize the union. At nonunit calibration $(\alpha,\beta)=(2,3)$ the box $[1,10]\times[2,3]\times[13,16]$ has both $B,C$ comparisons active, giving $I=[2/5,3/2]$. Its endpoints lift to $(5,2,16)$ and $(2,3,13)$.

Run [the exact rational controls](F02-F03.py) from the repository root.

    .venv/bin/python -B experiments/R200/F02-F03.py
