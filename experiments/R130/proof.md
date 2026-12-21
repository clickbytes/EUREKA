# R130 proof · Identifiability in an integrated process-clock network

## Model and boundary

Use the conditional integrated-share form in P022/F04 for one lab with $n$ processes (rows) and $m$ complete trips (columns):

$$C_{ij}=b_iT_j+(1-b_i)\tau_j,\qquad 0\le b_i\le1,\quad T_j\ge\tau_j>0.$$

The shares are stable across trips. The records $C_{ij}$ and both trip times have units of seconds. No absolute lab time or proper time is supplied. This is a declared model, not an identification theorem for arbitrary clocks. P022/F04 is conditional on its continuum integration premise.

Set $D_j=T_j-\tau_j\ge0$. Then

$$C_{ij}=\tau_j+b_iD_j.$$

## Exact feasibility and share geometry

Subtract a reference process, process 1:

$$X_{ij}=C_{ij}-C_{1j}=(b_i-b_1)D_j,\quad i=2,\ldots,n.$$

Consequently, $X$ has rank at most one. A stronger order condition is also necessary: all nonzero columns of $X$ must be nonnegative multiples of one vector, since every trip gap $D_j$ is nonnegative. Rank one alone is insufficient. For example, with positive readings $C=((1,2),(2,1))$, the difference row is $(1,-1)$; its direction reverses between trips, which no fixed share difference times two nonnegative gaps can produce.

These conditions plus positive readings are sufficient. If $X$ has rank one with all nonzero columns on the same ray, write $X_{ij}=u_i v_j$ with $v_j\ge0$ and append $u_1=0$. Let $u_- = \min_i u_i$ and $u_+ = \max_i u_i$. For a nonzero matrix, choose

$$b_i=\frac{u_i-u_-}{u_+-u_-},\quad D_j=(u_+-u_-)v_j,\quad \tau_j=C_{rj},\quad T_j=\tau_j+D_j,$$

where $r$ is a row attaining $u_-$. Since $v_j\ge0$, that row is the common minimum of column $j$, so the construction reproduces every reading. Positive observed durations give $\tau_j>0$; also $T_j\ge\tau_j$. In the rank-zero case choose $D_j=0$ and $\tau_j=T_j=C_{1j}$. Thus complete positive data are feasible exactly when their differenced matrix has rank at most one and, in the nonzero case, its columns have a consistent nonnegative direction.

For rank one, the normalized row geometry $(u_i-u_-)/(u_+-u_-)$ is determined by the records. Any rank-one factorization is unique up to positive rescaling, which cancels in this normalization. Absolute shares are not determined. If $X=0$, even normalized share geometry is unavailable: equal rows imply equal shares only when some $D_j>0$.

## The remaining affine freedom

For any $\alpha>0$ and real $\beta$, transform

$$b_i'=\alpha b_i+\beta,\quad D_j'=D_j/\alpha,\quad
\tau_j'=\tau_j-\beta D_j/\alpha,\quad
T_j'=\tau_j+(1-\beta)D_j/\alpha.$$

Direct substitution gives $\tau_j'+b_i'D_j'=\tau_j+b_iD_j=C_{ij}$. This two-parameter affine gauge is admissible only when all transformed shares lie in $[0,1]$, all $\tau_j'>0$, and $D_j'\ge0$. Endpoint constraints can restrict the gauge or make an anchor inconsistent; they do not supply a calibration by themselves.

One calibrated share imposes one equation on $\alpha,\beta$ and generically leaves one degree of freedom, possibly restricted by the endpoints. Two calibrated shares at distinct normalized positions determine both parameters:

$$\alpha=\frac{b_s^*-b_r^*}{u_s-u_r},\qquad \beta=b_r^*-\alpha u_r.$$

The result is feasible only if $\alpha>0$ and all share and time bounds pass. Then $D_j$, $\tau_j$ and $T_j$ are reconstructed from the factorization and the anchored share. As another anchor, a fully calibrated pair $(T_j,\tau_j)$ on a trip with $D_j>0$ fixes both gauge parameters: preserving $\tau_j$ forces $\beta=0$, and preserving $T_j$ then forces $\alpha=1$. One endpoint time alone leaves one parameter generically. A trip with $D_j=0$ cannot calibrate share scale.

## Degeneracies and exact controls

- If every $T_j=\tau_j$, then $D_j=0$ and all clocks read $C_{ij}=\tau_j$. No share is identified, regardless of the number of trips.
- Equal rows imply equal shares if at least one trip has positive gap. With zero gaps only, equal rows do not imply equal shares.
- Equal positive gaps across trips repeat the same differenced column. They preserve share ordering but do not add an independent trip contrast.
- Row and column permutations preserve feasibility and move the corresponding share and trip labels with them.
- Incomplete records are outside the complete-network model. Positive rank-two differences or a sign reversal across trip gaps are infeasible even when every reading is positive.
- P016/F01 motivates the distinction between an observation factorization and a target that is constant on its fibres. The present matrix factorization alone does not identify absolute shares or times.

The exact rational check uses $b=(1/4,1/2,3/4)$ and trips $(T,\tau)=((10,8),(14,10))$ seconds. The record is

$$C=\begin{pmatrix}17/2&11\\9&12\\19/2&13\end{pmatrix}.$$

It has rank-one differences and normalized share geometry $(0,1/2,1)$. The nonidentity gauge $(\alpha,\beta)=(1/2,1/4)$ produces shares $(3/8,1/2,5/8)$ and trip pairs $(11,7),(16,8)$ with exactly the same data. The middle share remains calibrated, showing that one share anchor is insufficient. Two distinct share anchors fix the gauge. The check also covers zero gaps, repeated positive gaps, permutations, missing cells, a rank-two matrix, a sign-reversal matrix and nonpositive readings.

## Scope and pinned context

P022/F04 supplies a conditional integrated-share formula; the two trip durations here are abstract model variables, not measured durations. P067/F05 is an affine-gauge comparison for a different response model and is not substituted as a proof of this clock model. P019/F03 concerns extrema for one bounded-acceleration trip and does not provide missing network anchors. P071/F03 is conditional on its own root-selection assumptions. The pinned time-matters D1-068 source is a first-order rate matrix for a specified quantum walk, not this integrated record model. The pinned SIRA context distinguishes a matter-inferred static rate from a directly calibrated clock rate and relies on its own equilibrium and equivalence assumptions. No external time is introduced. No physical clock network, detector, fit, simulation or novelty claim is included.
