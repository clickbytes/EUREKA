# R561 · Profile uncertainty around the all-frequency gate conjecture

Executed the committed plan at EUREKA `f8aee60aead5e69567b57982bde467b45ae1ccef`, branch `research/R549-four-gates`. The protocol is `PLAN.md` (E-518). No other repository files were changed. The relevant predecessor definitions are R554@`f8aee60` (contrast definitions and positive regular point model), R555 (common relative gate law), R558 (moment interpretation), and the R559 plan at this same commit. Read-only physical context is STO `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. The first execution left feedback open. The completion uses R559 at c811aa6 and R560 at 040a117.

## Premises, symbols and scope

Use the conditional regular matter-era response at proper times `jT`, `j=1,...,4`, with `T>0`, `p=ωT>0`, one common additive zero `b`, and dimensionless readings and calibrated amplitudes. For point gates, `y_j=b+A sin²(jp)/j²`, `A>0`. For the common finite gate law from R555, let `r=t/(jT)` have a normalized nonnegative law `w` supported on `[1−h,1+h]`, `0≤h<1`; then

`y_j=b+A ∫ sin²(jpr)/(j²r²) dw(r)`.

The R554 raw contrasts are `d0=y1−y2`, `d1=3d0/2−9(y1−y3)/16`, and `d2=(y1−y4)/4−5d0/4+2d1`. For a point gate, direct double/triple/quadruple-angle identities give `d_k=A z^(k+2)`, `z=sin²p`, `k=0,1,2`; hence `d1/d0=z` only when `d0>0`. For a common profile, R555 instead gives `d_k=A∫r⁻² sin^(4+2k)(pr)dw`; normalizing by `d0` makes `d1/d0` the mean of `sin²(pr)` under the positive measure proportional to `r⁻²sin⁴(pr)dw`. Zero `d0` is a dark/zero-response branch and cannot be normalized.

The R561 plan’s density `r²/Z dr` is a known positive reference gate. It induces the weighted phase measure above after multiplication by `r⁻²sin⁴(pr)`. Thus its mean depends on p and the interval endpoints; it is not the unweighted mean of `sin²x`. A threshold statement about reaching `z=3/4` needs an explicit map from the gate interval to phase and control of the weighting. The conjecture “reaches `z=3/4` ⇒ mean > 1/2” is not established by the trigonometric identity alone.

## BF1 · Correction after the open attempt

The original record at 5ce0c87 correctly stated the problem with independent profiles and left BF2–BF5 incomplete. It incorrectly discounted the interval lemma because of the gate weighting. [R559](../R559/NOTES.md) at c811aa6 cancels the $r^{-2}$ envelope against the exact reference density. This [prior attempt](https://github.com/clickbytes/EUREKA/blob/5ce0c87/experiments/R561/NOTES.md) is superseded. The proof here works on arithmetic calibrated squares, including signed clock sensitivity after it has been divided out.

**A sufficient calibration statement.** Take $h=1/1000$, $dw_0=r^2dr/Z_h$ on $[1-h,1+h]$ with $Z_h=2h(1+h^2/3)$. Let every actual relative weight be $dw_j=(1+u_j)dw_0$ with $|u_j|\le\rho=10^{-9}$ and $\int u_j\,dw_0=0$ separately. Let the competing field have arbitrary $p>0$, any strength $F\ge0$ and a free constant zero. Its reference contrast is

$$d_0^*=F\frac{\langle\sin^4(pr)\rangle_{\rm uniform}}{1+h^2/3}.$$

Every one of its four arithmetic readings moves by at most $d_0^*/500$ under those four independent density perturbations. This includes candidate uncertainty at unbounded frequency and amplitude. It is an intentionally conservative sufficient tolerance.

## BF2 · Below half a cycle

For $0<p\le\pi/2$ and $0<h\le1/1000$, $\sin(pr)\ge pr/2$ since $pr<\sqrt3$. For $g_j=\sin^2(jpr)/(jr)^2$ use

$$0\le p^2-g_j\le j^2p^4 r^2/3.$$

Indeed $1-\operatorname{sinc} x\le x^2/6$ by the cosine integral and $|1+\operatorname{sinc} x|\le2$. Each gate is normalized. Subtract the same constant $p^2$ inside its mismatch integral. The error is then bounded by $F\rho\,16p^4(1+h)^2/3$. Meanwhile $d_0^*\ge F p^4(1-h)^2/16$ by positivity in the original normalized measure. The error is therefore smaller than $100\rho\, d_0^*$ at the specified h, with the factor $p^4$ cancelling **before** the small-frequency limit. F zero makes the inequality trivial.

## BF3 · All higher frequencies

At $p\ge\pi/2$ use $g_j\le g_1$ and write $z=\sin^2(pr)$. Then

$$|\Delta y_j|\le F\rho\frac{\langle z\rangle_{\rm uniform}}{1+h^2/3}
\le\frac{\rho}{\langle z\rangle_{\rm uniform}}d_0^*.$$

The second inequality follows from $\langle z^2\rangle\ge\langle z\rangle^2$. The denominator is positive on every gate of positive length. The unweighted phase mean across length $L=2ph$ is bounded below by $(1-|\sin L|/L)/2$. For $L\le1$ this is at least $L^2/16$ by the sine series and hence exceeds $9h^2/16$ since $L\ge\pi h$. For $L\ge1$ it is at least $1/16$ as in [R560](../R560/NOTES.md). Thus the relative bound is at most $16\rho/(9h^2)<1/500$. This removes the unobservable competitor strength. The nonzero gate width regularizes the sampling nulls. The proof supplies no uniform positive density tolerance as h tends to zero with the chosen estimate.

## BF4 · A perturbed experiment

Use the positive reference pair and the **arithmetic** square response of R560. Permit different admissible densities under each explanation. The true two-mode record differs from its point control by at most $10^{-6}A$ for the reference shape. Changing the four densities adds at most $\rho (513/512) A/(1-h)^2<10^{-6}A$. With two closed per-hypothesis budgets $A/40000$ in calibrated square units, any competitor's actual ideal record must sit within $52 A/10^6$ of the true point levels up to a common zero. If that occurred, the first two readings would force

$$(1-2/500)d_0^*\le A(3/512+104/10^6),\qquad d_0^*<7A/1000.$$

The competing **reference-profile** record would be within $(52/10^6+7/500000)A<A/10000$ of the point center record. The two signs in [R560 BE3](../R560/NOTES.md) preclude this. A vanishing competing strength gives $d_0^*=0$ and fails the first contrast directly. Additional joint uncertainties in the gain, gate domain or source evolution are outside this certificate.

## BF5 · Why small timing shifts alone can fail

A common constant positive gain rescales all calibrated contrasts, and a common additive bias cancels. Relative density error assumes a shared support in the relative coordinate. A bound on timestamps alone does not imply it, even at arbitrarily small h.

For instance center four intended gates on a node p = π of a single regular field. At any positive h take $0<\ell\le\min(h,1/16)$. The functions $g_j(1+v)$ vanish at v zero and are positive at $\ell$ for $j=1,\ldots,4$. For any finite positive target vector U take $F>\max_j U_j/g_j(1+\ell)$. For every j there is a $v_j\in(0,\ell)$ giving $F g_j(1+v_j)=U_j$ by continuity. Positive-width realizations use two narrow subintervals near each of the low and high values, with the convex fraction making the average $U_j$. A free zero can shift any finite record into this positive orthant. The witness exploits a fit with unknown, independently movable supports and unbounded competing amplitude. It does not imitate an arbitrary record with a known common profile. It demonstrates the danger of timing windows alone.

The boundary at one common fractional duration, the reference density and the signed boxes are mathematical apparatus assumptions. Directly averaging the log of a fractional square adds a further nonlinearity. The R560 BE4 proof uses a common profile in the first two **log** ratios. Extending the density uncertainty to that order of averaging remains a separate question.

[Plan](PLAN.md) · [Initial and final run](RUN-001.md) · [Final symbolic controls](results.txt) · [Review](review.md)

### Response to the [cross-study challenge](review-2.md)

For a competing positive strength the BF2–3 uniform radius is $c_* d_0^*$ per **original row**, $c_*=1/500$. It costs $2c_*d_0^*$ in the primary difference, $3c_*d_0^*$ in d1, $4c_*d_0^*$ in d2 and $4c_*d_0^*,7c_*d_0^*$ for the two decision signs after retaining the shared raw weights. The coordinator used the same first **and** second rows to bound $d_0^*$ in BF4 and then the original four levels to bound both signs. The comparator can therefore spend its entire budget jointly. In A units even the looser final cap $1/10000$ leaves
$$3/2048-4/10000>1/2000,qquad 21/16384-7/10000>1/2000.$$
The error boxes are closed. The strict positive gaps reject the hypothesis even at the boundary. Trigonometric coverage uses the unweighted phase integral with strictly positive lower average on every nonempty support, and subtracts a constant separately within each normalized gate in BF2. Such a proof does not transfer independent slope fits or variations of the sampling origin. The all-phase quantifier applies to the competing field with the regular origin. The producing pair is the fixed example.
