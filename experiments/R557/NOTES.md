# R557 · Regular integer-cadence records retain aliases

E-514 · Session 75 · Conditional analytical result. Plan frozen at EUREKA `d8c99aa411f282c1d148d13883b245bd46550c8c`. Upstream records used as pinned project inputs: R511 (`3951ac19d2d22c899bab311dbb90b50f525e0a7d` source context), R513 (`81a66e6`), and R551 (`d8c99aa` tree context; R551 is used only for the regular-mode boundary motivation). No new data, simulation, or performance attribution.

## BB1 · Record equality and aliases

Let the proposed regular-branch record be

\[
y_j=b+A\frac{\sin^2(jp)}{j^2},\qquad j=1,2,\ldots,\quad A\geq0,\ p=\omega T>0.
\]

Here `y` and `A` are dimensionless, `b` is an unknown additive clock zero, `T` is a proper-time cadence, and `omega` has units of inverse proper time. Directly, for integer `j`,

\[
\sin(j(\pi-p))=\sin(j\pi-jp)=(-1)^{j+1}\sin(jp),
\]
so `p` and `pi-p` produce exactly the same entire record with the same `A` and `b`. A free positive multiplicative calibration of the signal introduces the additional equivalence `A -> cA`, `c>0`, when that gain is uncalibrated. Equality of records thus cannot in general identify frequency or absolute amplitude. This is a mathematical alias of the declared cadence model, not an instrument result.

## BB2 · Conditional mass pair and coefficient controls

Under the R513 conversion `omega=m/hbar`, choose the low-endpoint cadence by `omega_low T=pi/6`. R513's constants are `hbar=6.582119569 × 10^-16 eV s` and one Julian year `31557600 s`. The conditional inputs are

| conditional input | mass | phase input |
|---|---:|---:|
| low endpoint | `7.4 × 10^-30 eV` | `p_lo=pi/6` |
| high endpoint | `5.08 × 10^-29 eV` | `p_hi=(254/37)(pi/6)=127pi/111 ≈ 3.594434837891` |

These are input labels, not inferred masses. The exact scaling is `p_hi/p_lo=m_hi/m_lo=254/37`; `hbar` and the year-to-second conversion are the R513 conventions. The corresponding conditional cadence is `T=1,475,804.066888 years`; epochs `1T,2T,3T,4T` are `1,475,804.066888`, `2,951,608.133775`, `4,427,412.200663`, and `5,903,216.267551 years`. No mass band is measured here. The ratio is not an alias-free choice: the high phase exceeds `pi` and integer sampling retains `p` versus `pi-p` whenever both are admissible. For the requested alternative `omega_high T=pi/2`, `T=644,937.997734 years`. At the original low-anchored cadence, the first-cadence contributions are `A sin²(pi/6)=A/4` and `(A/9) sin²(127pi/111) ≈ 0.0211 A`; both are positive and distinct. The `A/9` coefficient is retained as specified. Any claimed matching record must satisfy all rows, not just a selected ratio.

## BB3 · Regular solution and exposure boundary

For the matter-era boundary `H=2/(3t)`, the scalar equation is `x''+3Hx'+omega²x=0`, hence `x''+(2/t)x'+omega²x=0`. Substitute `x(t)=K sin(omega t)/t`. Differentiation gives

\[
x' =K\left(\frac{\omega\cos\omega t}{t}-\frac{\sin\omega t}{t^2}\right),\quad
x''=K\left(-\frac{\omega^2\sin\omega t}{t}-\frac{2\omega\cos\omega t}{t^2}+\frac{2\sin\omega t}{t^3}\right),
\]
and the `2x'/t` terms cancel the last two terms of `x''`, leaving `x''+2x'/t+omega²x=0`. This is the branch regular at the origin: `x(t)->K omega` as `t->0+`. Its squared response, with the specified calibrated positive response absorbed into `A`, has cadence shape `sin²(jp)/j²` after factoring the common `T^-2` scale into `A` (and choosing the dimensionless record convention). For an exposure half-width `hT`, the proper-time gate is `[jT-hT,jT+hT]`; at `h=1/1000` the full duration is `2hT=0.002T`, or `2,951.608134 years` at the low-anchored cadence. At the alternative high-anchored cadence it is `1,289.875995 years`. The planned integrand is `sin²(j p r)/(jr)²` for common dimensionless `r` support `[1-h,1+h]`. This record derivation does not assert a real clock implements the response law.

## BB4 · Four-reading moments and separate zero/positive cases

For readings `y1,...,y4`, use exactly the requested combinations

