# R145 · Which part of the transfer can a calibration hide?

[Plan](PLAN.md) · [Exact controls](check.py) · [Run record](RUN-001.md) · [P093](../../papers/P093/paper.tex) · [R143](../R143/proof.md) · [Incoming board](../../docs/session-07-priorities.json)

All statements below are conditional. The exact examples are constructed for analysis. No experimental data, general identifiability of clocks, or literature priority is claimed.

## 1. A momentum dial is different from a normalized energy coordinate

Use two stable states $i=1,2$ of the same receiver. Take the P070 root *form* while replacing its calibrated momentum assumption. In one inertial lab let $pc=\rho x$ with a dimensionless dial x and one positive scale $\rho$ in J. Inertial energies $M_i=m_i c^2$ and the independently established net rest increment $Q>0$ are in the same energy unit. Kinetic work is measured at unchanged internal state. Do not construct it from the unknown inertia. The detector in each state has a stable offset and strictly positive gain. Its hypothesized response factor is

$$
D_i=\frac{M_i}{M_i+K_i}=\left[1+(\kappa_i x)^2\right]^{-1/2},
\qquad \kappa_i=\rho/M_i.
$$

The first equality uses P093/F01. The second uses the positive root shell $K_i=\sqrt{M_i^2+(\rho x)^2}-M_i$. On a root segment, P082/F02 gives a unique positive shape from the loss ratio at rest and two distinct positive dial magnitudes whenever the ratio lies strictly between the squared dial ratio and one. No extrapolation beyond the segment is justified (R143).

For separate shape and energy summaries, a common raw scale exists exactly when $\kappa_1 M_1=\kappa_2 M_2$. Either product then gives $\rho$. This step needs no native energy origin. For paired raw measurements require also $(\rho x)^2=K_i(K_i+2M_i)$ at **each** setting, and one consistent response calibration per instrument. Equality of fitted scales alone does not certify those rows.

Write $\lambda=(M_2-M_1)/Q$. For the specific homogeneous arm $M_i=U_i/k$ with one $0<k\le1$ and $U_2-U_1=Q$, the data require $\lambda=1/k\ge1$. Hence $U_i=M_i/\lambda$ and

$$
z_i=pc/U_i=t_i x,\qquad t_i=\lambda\kappa_i.
$$

An instrument displaying $\widetilde U_i=U_i+C$ determines C from one level if this arm is imposed. The second level tests $\Delta\widetilde U=Q$. Without any displayed level C is arbitrary. A common raw gain usually gives *different* normalized multipliers. With only $M=\lambda U+B$, the transformation $(U,B)\mapsto(U+d,B-\lambda d)$ preserves motion and increments on the positive domain. It changes z, so the normalized inference does not follow. A common unknown multiplicative energy scale changes $\rho$ in J but leaves $\kappa_i$ and $\lambda$ invariant. See also P070/F01–03 and [R141](../R141/proof.md).

## 2. Two frames impose a condition on the complement

Take components $(E,cp)$ and common endpoint velocity per frame, with Q a frame-independent retained increment. Let $d=(1,0)$ and $B$ be the boost from receiver rest to a lab in which $Bd=\gamma(1,\beta)$. The receiver increment inferred by applying P093/F04 in each frame with the same slope is

$$J_0=Qd,\qquad J_\beta=Q[(1-\lambda)d+\lambda Bd].$$

Assume additive energy and momentum balances in both frames. Include the sources, supports, fields and all other changes in one complement, whose complete increment is assumed to transform by B. Rest balance fixes that increment to $-Qd$. Lab balance therefore requires

$$J_\beta-BJ_0=Q(1-\lambda)(d-Bd)=0.$$

For a nonzero boost and Q>0 this forces $\lambda=1$. The argument does not assume the receiver transforms separately, but subtraction from a closed balance with an ordinary complement imposes covariance of its **increment**. This assumption supplies the constraint. It does not fix a constant offset in the absolute energy or independently test Lorentz covariance. A nonunit model must change at least one premise. With the same balances its complement needs the opposite defect.

