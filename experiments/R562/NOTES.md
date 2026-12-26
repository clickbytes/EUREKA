# R562 · Local-span comparison of one and two regular matter-era modes

E-519 · Session 75 · 26 December 2026 · Conditional analytical result. Executed from EUREKA commit `f8aee60aead5e69567b57982bde467b45ae1ccef`; plan committed there. Inputs: R511 source context `3951ac19d2d22c899bab311dbb90b50f525e0a7d`, R512 at the same context, R513 source context `81a66e6`, R557 regular-mode derivation `d8c99aa411f282c1d148d13883b245bd46550c8c`; STO is motivation only, pinned `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. No observations or new data.

## Scope and physical units

R511 assumes a homogeneous source-free scalar in cosmological proper time, (H=2/(3t)), positive constant (omega^2), and a dimensionless calibrated square response with free additive clock zero. R557 gives the regular solution (x(t)=Ksin(omega t)/t). For a single mode the measured dimensionless response can therefore be written

\[
y(t)=b+C\frac{\sin^2(\omega t)}{t^2},\qquad [b]=[y]=1,\quad [C]={\rm s}^2,\quad [t]={\rm s},\quad [\omega]={\rm s}^{-1}.
\]

For two independent incoherently added regular modes, (C_i\ge0),
\[
y_2(t)=b+\sum_{i=1}^2 C_i\frac{\sin^2(\omega_i t)}{t^2}.
\]
The dimensionless cadence coefficients used in R557 are (A_i=C_i/T^2) at (t=jT). The R513 normalization (U_i=N_i/(2\omega_i^2)) is dimensionless when its conditional (N_i\) has units s(^{-2}); identifying (C_i) with (U_i t_*^2) would require an additional local normalization assumption and is not made here.

Let (t_*>0) denote the proper-time epoch assigned to “today” by a specified cosmological clock, without asserting a numerical age or calibrating the clock from a positive initial time. A local record is (t=t_*+\delta), −L\le\delta\le L, with (0<L<t_*). For the illustrative R513 cadence spacings (T=10\) or (40\) Julian years, (L=2T) covers four centered samples (\delta/T\in\{-3/2,-1/2,1/2,3/2\}) (30-year sample span); alternatively, any exposure or cadence convention must be stated separately. Positivity holds throughout the interval because (t_*>L). This is a local-span parameterization, not a cosmological-age estimate.

R513 uses (\hbar=6.582119569\times10^{-16}\,\mathrm{eV\,s}), one Julian year (=31557600\,\mathrm{s}), and illustrative masses (7.4\times10^{-30}\) and (5.08\times10^{-29}\,\mathrm{eV}), conditionally converted by (\omega=m/\hbar). The corresponding angular frequencies are approximately (1.124\times10^{-14}\) and (7.717\times10^{-14}\,\mathrm{s}^{-1}); at (T=10\) years, (p=\omega T\) is approximately (3.55\times10^{-6}) and (2.44\times10^{-5}), and at 40 years four times these values. These are conditional scale labels, not measured masses or a measured frequency band. R513’s (N) is a conditional kinetic scenario and does not provide a positive lower bound on (C_i) or (U_i).

## BG1 · What is local?

The four [R557](../R557/NOTES.md) epochs span $3T$ at known ages measured from the matter origin. A local observatory can instead sample around some $t_*>0$ over a span $2L\ll t_*$. Readings use one fixed proper-time convention. The two sequences need different algebra. Conditional on $H=2/(3t)$ with constant positive $\omega$, the regular solution is $K\sin(\omega t)/t$. Its limit $K\omega$ as t approaches zero is finite. Substitution verifies the equation. It can supply a positive log-response

$$y=b+\sum_{i=1}^2 U_i q_{\omega_i}(t),\qquad q_\omega(t)=(t_*/t)^2\sin^2(\omega t).$$

Here $U_i=C_i/t_*^2$ is the present envelope coefficient, $C_i$ has time-squared units and $U_i\ge0$. The b and the gains normalized into the $U_i$ are dimensionless. At $t=jT$, the coefficient in the integer law is $A_i=U_i(t_*/T)^2$. Replacing $jT$ by the jth local clock tick after commissioning violates this law.

## BG2–BG3 · An explicit one-mass mimic with a controlled amplitude

For $0<L<t_*$ set $t_-=t_*-L$. Consider a nonempty pair with $B_i=2\omega_i^2 U_i\ge0$ and $N=B_1+B_2$. The units of N are inverse time squared. Let $f_i=q_{\omega_i}/(2\omega_i^2)$, with units of time squared. We may choose a regular one-mode record at **one of the original masses** and a new constant zero whose central value and first derivative agree exactly. Its coefficient in the f basis is at most N.

Indeed write $v_i=f_i'(t_*)$ and $D=B_1 v_1+B_2 v_2$. If D vanishes the constant record matching the center suffices. If D and the largest $|v_i|$ share sign choose that i. Otherwise pick an index with the sign of D, which exists by nonnegative strength. For $D\ne0$ take $B=D/v_i>0$ and absorb the center difference by the zero. Since $|D|$ is at most the sum of the same-sign contributions, $B\le N$. The sum of absolute residual weights is bounded by

$$|B_i-B|+B_j=B_j(1+|v_j/v_i|)\le 2N\qquad(j\ne i).$$

For $|v_j|\le |v_i|$ use $2B_j\le2N$. Otherwise the signs must oppose, and the chosen sign of D implies $B_j|v_j|<B_i|v_i|$, giving at most N in that branch. At a tie either nonzero matching sign works. Never divide by zero. A one-component or identical-frequency record can be matched fully. There is also a continuous-band alternative when all frequencies between the two are allowed. Since $v(\omega)$ is continuous, $D/N$ is attained between $v_1,v_2$ whenever N is positive. One competitor of strength N therefore matches the center slope, with the same conservative $2N$ residual bound. At zero N take the constant field.

**Withdrawn bound.** The previous claim $|B_i-B|+B_j\le N$ in cc4ced7 is invalid for this construction. The [first review](review.md) uses coefficients $(1/10,9/10)$ and slopes $(1,1/2)$, giving $B=11/20$ and residual norm $27/20$ for the selected first mode. The error concerns the triangle bound. Doubling the retained envelope supplies a valid constructive result. The initial comparison to a preselected first mass in 5ce0c87 only disproved a particular choice of offset and amplitude.

For the specified model,

$$
q_\omega''=(t_*/t)^2\left[2\omega^2\cos(2\omega t)-4\omega\sin(2\omega t)/t+6\sin^2(\omega t)/t^2\right].
$$

Use $\omega_i\ge\omega_->0$, $|\sin|,|\cos|\le1$ and the residual weight bound. Taylor's integral remainder proves that the continuous sup distance to this candidate on the whole proper-time interval is bounded by

$$\boxed{\mathcal E_2=N L^2\left(\frac{t_*}{t_-}\right)^2\!
  \left(1+\frac{2}{\omega_- t_-}+\frac3{(\omega_- t_-)^2}\right).}$$

This also holds for every matched normalized nonnegative exposure supported on the interval. Any number of such readings can share a midpoint vector within closed deterministic errors $\epsilon\ge\mathcal E_2/2$ per hypothesis. The bound is an upper comparison. It gives no guarantee of separation below that tolerance. If both oscillators have zero response, the zero field is compatible. A truly static regular $\omega=0$ branch adds a constant and can be dropped, with the normalization considered separately.

## BG4 · Duration and scale

Use the illustrative proper-time normalization in [R513](../R513/check.py) and [R511](../R511/NOTES.md) at EUREKA 93cf91a. Let $H_*=67.4/(977.8\times10^9)$ per Julian year, with $\omega_-$ corresponding to $7.4\times10^{-30}$ eV and the high end to $5.08\times10^{-29}$ eV via $\hbar$. Choose $t_*=2/(3H_*)$ **within a pure matter thought experiment**. The resulting age near 9.67 billion years is a model scale. It is not a determination of the age of the Universe. For a common illustrative total $N=6H_*^2(0.315)(0.0085)$, the normalized coefficient is comparable to the conditional single-field N in R511. Applying it to the sum is an explicit budget choice. The medium, phase and sensitivity premises are additional.

| Total span | L in years | Maximum distance bound for the constructed competitor | Half of the bound, rounded upward |
|---|---:|---:|---:|
| 10 years | 5 | $1.91\times10^{-21}$ | $9.55\times10^{-22}$ |
| 40 years | 20 | $3.06\times10^{-20}$ | $1.53\times10^{-20}$ |

These are deterministic differences of calibrated dimensionless log responses. A drift limit per year cannot replace a single-reading error. The endpoint assumptions are illustrative. No joint absolute calibration at the given level is asserted. The bound scales with the total kinetic normalization, regardless of how it is divided between the two regular modes. It does not impose a pin on the fitted frequency beyond including the two generating frequencies among its allowed choices.

## BG5 · Unknown origin and constant calibration

The bound is constructive at each true known proper-time epoch. Allowing the competitor to choose that same true epoch within a larger nuisance set can only preserve the obstruction. For a uniform bound when $t_*\ge t_{\rm floor}>L$, substitute the floor into the factors $t_*/(t_*-L)$ and $1/(t_*-L)$, with a uniform N bound. A constant clock zero absorbs the value match, whereas uncertainty in time affects the field phase and envelope. If timing or the ratio calibration is independently supplied, its constraints must be incorporated. A separately imposed clock zero could invalidate the competitor. Unknown active strengths with no positive lower bound give zero uniform separation by scaling both responses down together.

The envelope limit $\omega_-\downarrow0$ is loose. The static branch was handled before that division. The assumed square clock, phase coherence, proper-time origin and expanding background are additional premises of the readout extension, see [R546](../R546/NOTES.md). No local record was fitted here.

[Plan](PLAN.md) · [Check](check.py) · [Run](RUN-001.md) · [First rejection](review.md) · [Second review](review-2.md)
