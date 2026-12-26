# R582 · Independent challenge to the five-level obstruction

E-539. The [CA1–CA5 argument](NOTES.md) at EUREKA da9c9e6, [plan](PLAN.md) 4ff445e and STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 give a conditional mathematical pass for the fractional driver. I found no required correction to the theorem. The direct interpretation as a measured clock ratio requires a separate calibration.

## Rotation, nodes and extremal events

In dimensionless $x=wt$ put $v=\dot u$. A nontrivial state never reaches the origin by uniqueness on positive time. The numerator of the lifted angle rate is $v^2+u^2+2uv/x$, so the rate lies between $1-1/x$ and $1+1/x$. At $x\ge4$ even the lower bound is positive. Integrating the upper bound between any two interior events costs strictly less than the whole-hull budget, including when that budget equals $\pi/2$. Distinct axis events need at least $\pi/2$. This gives at most one such event in the interior at each admissible frequency, independently of phase. A free phase on a strictly positive interval enlarges the regular family without giving every phase a bounded early-time continuation.

Writing $G=F'$, the derivative of $f=F(u^2)$ is $2uvG$. At $u=0$ its derivative is $2v^2$, at $v=0$ it is $-2u^2G$. Neither case gives an inflection. On the other intervals $G>0$ and $zG_z/G=-\eta$ give

$$\ddot f=2Gv^2[1-2\eta-2u/(xv)-(u/v)^2].$$

I also reduced the second derivative directly with the operator $\partial_x+v\partial_u-(u+2v/x)\partial_v$ and verified both axis limits after clearing the apparent poles. At a curvature zero the prefactor stays positive, so differentiating the bracket alone gives the orientation.

## The potentially adverse slope

Write $m=1/x\le1/4$. For positive $y=u/v$ the bracket rate is bounded above by $-2m-2y(1-m^2)<0$. On $y=-r<0$ subtract $4K/r$ from that rate. The remainder minus $r(1-3m^2)$ is exactly

$$ (r-2m)(1-m^2)+2(r-m)^3 .$$

Both terms are nonnegative on $r\ge2m$. On $0<r<2m$ only the actual inflections require a sign. They satisfy $2\eta=1+m^2-(r-m)^2$, putting $\eta$ between $1/2$ and $17/32$. Expanding the variance sum gives $K=\eta(1-\eta)+2h_Ah_B$, hence $4K/r\ge255/128$. The remaining cost has magnitude on the adverse side at most $1/2+1/16$, since $1-2rm+r^2$ is positive and at most one there. This is a strict upward crossing even for very large strength near a node. Simply assigning the sign of $r-m$ to the full rate would fail here. The argument retains one zero share and either ordering of the unequal labels.

## Crossing count and acquisition

Every nonzero horizontal level of $\dot f$ lies in one connected sign region if attained. Two curvature zeros there would both be simple crossings with identical orientation. Between them the opposite orientation would be necessary. Thus at most two derivative hits occur by Rolle. Zero has at most one interior hit on the nontrivial branch. An affine subtraction in proper time changes the derivative target by a constant divided by w. Four residual roots would require three interior hits. In the dark affine case the residual may vanish identically, which still forbids strict alternation.

An arithmetic log gate uses nonnegative normalized weights. For log after averaging a positive ratio, the calibrated map $\gamma^{-1}\ln G[\exp(\gamma Y)]$ is increasing for both signs of $\gamma=A-B\ne0$. At negative gain both operations reverse order. A strict sign about the **actual line image** therefore requires at least one point with that sign on the support. Strictly ordered compact containing intervals put the five points in order and supply four distinct intervening roots. The triple search applies when the comparator image is affine up to a shared constant, as with translated kernels. For different nonlinear profiles, comparable centroids alone do not ensure this. With closed uncertainty the signs must survive all relevant row and comparator costs. Zero margin cannot invoke the four-root contradiction.

The zero driver, equal reference shares and zero response have only an affine log nuisance in the raw model. Equal shares do not permit division by the sign sensitivity. Positivity of both mass factors holds on the given domain at every finite strength, including the endpoints of the share range. The oscillator, common epoch, positive fractional driver and rank of the exposure order are material. The logarithmic scale convention changes the chain rule, and a connected time hull alone cannot order overlapping exposure representatives.

## Replay

`.venv/bin/python -B experiments/R582/check.py` from the repository root exited 0, with all four output lines matching [results.txt](results.txt). The symbolic controls cover the normalized derivative, curvature bracket and rate, rational inequalities, angle and selected endpoint laws. The strict phase, compact exposure and continuity arguments are analytical. These checks do not determine the number of fields in an observation or the true material response.
