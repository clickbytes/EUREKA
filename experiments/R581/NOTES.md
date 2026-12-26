# R581 · What two fixed-composition masses read at a finite shift

E-538 · [Protocol](PLAN.md) · [Run record](RUN-001.md) · [Exact controls](check.py) · [Output](results.txt) · [Independent audit](review.md)

**Fixed mass coefficients imply a fractional linear ratio. The log sensitivity can vary within an exposure even when the coefficients stay fixed.** A calibrated point recovers the fractional scale shift if the reference fractions differ. At positive exposure duration the order of the instrument operations changes what that inverse recovers.

## BZ1 · What is compared at one proper time?

Use the [S2 and N12 input](../R546/NOTES.md) pinned at STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, docs/theory.md lines 68 and 159. EUREKA inputs through da20c7f. Use proper time t on one common clock, positive mass scales $v,\Lambda$ in the same mass units and $R=v/\Lambda$. Select one common reference state $R_*>0$ at the field origin. It may require an independent calibration if no observed epoch is at that state. Take $m_i=a_i\Lambda+b_i v$ with dimensionless constant nonnegative coefficients and strictly positive reference masses. Let

$$
p=\frac{b_A R_*}{a_A+b_A R_*},\qquad
q=\frac{b_B R_*}{a_B+b_B R_*},\qquad
d=p-q,\qquad S=R/R_*-1 .
$$

These are **reference** shares in $[0,1]$. At a single proper event form

$$
K(S)=\frac{(m_A/m_B)(t)}{(m_A/m_B)_*}
     =\frac{1+pS}{1+qS},\qquad K-1=\frac{dS}{1+qS}.
$$

Each mass individually picks up the common factor $\Lambda(t)/\Lambda_*$, which cancels before any exposure. The identification of an observed clock ratio with this normalized mass ratio is a separate instrument premise. Fix all other responses or include their uncertainty in the calibrated levels.

For the positive fractional branch set $S=C\phi^2/(2M^2)$ with $C\ge0$, M a fixed mass and the field in matching units. Following [R554](../R554/NOTES.md), take the conditional regular matter solution $\phi=\phi_{\rm ini}\sin(\omega t)/(\omega t)$, $H=2/(3t)$, $t>0$, proper angular frequency $\omega>0$ in inverse time. The full phase $\omega t$ runs over the entire admitted interval with the same extrapolated origin. No node, turn or phase wrap is removed. For zero frequency the regular continuation is constant and degenerate with a free zero. Independent positive squares may add in S only under an additional no-cross-term hypothesis. In the alternate log convention of R546 replace the **fractional input** to K by $\exp(C\phi^2/(2M^2))-1$. Interpreting a shift of v as this shift in $v/\Lambda$ requires fixing the other scale or giving its response. None of these assignments follows from the S2 differential alone.

## BZ2 · Finite contrast and two distinct gains

The running share of material A is $p(1+S)/(1+pS)$ and likewise for B with q. Their difference gives the S2 log gain

$$
\frac{d\ln K}{d\ln R}
=\frac{d(1+S)}{D(S)},\qquad D(S)=(1+pS)(1+qS).
$$

The derivative in the fractional coordinate is $d/D(S)$. In particular the log contrast is **not generally** $d\ln(1+S)$. For $d\ne0$ use the dimensionless response

$$
F(S)=\frac{\ln(1+pS)-\ln(1+qS)}{d},\quad
F'=\frac{1}{D(S)},\qquad
F''=-\frac{p+q+2pqS}{D(S)^2}.
$$

The sign of d fixes the order of raw ratios, while the normalized response increases at either sign. Differentiating $\ln(1+xS)$ in x gives

$$F(S)=\int_0^1\frac{S\,d\theta}{1+(q+\theta d)S}.$$

For $S\ge0$, $(1+S)^{-2}\le F'\le1$ and $S/(1+S)\le F(S)\le S$. The origin has $K=1$, $F=0$, $F'=1$. At $(p,q)=(1,0)$ the normalized law becomes $\ln(1+S)$. Reversing the masses preserves F and inverts K. The algebra of K extends to $-1<S<0$ with positive mass factors. The positive-driver bounds here assume $S\ge0$.

## BZ3 · Invert an independently resolved point

For a resolved corrected ratio z the inverse and the exact local prices are

$$
I(z)=\frac{z-1}{p-qz},\quad
I'(z)=\frac{d}{(p-qz)^2},\qquad
\frac{dS}{d\ln z}=\frac{D(S)}d\quad(z=K(S)).
$$

The finite positive branch for $d>0$ has $1\le z<p/q$ if $q>0$ and $1\le z<\infty$ at $q=0$. For $d<0$ it has $p/q<z\le1$, including a lower open endpoint of zero if $p=0$. The saturation endpoint is unattainable at finite S. For a closed ratio error interval intersect this range with $[\widehat z-e,\widehat z+e]$. An empty intersection rejects the stated point hypotheses. Map both ends through I and sort them, keeping an infinite upper limit when the interval approaches saturation. A supplied physical cap $S\le B$ instead gives the closed image with endpoints $1,K(B)$. For distinct admissible finite levels the exact cost is

