# R556 · An exact distance to one regular mass and a finite exposure budget

E-513 · [Plan](PLAN.md) · [Run](RUN-001.md) · [Exact check](check.py) · [Review](review.md)

For a specified record of two regular modes the distance to the entire single-mass family in the maximum reading norm is $A(\sqrt{185}-13)/128$. With finite exposures and closed errors we can still exclude one regular frequency throughout a continuous first band. The calibration zero and candidate amplitude stay free. We give separate proofs for point readings and for averaged clocks.

## BA1 · The observed quantities

Use the [R554](../R554/NOTES.md) positive response, common matter background, known proper-time origin and regular initial state. EUREKA inputs through aee944a. All comparisons use dimensionless calibrated readings in one frame. Clock offsets may differ between hypotheses. Write $Y=b\mathbf1+A Y_*$, where

$$Y_*=(1/3,5/24,1/9,5/96)^T.$$

This record follows from phases $\pi/6,\pi/3$ and coefficients $A,A/9$ at times $jT$ with $A>0$. The coordinates of a record are

$$
\begin{pmatrix}d_0\\d_1\\d_2\end{pmatrix}=
D Y,\qquad
D=\frac1{16}
\begin{pmatrix}16&-16&0&0\\15&-24&9&0\\14&-28&18&-4\end{pmatrix}.
$$

With $a=A/8$ the true coordinates are $a(1,1/2,5/16)^T$. The signed clock response is divided by its independently known nonzero sensitivity before applying these rows in the log-square model. The same b is removed across all four gates.

## BA2 · A signed residual with shared errors

For fixed real q define

$$L_q(Y)=d_2-2q d_1+q^2 d_0.$$

For positive point mixtures $L_q=\sum_i A_i z_i^2(z_i-q)^2$. A single square at z gives $L_z=0$. At q = 1/2 the four direct weights are $(3,-8,9,-4)/16$ and $L_{1/2}(Y)=A/128$. Each reading enters once with its combined sign. An absolute reading error at most e changes this residual by at most $3e/2$. This is attained by the sign pattern $(+,-,+,-)$ when the error box has no additional restrictions. Closed errors under **two** explanations can move one ideal vector relative to the other by $2e$. This rule also covers physical correlations within the box. A constant shift cancels exactly.

## BA3 · Finite exposures and a full interval

At each $jT$ use a nonnegative normalized gate, expressed as a probability law for $r=t/(jT)$ on $[1-h,1+h]$ with $h=1/1000$. Within a candidate explanation use the same normalized **relative** law for each j. The generating two modes can use a different law. Competitors have $0<p=\omega T\le\pi/2$, arbitrary nonnegative signal coefficient and free constant. This is a fixed band of proper-time frequencies.

First consider an averaged square. For any allowed positive profile the true square differs in each row from the point signal by at most

$$
A\left(\frac{10}{9}[(1-h)^{-2}-1]+(\pi/6+\pi/27)h\right)<\frac{3A}{1000}.
$$

Indeed $|\sin^2(jpr)-\sin^2(jp)|\le jp h$. Apply the radial envelope difference to the sine squared at r and bound $1/j$ by one. This true bound holds even if the true profiles differ across j. It also bounds the geometric mean of the positive scale after subtracting its constant baseline, since it holds throughout each gate.

For a competing square of amplitude F, the same exposure law across j gives [the R555 moments](../R555/NOTES.md)

$$d_i=F\int z(r)^{2+i}r^{-2}\,dw(r),\qquad z(r)=\sin^2(pr).$$

Write $P=11/7>\pi/2$. For a single frequency at nonzero $d_0$ choose $q=\sin^2p$. The inequalities $|z(r)-q|\le ph$ and $L_{1/2}=d_0[\operatorname{Var}(z)+(\mathbb E z-1/2)^2]$ show why a **lower** bound on $L_{1/2}$ alone cannot exclude all phases. We must also constrain the mean. This step is essential.

For any arithmetic record within $\delta A$ per reading of the point center up to a common zero, put $D_i=d_i/A$. Then

$$D_0\in[1/8-2\delta,1/8+2\delta],\quad
|D_1-D_0/2|\le2\delta,\qquad L_{1/2}/A\ge1/128-3\delta/2.$$

For the middle bound the coefficient row is $(7,-16,9,0)/16$. Consequently a single mass must obey

$$
\frac1{128}-\frac32\delta\le (Ph)^2(1/8+2\delta)+\frac{4\delta^2}{1/8-2\delta},\qquad \delta<1/16 .
$$

This necessary inequality **fails** already at $\delta=81/20000=0.00405$, where the difference between the two sides exceeds $1/1000$. A constant signal also fails the first interval. For the log quadratic take per-reading uncertainty at most $A/2000$ under each hypothesis after calibration. Each common record then needs an arithmetic candidate within $3A/1000+2A/2000=0.004 A$, covered by the stricter calculation. No scan over frequency was used.

## BA4 · Exact point threshold and a least distinguishable competitor

