# Raw paired events · constructive inverse

The frozen inputs and map are in PLAN.md. The positive shell comes from P070/F01 and P093/F01. Applying the SEED scale derivative (docs/dispersion-control.md) to its inner root gives M/(M+K). A normalized time-matters process b+(1−b)D (proofs/D1-068.md) with b<1 can be absorbed into the detector gain only after imposing this identification of D. The calibration law is a design choice from R145, not supplied by either lab. The task is consistency of independent work, dial and response at the SAME events. No shell is used to manufacture work from measured inertia. Exact witnesses below are synthetic controls.

## All solutions, including missing references

In one lab use X,K,M,ρ in J, signed dimensionless x, arbitrary common detector units within each state. Define
$$Z=X/(1-tX)=rK,\quad m_i=rM_i,\quad C=(rρ)^2,\quad t=h/r<1/L.$$
Here m is an energy, never kg. Require positive finite L and 0≤X≤L. Reject unless x=0 iff X=0. Within a state identical X must have identical |x| and Y and increasing X requires strictly increasing |x| and decreasing Y. Collapse repeats including reversals. Across states do not collapse equal X.

For each trial t in the stated open half-line, intersect the following **linear** constraints on positive C,m₁,m₂:
$$x_j^2 C-2Z_j m_i=Z_j^2.$$
A single moving row thus gives $m_i=(C x_j^2/Z_j-Z_j)/2$. For any two distinct moving gaps 0<a<b within a state the common reciprocal must be
$$
1/C=(1-at)(1-bt)\frac{x_b^2/b-x_a^2/a-t(x_b^2-x_a^2)}{b-a}=:P_{ab}(t)>0.
$$
This follows by subtracting the two expressions for m. Never divide by a vanishing pair coefficient. Each pair fixes C at that t. With no pair, choose any C above all Z²/x², then use the single-row formula. Without a moving row m_i stays free.

For the detector set $D_j=m_i/(m_i+Z_j)$. Use any two distinct rows j,k (including rest if available) to get $S_i=(Y_j-Y_k)/(D_j-D_k)>0$ and $A_i=Y_j-S_iD_j$. Require exact equality everywhere. With one datum choose any positive S and set A accordingly. With none both are free subject to sign. This eliminates both detector constants without a fitted shape. Finally choose any r>0 and return $M_i=m_i/r,ρ=\sqrt C/r,h=rt,K_j=Z_j/r$. These steps are reversible and denominators positive or explicitly guarded. This is a finite exact description even in singular cases. With pairs, substitute their rational C into remaining equalities and inequalities, clear only sign-known denominators, and intersect real polynomial roots and sign intervals (identically zero equations impose nothing). No discretization is needed.

## A unique inversion before a second line exists

Suppose one state has rest and two distinct positive events a<b. Write W=Y(0)−Y. The observed points X/W determine the line A₀(1+dX) with positive intercept A₀. Require this line for any further points. R145 gives m=1/(d+t), S=m/A₀. Allow d≤0. For −d<t<1/L the dial must satisfy
$$
\frac{x_b^2}{x_a^2}=\frac ba\frac{2+(d-t)b}{2+(d-t)a}\left(\frac{1-ta}{1-tb}\right)^2=:R(t).
$$
Indeed $Cx^2=X[2+(d-t)X]/[(d+t)(1-tX)^2]$. With $U_X=1-tX$ and $V_X=2+(d-t)X=2U_X+(d+t)X$, the log derivative is
$$
2(b-a)\left[(U_a U_b)^{-1}-(V_a V_b)^{-1}\right]>0.
$$
Thus the open endpoint limits of R are an exact image test for this triple (infinite upper limit if b=L). An empty t domain rejects first. The unique solution gives C from one row. Every other row must return that same C. No d₂ or ratio of separately fitted shapes is needed. A second state with just one moving row already fixes its m₂. Independent challenge via P082: the ratio of losses at the two dial magnitudes determines ρ/M uniquely on the root. Then $Z_b/Z_a=(\sqrt{1+(ρx_b/M)^2}-1)/(\sqrt{1+(ρx_a/M)^2}-1)$ fixes t by strict monotonicity on the allowed interval.

Even **three moving magnitudes without rest** in one state give at most one t. Compare any solution to another via $Z'=Z/(1-uZ)$, u=t′−t. Applying the pair equation now in Z coordinates gives $C/C'=(1-uZ_a)(1-uZ_b)(1-u(Z_a+Z_b+2m))$. All factors must be positive. Holding the first point fixed, increasing the second strictly decreases the product for u>0 and strictly increases it for u<0. Hence u=0. This test uses the shell only.

## Sharp small designs

Count distinct events in each state, with a rest reading counting once. Require at least one moving event in each state, no external gain, masses, slope or zero known. An independent Q alone supplies no equation on the unknown slope. With three or fewer events uniqueness of (t,C,m₁,m₂) is impossible at a feasible record. At most one pair exists with no rest in its state. A small change of t retains positive parameters by continuity and two detector values are freely interpolated. Four suffice via (rest,a,b) and one moving event, or three moving events and one moving event. For both detectors as well, at least two distinct readings per state are necessary. Four could then only be 2+2, which can have unique fits, but does not guarantee them. Five in a 3+2 split suffice whenever consistent. These are counts modulo the common r freedom. With both rest references required the minimal identifying design is five. With no 2+2 moving rows and fewer than four events there cannot be exactly two isolated possibilities. At four, cases other than two moving pairs either have a continuum or are unique or empty by the preceding arguments.

In the following 2+2 example each line lists (X,x²,Y) in displayed joule units with L=4.
* State 1 has (1,5,1), (4,32,0).
* State 2 has (1,8,1), (2,18,0).

Here $P_1=(1-t)(1-4t)(1-9t)$ and $P_2=(1-t)(1-2t)(1-10t)$. Their difference is $(1-t)t(16t-1)$. Exactly two fits survive:
$$
(t,C,m_1,m_2)=(0,1,2,7/2),\quad(1/16,1024/315,248/35,408/35).
$$
Each detector interpolates with positive gain. With Q′=1 as a distorted gap the slopes differ, 3/2 and 30/7. The first state predicts rest reading 2 in the first fit. Measuring 2 isolates that fit by the monotone triple. Measuring 1 rejects both by strict order. A stronger negative control is rest 3, still ordered but inconsistent with both fits. With state 2 changed to (1,8,1),(4,44,0), the second polynomial becomes (1−t)(1−4t)(1−12t), so t=0 alone survives even without rest. A further control repeats the first state's gap pair in state 2 with both squared dials doubled. Then P₂=2P₁, impossible at positive reciprocal. Thus four is also the first size permitting exactly two isolated fits and the first permitting full detector recovery modulo scale in a specially chosen design.

## What survives

If $Q'\in(0,L]$ is itself a displayed net gap, $\lambda=(m_2-m_1)(1-tQ')/Q'$. Distorting two absolute levels then subtracting them would be a different model. For separately measured true Q>0, $\lambda=(m_2-m_1)/(rQ)$. A nonzero value needs a scale reference, for example independently knowing both versions of one positive gap fixes r. Equal masses imply zero change, reversed ordering gives negative slope, Q=0 cannot define a ratio. The symmetry $(r,h,ρ,M_i,K)\mapsto(sr,sh,ρ/s,M_i/s,K/s)$ preserves every dial and detector reading. Thus unique t and rρ do not imply their separate gains. One extra simultaneous row can reject the recovered C by giving the wrong squared dial even if the detector still lies on the same display line.
