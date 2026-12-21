# A10 · Which two-field data survive reduction to one quartic?

## F01 · State the minimization problem

Let $t=\log(\mu/\mu_0)$ within one differentiable effective regime, with dimensionless quartics $h(t),p(t),s(t)$. Use the convention
$$
V_4=hX^2+2pXY+sY^2,\qquad X,Y\ge0,
$$
where X and Y are squared amplitudes in the same normalization. A common positive overall prefactor is immaterial. Hold $X>0$ fixed and write $r=Y/X$. Minimizing $V_4/X^2$ is different from minimizing at fixed $X+Y$. For $s>0$,
$$
V_4/X^2=s(r+p/s)^2+h-p^2/s,\quad
r_*=\max(0,-p/s),\quad F=h-\min(p,0)^2/s.
$$
The minimum is unique in r. If $p>0$, replacing the constrained minimum by $h-p^2/s$ uses a negative squared-amplitude ratio. For $h=p=s=1$ the unconstrained expression is zero, yet $(X+Y)^2$ is strictly positive on every nonzero admissible ray. For $p=0$, $F=h$ and the optimum is the boundary. The pure Y axis has positive coefficient s. At $s=0$, negative p gives an unbounded problem at fixed X, positive p selects zero and zero p leaves every ratio equivalent. At $s<0$ the minimum is unbounded. The pure Y axis at $s=0$ requires separate attention, regardless of the fixed-X result.

SEED's F1 and F2 specify a zero quartic and zero derivative at a stated endpoint. AVED C-0006 assumes a reduced minimum, and C-0007 explicitly uses a negative portal in its HHSI branch. Our positive-portal control concerns extrapolation outside that branch. It does not refute AVED. A threshold correction obtained by integrating out a field is a separate calculation from this constrained minimization.

## F02 · Contact conditions

For a smooth interior negative-portal branch let $r=-p/s>0$, dots denote derivatives with respect to t. At a differentiable interior zero minimum of F,
$$
h=s r^2,\qquad \dot h+2r\dot p+r^2\dot s=0.
$$
Hence neither h nor its derivative need vanish there. The second derivative along the minimizing ray is
$$
\ddot F=\ddot h+2r\ddot p+r^2\ddot s-
\frac{2(\dot p+r\dot s)^2}{s}.
$$
The derivative of the moving minimum contributes the last, nonpositive term. At $p=0$ the projected correction is continuously differentiable for smooth coefficients with $s>0$, but a transverse sign change can destroy the second derivative. With $p=t$, $s=1$, $h=0$ it is $-t^2$ on the left and zero on the right.

## F03 · A function-level obstruction

For **any** smooth target F and arbitrary smooth positive s and r set
$$
p=-sr,\qquad h=F+sr^2.
$$
The reduced function is identically F. Conversely every negative-portal lift has this form. Even all derivatives of F cannot distinguish these two free functions. For $F=t^2$, two lifts are $s=1,r=1$ and $s=2,r=e^t$. Both have the same strict global contact at zero. Their $(h,p,s)$ there are $(1,-1,1)$ and $(2,-2,2)$ and their $\dot h$ values differ by 4. These examples do not assert solutions to a shared renormalization-group equation.

## F04 · Which additional quantities repair the inverse?

At contact the quartic matrix is $s(r,-1)^T(r,-1)$ in the X,Y basis. The direction r fixes the ratios of all three entries but leaves the overall scale free. With an independently calibrated spectator quartic s as well, the entries are unique. Alternatively the nonzero matrix eigenvalue $e=s(1+r^2)$ and the direction give $s=e/(1+r^2)$. This is an eigenvalue of a coefficient matrix in a declared basis, not a measured particle mass. A single contact measurement of r and s does not recover their derivatives. For arbitrary functions, one must supply their profiles or dynamical constraints. In the nonnegative-portal branch the minimizing ratio is zero for all p and the same direction test loses information.

## F05 · Distinguish local statements from a global hypothesis

At a smooth interior minimum $\ddot F\ge0$ is necessary. A positive second derivative together with zero value and first derivative proves a strict local minimum. Global nonnegativity is independent. For instance $F=t^2(1-t)$ on $[-1,2]$ has the required local contact at zero and is negative at two. At an endpoint $F=t$ on $[0,1]$ has a zero minimum with nonzero derivative. An isolated minimum can have zero curvature, as $t^4$ does. A nonnegative F can also have several contacts, for example $t^2(t-1)^2$. Thresholds between theories demand separate one-sided and matching conditions. None of these scalar tests determines a unique high-energy scale or validates a particle model.