\[
d_0=y_1-y_2,\quad d_1=\frac32d_0-\frac9{16}(y_1-y_3),\quad
 d_2=\frac14(y_1-y_4)-\frac54d_0+2d_1.
\]
They are linear combinations of readings, so identical records have identical triples. They cannot remove the equality under `p -> pi-p`. The vanishing-signal case is `A>0, p=pi`: every integer-cadence signal is zero because `sin(j pi)=0`. A separate positive-response case is `A>0, p=pi/6`: at `j=1`, `y1-b=A/4>0`. These cases must not be conflated. The zero response can be a sampling node even when the underlying mode coefficient is nonzero; the positive example establishes that the alias obstruction is not merely a zero-signal artifact. The moments do not certify a unique frequency.

## BB5 · More cadences and finite gates

For every integer cadence `j`, the direct identity in BB1 persists. Therefore adding any finite number of exact integer cadences cannot distinguish `p` from `pi-p` when both are admissible and all other record assumptions are shared. This is an exact obstruction, not a claim that arbitrary noninteger timing or an external prior cannot break the alias.

A common finite-gate distribution in `r` does not generally preserve this symmetry pointwise. For the planned weighted response `sin²(pr)/r²`, at `j=1`, `r=3/4`, `p=pi/6` versus `pi-p=5pi/6`, the exact difference is positive. Both responses are positive. Continuity therefore gives a uniform gate of sufficiently small, nonzero width around `r=3/4` whose integrated responses differ. This is a finite-exposure counterexample to alias persistence, not a claim for every gate or frequency and not a detectability bound. The checker verifies the exact point witness; continuity supplies the positive-width conclusion.

For two full integer-cadence groups with one shared frequency, pairwise irrational `T1/T2` still permits a common alias by using opposite branches. Choose positive integers `n1,n2` with `n2/T2>n1/T1`, and set `omega'=(pi/2)(n1/T1+n2/T2)`, `omega=(pi/2)(n2/T2-n1/T1)`. Then `(omega'-omega)T1=n1 pi` and `(omega'+omega)T2=n2 pi`; consequently `sin²(j omega'T_i)=sin²(j omega T_i)` for every integer `j` in both groups. If the dimensionful response is `C sin²(j omega T_i)/(jT_i)²`, the common factor `A_i=C/T_i²` is identical between the two hypotheses within each group and preserves this equality. This proves a common alias for any positive incommensurate pair after choosing the integers as above, including the requested inverse-square cadence scaling.

For three groups with pairwise irrational ratios of spacings and positive shared coefficient, each full point quartet gives z by R554. A constant group forces a sampling node because the common strength is positive. Equality of records at each spacing therefore implies the sign congruence with an integer shift also at the nodes. Among three signs at least two coincide. For those two groups, a nonzero common difference or sum would make their spacing ratio rational. Positive frequencies exclude zero sum. Thus the frequency is unique. The proof uses four samples in each group and ideal timing. One dark group with positive shared strength still supplies a node constraint. If the strength itself may vanish, the constant record is compatible with every frequency. A shorter group requires separate phase recovery.

## Scope and limitations

The conclusions are conditional on the proposed positive calibrated square response, a regular matter-era mode, common proper-time cadence and the stated integer samples. `b` is free. The exact identities establish record equivalence and a node; they do not establish that a scalar exists, that its parameters occupy the R513 illustrative mass interval, that a physical clock has this sensitivity, or that any experiment can resolve the response. No empirical performance is attributed. The specified R511 two-component amplitudes are checked separately and are not represented as a matching single-mode record. Finite-gate aliases, clock systematics, noninteger cadences and any physical prior need separate analysis.

Reproduce: `.venv/bin/python -B experiments/R557/check.py`.


### Counterexample with positive duration and unknown amplitude

An absolute exposure difference at one epoch can be absorbed into the zero. To challenge the full alias, take $p=\pi/4$ and $p'=3\pi/4$ with the common relative exposure density $w(r)=r^2/Z$ for $1-h\le r\le1+h$, $Z=2h(1+h^2/3)$. Let $0<h<1/3$. The full kernel at $jT$ has units of inverse time after division by $jT$. It is normalized and the effective relative envelope after weighting by $1/r^2$ is constant. The averaged contribution is

$$\frac{A}{2j^2(1+h^2/3)}[1-\cos(2jp)\operatorname{sinc}(2jph)].$$

At j = 1 and 3 both phases give zero cosine. Their responses have different coefficients of A. These two equalities force the alternative to use the same zero and the same A. At j = 2 the cosine is −1 for both, and the factors are sinc(πh) and sinc(3πh). The function sinc decreases strictly on (0,π) since $\sin x-x\cos x$ has derivative $x\sin x>0$ and starts at zero. Thus the third comparison separates the two specific point aliases at every positive strength under this response law. The full relative widths are $2hjT$. The fixed-absolute-width example in BB3 instead used $2hT$ for every epoch. In both cases the year counts are formal scales. At the stated early epochs a pure matter-only expansion and a local clock operating back to those times are additional, unvalidated conditions.
