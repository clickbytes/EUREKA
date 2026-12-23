# R202 · Independent review of the mass and stress bounds

## F01 · E-010

**Conditional pass.** Checked the [F01 proof](F01.md) against [R70/T05](../R70/matter.md), STO E9 at 27f8d86 and the SIRA pressure guard at c3aba9c. The negative differential sign follows immediately from $\epsilon+P>0$ and the E9 sign. The substitution $1/w$ stops at $P=0$. A cap on $P/\epsilon$ does more than a bound on local pressure at one radius.

For the integral estimate, write $M=m(R)$, $dD=(8\pi/G)r^4(-dP)$ and $W>0$ for the global ratio cap. TOV supplies $dD\ge0$. Monotonicity of pressure alone implies $P(r)\le W$ times the **interior mean energy density** $3m(r)c^2/(4\pi r^3)$. This gives $\eta\le3W$ without requiring monotone density. The exact mass identity thus bounds $\int(1-\chi)dD$ by $(1+W)(1+3W)M^2$.

For the remaining part, replace $m(r)$ by $M$ while the measure is positive. Then

$$
\int\chi\,dD \le
\frac{16\pi M}{c^2}\left(-R^3P(R)+3\int_0^R r^2P\,dr\right)
\le 12WM^2.
$$

Regular finite central pressure kills the lower boundary term. Absolute continuity of pressure permits this integration by parts. The outer term has the correct nonpositive sign even inside the matter. The bound on the pressure moment uses $m(0)=0$ and $dm=4\pi r^2\epsilon\,dr/c^2$. Both terms are in kg². The same argument with $r^4$ gives the separate $8RWc^2M/G$ upper bound on $D$. No numerical guard coefficient follows from either inequality. A vanishing cap contradicts the TOV sign on a positive-density interior. No sharpness or stellar realizability follows for arbitrary measured profiles.

[P023 revision 2](../../papers/P023/paper.pdf) §05 and the equation sheet now give the same multiplier, which requires a global cap on the full integration region. R70's original controls cover the elimination. The additional algebra for the integrated estimate is checked by [F01.py](F01.py).

## F02 · E-089

[The R149 proof](../R149/proof.md) and [P095 §05](../../papers/P095/paper.pdf) use a smooth compact radial potential and $B(0)=0$. An independent calculation uses rotational symmetry to write $\int\nabla\psi\,\nabla\psi^T\,dV=A I$ with $A=\int|\nabla\psi|^2dV/3$. The cross product with the fixed unit axis $n$ therefore gives $\int EE^T\,dV=A(I-nn^T)$. The trace is $2A$, so the field energy is $U=\epsilon_0 A$. In SI units $A$ has units $\mathrm{V^2\,m}$ and multiplying by $\mathrm{F/m}$ yields joules. Outward momentum flux integrates initially to $UI-\epsilon_0 A(I-nn^T)=U nn^T$. Thus the $zz$ difference in the order $e_z$ minus $e_x$ is positive. Using the opposite stress convention would switch that sign.

The equality of scalar pressure is a volume average. For example, on the $z$ axis away from the origin where the radial derivative is nonzero, the $e_z$ preparation has zero electric field and the $e_x$ preparation does not. Before the support reaches the boundary, finite propagation gives zero fields there for both solutions. The momentum-flux traction and Poynting flux both vanish, so the common energy stays fixed. Continuity guarantees persistence of the initial directional difference for a sufficiently short interval. It does not fix that interval to the whole time before arrival.

**Conditional pass.** [F02](F02.md) uses a regular bump, a proper rotation, and the outward flux convention. The bump derivative at half its support radius has the stated magnitude. The SI correction belongs to R149 prose. [P095](../../papers/P095/paper.pdf) already includes the factor. The [rotation replay](F02-replay.txt) retains the structural-equality failure. The corrected expansion leaves the algebra unchanged.

## Independent replay

All three commands passed with assertions enabled. They check the indicated symbolic identities and examples. The integration inequalities and finite-propagation arguments are analytical.

~~~sh
.venv/bin/python -B experiments/R202/F01.py
.venv/bin/python -B experiments/R149/check.py
.venv/bin/python -B experiments/R202/F02.py
~~~
