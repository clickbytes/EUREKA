# R89/T02 independent shell-energy review

## Fixed-source functional

For a real static prescribed source $T_0$, use
\[
E[\psi;T_0]=\frac12\int[(\nabla\psi)^2+\mu^2\psi^2]d^3x
              -\alpha\int T_0\psi\,d^3x.
\]
With decaying boundary data, variation gives
\((-\nabla^2+\mu^2)\psi=\alpha T_0\), hence
\(\psi=\alpha G_\mu*T_0\), where
\(G_\mu(\mathbf x)=e^{-\mu r}/(4\pi r)\). Integration by parts gives
\(E_{field}=+\alpha^2 I/2\),
\(E_{source}=-\alpha^2 I\), and the on-shell fixed-source value
\(E_{on-shell}=-\alpha^2 I/2\), with
\(I=\int T_0(x)G_\mu(x-x')T_0(x')d^3x\,d^3x'\ge0\).
The negative on-shell interaction does not imply negative scalar field
energy. This is a prescribed-source functional, not the exact total energy
of a closed material apparatus.

## Thin spherical shell

For \(T_0=S\delta(r-a)/(4\pi a^2)\), \(a>0\), the R86 normalized shell field is \(\psi(a)=\alpha S e^{-\mu a}\operatorname{sinhc}(\mu a)/(4\pi a)\). Direct angular averaging of the symmetric Green kernel yields
\[
I_{aa}=\frac{S^2}{8\pi\mu a^2}(1-e^{-2\mu a}),\qquad
E_{on-shell}=-\frac{\alpha^2S^2}{16\pi\mu a^2}(1-e^{-2\mu a}).
\]
The μ→0 limit is $I_{aa}\to S^2/(4\pi a)$ and
\(E_{on-shell}\to-\alpha^2S^2/(8\pi a)\). At coincident radius the finite-
range formula is finite for every $a>0$; the point limit $a\to0$ is
ultraviolet singular and is excluded absent a source regularization.

For two radii $a,b>0$, the symmetric cross-kernel is
\[
I_{ab}=S_aS_b\frac{e^{-\mu r_>}\sinh(\mu r_<)}
                         {4\pi\mu r_<r_>},\quad
r_<=\min(a,b),\ r_>=\max(a,b).
\]
It is manifestly reciprocal under $a\leftrightarrow b$; its massless
limit is $S_aS_b/(4\pi r_>)$. In the double-source quadratic form,
the cross term appears twice before the overall factor (1/2), so its
contribution to on-shell energy is $-\alpha^2 I_{ab}$. If either source
vanishes, the cross term and that source's own self term vanish. The
other self term remains unless its coupling or source also vanishes.
This corrects the unrestricted zero-source sentence at a736536.
See [R208/F02](../R208/F02.md).

## Perturbative order and scope

For fixed $T_0$, the field is $O(\alpha)$, its positive stress-energy
and the exchange interaction are $O(\alpha^2)$, and the source force
\(\alpha T_0\nabla\psi\) is $O(\alpha^2)$. The prescribed-source
solution is first order in the field but its energy and the leading source
backreaction enter at second order. A material response that changes
$T_0$, a shell tension law, or total apparatus energy must be supplied
separately. No exact closed-system energy balance follows from this
functional alone.

The formulas are reproduced in `energy_check.py` by direct angular
integration of the Yukawa kernel and the R86 shell field, with 50-digit
checks of the limits and reciprocity.