$$
|I(z_2)-I(z_1)|=
\frac{|d|\,|z_2-z_1|}{|p-qz_1|\,|p-qz_2|}.
$$

On the capped branch, $\lvert p-qK(S)\rvert=|d|/(1+qS)$ bounds this by $(1+qB)^2|z_2-z_1|/|d|$. A closed raw log interval can instead be exponentiated before inversion. Its width in S is bounded by $D(B)$ times its log width divided by $|d|$. Thus a small separation of reference shares is costly even close to a dark point.

This inversion requires a removed baseline. Write the actual point log as $Y(t)=b+ct+\ln K(S(t))$, with b dimensionless, c an inverse proper time and an independent free pair per rival. For a known baseline use $z=e^{Y-b-ct}$. With a free line any single level can instead be fitted by adjusting b. A measured reference at $S_r\ne0$ reports $K(S)/K(S_r)$ after baseline correction. Recovering a field-origin ratio in this convention needs the extra factor $K(S_r)$. A dark node gives a zero response at that instant even for a nonzero underlying field.

## BZ4 · Average in the stated order

Use ordered compact proper-time windows with normalized nonnegative measures $G_j$. Write $L(t)=(b+ct)/d+F(S(t))$ for the calibrated point log. The following two calibrated reported levels have different meanings.

| Acquisition | Reading in calibrated units |
|---|---|
| Average the log | $G_j[L]$ |
| Average the positive ratio and then take its log | $d^{-1}\ln G_j[e^{d L}]$ |

The direct raw ratio mean is $G_j[e^{b+ct}K(S)]$, positive and available from the second reading by exponentiation with d. Its comparator uses the identical operation on a trial baseline. For either sign of nonzero d the two calibrated maps preserve pointwise order and constant addition. At negative d the inner exponential and outer division both reverse order. A common translated profile maps an affine comparator to a line in the translation coordinates. With varying shapes use the actual row images as in [R578](../R578/NOTES.md). Pointwise tolerance and calibration must be expressed in the same reported units. Raw log half-widths scale by $1/|d|$ in normalized units. A raw ratio box needs its own positive-domain log conversion.

With the affine baseline known, the arithmetic branch after subtraction gives $G_j[F(S)]$. Strict concavity implies $F^{-1}(G_j[F(S)])\le G_j[S]$, strictly for a nonconstant S on positive weight. For the ratio branch divide the raw mean by $G_j[e^{b+ct}]$ first. The resulting level is $E_c K(S)$ with weights proportional to $e^{ct}dG_j$. Exact inversion gives

$$
I(E_c K(S))=\frac{E_c[S/(1+qS)]}{E_c[1/(1+qS)]}\le E_c S.
$$

The inequality follows from the nonpositive covariance with the decreasing denominator weight. Equality holds for $q=0$ or constant S almost everywhere. A free trial slope changes the tilted measure. Even the direct finite ratio mean generally recovers a weighted square proxy. A ratio of separately averaged masses would have an additional common-scale weighting and is a third operation.

For an algebraic control use two equal atoms at $S=0,4$, $p=3/4$, $q=1/4$ and zero drift. The ratios are 1 and 2. The geometric mean, arithmetic ratio mean and ratio of mean normalized masses at constant $\Lambda$ are $\sqrt2,3/2,5/3$ respectively. The middle one inverts to $4/3$, whereas the arithmetic shift is 2. An exponential baseline weight ratio of three changes the corrected mean ratio to $7/4$. Swapping the two mass labels before the mean gives $3/4$ instead of the reciprocal $2/3$ of the former arithmetic mean. This control concerns exposure algebra alone.

If the underlying coefficients change, a varying share can mimic a different shift. Holding the normalized intercepts of the affine mass factors at one, $(p,q,S)=(3/4,1/4,1)$ and $(11/20,1/4,2)$ both give $7/5$. These are two different calibrations. Changing the running shares required by BZ2 at fixed coefficients is already included in the formula. Varying the reference coefficients by row introduces additional inputs. No four-row interpolation or five-row crossing claim is inferred from this calibration alone.

## BZ5 · What remains hidden even with calibrated levels?

At $p=q$ the ratio is one for every field. The derivative-limit formula $\lim_{p\to q}F(S)=S/(1+qS)$ is a formal change of composition at fixed S. A dark ratio at equal fractions supplies no such measurement. An unknown pair of shares has its own alias, since $(p,q,S)\mapsto(p/h,q/h,hS)$ preserves K at every time for $h\ge1$. Calibrating the reference shares removes this freedom.

Even with known p and q, the transformation

$$
\phi_{\rm ini}\mapsto h\phi_{\rm ini},\qquad C\mapsto C/h^2,\qquad h>0
$$

preserves the full conditional signal at every proper time, hence both acquisition orders, all phases and the entire family of point inversions. At zero C or zero initial amplitude every phase is dark. The field sign is also lost. Separating a coupling from its initial amplitude requires another scale input such as a calibrated independent envelope at fixed frequency on the same dynamical branch. An externally imposed energy history could restrict this rescaling. No energy history, material coefficients or laboratory resolving power are measured here.
