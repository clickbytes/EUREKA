# R214/F04 · Uniform log-box contact

## Frozen witness and threshold

Use the F03 nominal record: three window ratios $r_i=1$ and union ratio $u=5/2$. Let every positive raw count in a calibrated column lie in the closed multiplicative box $[z_0e^{-\epsilon},z_0e^{\epsilon}]$, with $C=A+B$ imposed exactly. Set $q=e^\epsilon$ and $K=e^{4\epsilon}=q^4$. The projected ratio of any window can range only within $[q^{-2},q^2]$; the union ratio can range within $[(5/2)q^{-2},(5/2)q^2]$. These are the endpoint bounds induced by the A and B count boxes. Calibration can further restrict a particular raw triple, so the endpoint combinations below are checked directly against $C=A+B$.

Under the stipulated exact pair criterion, the best possible upper endpoint is $M_2(r)=2q^2$, while the smallest union ratio is $(5/2)q^{-2}$. The strict upper inequality first becomes possible exactly when
$$
 (5/2)q^{-2}<2q^2 \quad\Longleftrightarrow\quad K>5/4.
$$
At $K=5/4$ the endpoints touch but the criterion requires strict inequality, so this is an unattained threshold: $\epsilon_*=(1/4)\log(5/4)$ is the infimum and no fit exists there. The lower endpoint must also be checked. For equal selected ratios $r=q^2$ and $u=(5/2)q^{-2}$ it requires $r/2<u$, equivalently $K<5$. Thus just above first contact (and throughout $5/4<K<5$) both strict inequalities hold. At $K\ge5$, this particular endpoint choice fails the lower inequality; the upper-contact calculation alone is not a full feasibility decision. The boxes are nested, so for K≥5 the witness at q=6/5 still fits. The [full proof](../../papers/P105/paper.tex) uses both directional extrema. Feasibility persists for every larger width: once $K\ge5/2$, the ratio value $r=u=1$ lies in both projected boxes and satisfies $1/2<1<2$. The full positive-width result is precisely $K>5/4$, with no fit at equality.

## Exact rational raw columns above threshold

Take $q=6/5$ (so $K=q^4=1296/625>5/4$ and $K<5$). The three window columns are each $(A,B,C)=(5/6,6/5,61/30)$, and the union column is $(6/5,25/12,197/60)$. They satisfy $C=A+B$ exactly and lie in the closed $q$-boxes around nominal window $(1,1,2)$ and union $(1,5/2,7/2)$ respectively. Their ratios are $r_i=36/25$ and $u=125/72$. Exact endpoint checks give
$$
 1/M_2(25/36,25/36,25/36)=18/25 < 125/72 < 72/25=M_2(36/25,36/25,36/25).
$$
The projected exact criterion therefore admits the perturbed ratio record. This witness demonstrates loss of separation above threshold while preserving calibration in every raw column. It does not by itself assert that arbitrary independently chosen raw columns can be assembled into one event-set decomposition; that is the scope of the exact feasibility criterion assumed in this review.

For the nominal special case $u=2$, the same endpoint comparison gives $2q^{-2}<2q^2$ for every $q>1$. Its threshold is zero as an infimum and is not attained: at $q=1$, the strict pair upper bound is $2<2$ and fails. Thus the zero-threshold $u=2$ contact and positive-threshold frozen $u=5/2$ contact are distinct cases.

## Calibration-loss control

At $q=6/5$, the triple $(A,B,C)=(5/6,6/5,2)$ lies in the coordinatewise window box but fails $C=A+B$. A procedure that projects all three coordinates independently and then treats their derived ratios as free would admit this off-plane record. Keep the sum constraint during projection; raw count intervals do not authorize variation of a derived ratio independently of its shared counts.

The first sketch treated an arbitrary positive width around u=2 as if a fixed finite-width example worked at every smaller width. This was invalid. The threshold proof above uses the varying endpoints near contact. The [coordinator check](check.py) also recovers the six positive pieces and four gains for the q=6/5 example.

## Reproduction

Run `python experiments/R214/tolerance.py` from the repository root. It uses exact `fractions.Fraction` arithmetic for the rational above-threshold boxes, calibration checks, the off-plane control and both strict interval endpoints. Exponential/log notation is used only for the threshold derivation, not for the rational witness.