**Construction at unit slope.** In an initially resting enclosure, two free sources of initial four-momenta $(2Q,0)$ each emit one inward photon $(Q/2,\pm Q/2)$ and recoil to $(3Q/2,\mp Q/2)$. Each final source has positive invariant energy $\sqrt2 Q$. The receiver absorbs both simultaneously at rest. Choose whole-system endpoint slices before emission and after absorption, before any recoil reaches a wall. The unchanged enclosure contributes zero increment. Use free asymptotic legs or bound the boost and choose the wall distance accordingly. The two source changes sum to $(-Q,0)$, and boosting all endpoint momenta gives zero total change. This is a kinematic construction. No particular absorption dynamics or support material follows. The single-frame nonnegative-pulse criterion alone in R141 is weaker.

## 3. Outer traction and pressure do not fix every integrated stress

Use R144's sign convention $\partial_t g_i+\partial_j\Pi_{ij}=-f_i$ on a fixed volume. Here $\Pi n$ is outward momentum flux. For $G_{ij}=\int x_j g_i\,dV$, integration by parts gives

$$
\int_0^T\!\int\Pi_{ij}\,dV\,dt
=G_{ij}(T)-G_{ij}(0)
+\int_0^T\!\left[\oint x_j(\Pi n)_i\,dA+\int x_j f_i\,dV\right]dt .
$$

The right side suffices. Subtract the known non-wall part to obtain the integrated wall tensor only when the system has been completely partitioned. A scalar pressure record does not supply the missing traceless endpoint moment. For a time-independent total with vanishing outer traction moment and identically zero local body-force density the integrated total stress vanishes.

**Witness.** Use dimensionless coordinates on a unit ball, $c=1$, with lengths in units of its radius and times in light-crossing units. Add to a constant isotropic baseline, for finite T,

$$
D=\mathrm{diag}(1,-1,0),\quad \phi=(1-|x|^2)^2,\quad
\delta\Pi=\epsilon\phi D,\quad
\delta g=-\epsilon tD\nabla\phi,\quad
\delta u=\tfrac12\epsilon t^2 D:\nabla^2\phi .
$$

Then $\partial_t\delta g+\nabla\cdot\delta\Pi=0$ and $\partial_t\delta u+\nabla\cdot\delta g=0$. Both $\phi$ and its gradient vanish at the boundary. The outer traction, initial momentum density and pointwise scalar pressure agree at all required times. But $\int\phi\,dV=4\pi(1/3-2/5+1/7)=32\pi/105$ and the integrated stress changes by $\epsilon T(32\pi/105)D$, exactly the change in the endpoint moment. This witness obeys the balance equations. It does not assert a realizable Maxwell field or elastic wall. A time-dependent boost of an extended object needs care with hypersurfaces.

## 4. Exchange work for three independently counted amounts

Let X,Y,Z be positive amounts on a common mole basis, $n=X+Y+Z$, $x=X/n$, $y=Y/n$. An extensive offset has $\Phi=n f(x,y)$ in J. Hold n fixed and independently probe reversible exchanges against Z under [R142](../R142/proof.md)'s boundary assumptions. The probes must be supplied by an operation or reservoir that actually changes the target's conserved composition. Internal reactions preserving all three amounts cannot do this.

$$d_1=\Phi_X-\Phi_Z=f_x,\qquad d_2=\Phi_Y-\Phi_Z=f_y.$$

For continuously differentiable readings throughout the open composition triangle, $\partial_y d_1=\partial_x d_2$ is necessary and sufficient for a potential because the triangle is simply connected. Then $\Delta\Phi=n\int(d_1 dx+d_2 dy)$ for fixed n. A loop with nonzero integral rejects the model. On a domain with holes require zero periods too. One path alone fixes its endpoint difference, not the entire surface. The remaining ambiguity is $Cn$ under homogeneity if the same composition law applies at every total. Without homogeneity the undetermined function of total amount need not be linear. Complete separation balances can impose additional constraints.

**Removing a direction.** Add $\kappa(Y^2/n-Y)$ with $\kappa>0$ in J/mol. The second variation is $2\kappa(\delta Y-y\delta n)^2/n\ge0$. This term vanishes on all three pure axes, leaves $d_1$ unchanged and adds $\kappa(2y-1)$ to $d_2$. At $y=1/2$ even that change vanishes while the energy differs by $-\kappa n/4$. A common baseline $u n$ with $u>\kappa/4$ keeps both energies positive. This extends the two-amount witness rather than claiming a new thermodynamic interaction.

## 5. A common nonlinear energy dial can change the inferred transfer