For point readings only, let $s=(1,-1,1,-1)^T$. Moving the true vector by $-e s$ changes its moments to $(a-2e,a/2-3e,5a/16-4e)$ since $Ds=(2,3,4)^T$. A vanishing determinant requires

$$a^2/16-(13/8)ae-e^2=0.$$

The positive root is $e_*=A(\sqrt{185}-13)/128$. At this displacement

$$q_*=\frac{a/2-3e_*}{a-2e_*}=\frac{27-\sqrt{185}}{32}\in(2/5,1/2).$$

[R554](../R554/NOTES.md) supplies a positive one-field solution with $p_*=\arcsin\sqrt{q_*}$, amplitude $(a-2e_*)/q_*^2$ and a free zero. Its distance is exactly $e_*$. For a competing point record at distance $e\le e_*$ the moments first imply $d'_0>0$ and

$$0<q'=d'_1/d'_0\le\frac{a/2+3e}{a-2e}<7/10,$$

since $e_*/a<1/25$. On this entire range the row $L_q$ has signs $(+,-,+,-)$. Its four entries are

$$7/8-15q/8+q^2,\quad-7/4+3q-q^2,\quad9(1-q)/8,\quad-1/4.$$

The first two are respectively decreasing and increasing up to 7/10, with unchanged signs at that endpoint. Therefore $Y-e s$ minimizes $L_q$ over the whole reading box simultaneously at **every relevant q**. At $e=e_*$ its value is $(a-2e_*)(q-q_*)^2$. At smaller e it is strictly larger for every q because the fourth coefficient is nonzero. This contradicts $L_{q'}=0$ for any closer single-mode record. At equality the constructed record is feasible. Point data with two equal per-hypothesis budgets can therefore be separated for all errors exactly when $2\epsilon<e_*$, provided the alternative admits $p_*$. At equality use the midpoint of the two ideal records. A restricted frequency band omitting that phase may improve separation.

## BA5 · Finite logs and scales

The fractional calibrated point law is $Y=Y_0+k\ln(1+S)$ with $S\ge0$. Use $S=\sum A_i \sin^2(jp_i r)/(jr)^2$ at the true epochs. For $0<A\le1/2000$ and per-side absolute clock errors $|k|A/2400$ the difference between two compatible ideal **exponentiated** records after dividing by the true baseline is below $A/1000$. Indeed the true positive ratio is bounded by $1+(10A/9)/(1-h)^2<1.01$ and $e^x-1\le x/(1-x)$ for $0\le x<1$ with $x=A/1200$. The competing positive gain and zero become a common factor absorbed into its amplitude and its free constant. This uses the same fixed signed sensitivity k on both sides. With integrated positive scales one immediately obtains the arithmetic model of BA3.

Averaging the log itself needs more care because separate representative points may break the common profile. Let $V$ lie between positive endpoints l and u over one gate. Its arithmetic mean minus its geometric mean is in $[0,(\sqrt u-\sqrt l)^2]$. To verify the upper end, $(V-l)(u-V)\ge0$ gives $V+lu/V\le l+u$. The geometric mean dominates the harmonic mean by concavity of log applied to $1/V$. The arithmetic mean is at most $l+u-lu/\operatorname{HM}$. Subtract the harmonic mean and use $x+lu/x\ge2\sqrt{lu}$.

With a free positive candidate baseline B after division by the true baseline, take $V_j=B[1+F(\sin(jpr)/(jr))^2]$. The arithmetic mean minus the transformed log gate is $J_j\ge0$. Use

$$\left|\frac{d}{dr}\frac{\sin(jpr)}{jr}\right|\le j p^2/2$$

by differentiating $p\int_0^1\cos(jprx)dx$. The square root of $V_j$ is a vector norm with coordinates $(\sqrt B,\sqrt{BF}\sin(jpr)/(jr))$. Its range is bounded by $\sqrt{BF}\,jp^2 h$. Thus $J_j\le BF j^2 p^4 h^2$. On this band $\sin(pr)\ge pr/2$ by $\sin x\ge x-x^3/6$ up to $x=(11/7)(1+h)<\sqrt3$. For the candidate arithmetic contrast this yields $d_0\ge BF p^4(1-h)^2/16$. Consequently

$$0\le J_j\le j^2\eta d_0,\qquad \eta=16h^2/(1-h)^2<17/10^6.$$

This controls **arbitrarily large** competing amplitudes. The log-gate candidate's transformed first difference equals $d_0-J_1+J_2\ge(1-\eta)d_0$. The true point comparison and the log error allowance bound that difference by $(1/8+2\cdot0.004)A$. Hence $d_0<7A/50$, including the node branch. Each $J_j< A/20000$. This gives the BA3 discrepancy $\delta A\le(0.003+0.001+0.00005)A$ for the candidate arithmetic record, including noncommuting exposure. The strict exclusion holds again.

The log quadratic, fractional law and gate law are specified separately. Changing sensitivity, timing calibration, shifted origins, incoherent composition and negative shifts outside the admitted domain remain open sources of ambiguity. Both durations and required accuracy scale with the chosen illustrative model. [R557](../R557/NOTES.md) translates the proper-time epochs. No instrument performance is asserted.