Keep P093's detector response $Y_i=A_i+S_iM_i/(M_i+K)$ with $S_i>0$ independently stable in each state. Unlike R140, take exact displayed values and one common zero-preserving map for **gaps**

$$X=\frac{rK}{1+hK},\qquad t=h/r,\qquad K=\frac{X}{r(1-tX)}.$$

Here X and K are in J, $r>0$ is dimensionless, h and t in inverse J. This t is unrelated to the normalized multipliers in §1. Require a finite increasing inverse over the entire specified displayed interval $[0,L]$. Do not apply this formula to a difference of two distorted absolute readings.

With $W_i=Y_i(0)-Y_i(K)$, for each positive setting the measured line is

$$
\frac X{W_i}=a_i(1+d_i X),\qquad
a_i=\frac{rM_i}{S_i}>0,\qquad d_i=\frac{1}{rM_i}-t.
$$

Indeed $X/W_i=X/S_i+XM_i/(S_i K)$. Require a single rest reference and at least two distinct positive settings per trace, with all further points on the same line. Its normalized slope $d_i$ may be zero or negative. The positive apparent inertia fit of P093 is not then available. Conversely

$$
M_i=\frac1{r(d_i+t)},\quad S_i=\frac1{a_i(d_i+t)},\quad A_i=Y_i(0)-S_i .
$$

Thus these formulas construct every admissible fit to the line summaries. For positive transfer require $d_1>d_2$, with $-d_2<t<1/L$. An empty interval rejects this family. Equal d gives zero change, reversed ordering gives a negative change.

If $Q'>0$ is the displayed value of an independent retained energy Q under the same gap map, include $Q'\le L$. Then

$$
\lambda(t)=\frac{(d_1-d_2)(1-tQ')}{Q'(d_1+t)(d_2+t)} .
$$

The log derivative is $-Q'/(1-tQ')-1/(d_1+t)-1/(d_2+t)<0$. At the lower endpoint the denominator tends to zero with positive numerator. The exact image is $(\lambda(1/L),\infty)$ using the continuous endpoint limit, zero at the lower end of the image only when $Q'=L$. No endpoint is attained. For a separately calibrated true Q replace $(1-tQ')/Q'$ by $1/(rQ)$, leaving Q outside the displayed domain requirement. The same monotonicity and open-limit argument holds for known r. Free r allows every positive slope in this second case. If the instrument also certifies a bound on true K, intersect the domain before taking limits.

**Same measurements, three answers.** At X = 0, 2, 6 J take the two traces $Y_i=13-12X/(m_i+X)$ with displayed fit parameters $m_1=4$ J, $m_2=6$ J (not masses in kg), $Q'=2$ J, L=6 J and r=1. The allowed set is $(1/5,\infty)$. Three exact realizations follow.

| t in inverse J | True M1 in J | True M2 in J | True Q in J | λ |
|---|---:|---:|---:|---:|
| 0 | 4 | 6 | 2 | 1 |
| 1/10 | 20/7 | 15/4 | 5/2 | 5/14 |
| −1/20 | 5 | 60/7 | 20/11 | 55/28 |

The points do not discriminate unit conversion from the two alternatives in this calibration model. Adding more points on the same exact lines does not resolve it.

## Joint consistency check · Design result for the next protocol

With independent raw shape fits as in §1 and common raw gain, $R=\kappa_1/\kappa_2=M_2/M_1=(d_1+t)/(d_2+t)$. For positive transfer require $d_1>d_2$ and $R>1$. This gives $t=(d_1-Rd_2)/(R-1)$, subject to the strict interval and all row checks. Check that $r\rho=\kappa_i/(d_i+t)$ is common. At R=1 demand $d_1=d_2$ and do not invert. Under the shared Q map, t suffices for the slope even though the absolute gain in J remains unknown. In the example $R=3/2$ selects t=0. Using fitted energy scales to generate this ratio would be circular. If the two channels are paired at the same events, also enforce the shell on each event. This is a design consequence of combining packets 1 and 5, not a held-out test.

**Scope.** These notes use the EUREKA definitions at the [frozen base](https://github.com/clickbytes/EUREKA/tree/1ed58aee9c092492333340aa71383d486e8c5772) and its [pinned sources](../../docs/pins.json). The formulas do not identify a real clock, establish a new physical law or supply a material wall model.
