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

Under the R513 conversion `omega=m/hbar` and its illustrative proper-time interval `T=10 years`, the two mass inputs remain

| conditional input | mass | phase input |
|---|---:|---:|
| low endpoint | `7.4 × 10^-30 eV` | `p_lo=(7.4 × 10^-30 eV) T/hbar` |
| high endpoint | `5.08 × 10^-29 eV` | `p_hi=(5.08 × 10^-29 eV) T/hbar` |

These are input labels, not inferred masses. The exact scaling is `p_hi/p_lo=m_hi/m_lo=254/37`; `hbar` and the year-to-second conversion are the R513 conventions. No mass band is measured here. For the planned reference pair, the first-cadence contributions are `A sin²(pi/6)=A/4` and `(A/9) sin²(pi/3)=A/12`, both positive and distinct. The `A/9` coefficient is retained as specified; it does not make the pair identical at this cadence. Any claimed matching record must satisfy all rows, not just a selected ratio.

## BB3 · Regular solution and exposure boundary

For the matter-era boundary `H=2/(3t)`, the scalar equation is `x''+3Hx'+omega²x=0`, hence `x''+(2/t)x'+omega²x=0`. Substitute `x(t)=K sin(omega t)/t`. Differentiation gives

\[
x' =K\left(\frac{\omega\cos\omega t}{t}-\frac{\sin\omega t}{t^2}\right),\quad
x''=K\left(-\frac{\omega^2\sin\omega t}{t}-\frac{2\omega\cos\omega t}{t^2}+\frac{2\sin\omega t}{t^3}\right),
\]
and the `2x'/t` terms cancel the last two terms of `x''`, leaving `x''+2x'/t+omega²x=0`. This is the branch regular at the origin: `x(t)->K omega` as `t->0+`. Its squared response, with the specified calibrated positive response absorbed into `A`, has cadence shape `sin²(jp)/j²` after factoring the common `T^-2` scale into `A` (and choosing the dimensionless record convention). For an exposure half-width `hT`, the proper-time gate is `[jT-hT,jT+hT]`; the planned integrand is `sin²(j p r)/(jr)²` for common dimensionless `r` support `[1-h,1+h]`. This record derivation does not assert a real clock implements the response law.

## BB4 · Four-reading moments and separate zero/positive cases

For readings `y1,...,y4`, use exactly the requested combinations

\[
d_0=y_1-y_2,\quad d_1=\frac32d_0-\frac9{16}(y_1-y_3),\quad
 d_2=\frac14(y_1-y_4)-\frac54d_0+2d_1.
\]
They are linear combinations of readings, so identical records have identical triples. They cannot remove the equality under `p -> pi-p`. The vanishing-signal case is `A>0, p=pi`: every integer-cadence signal is zero because `sin(j pi)=0`. A separate positive-response case is `A>0, p=pi/6`: at `j=1`, `y1-b=A/4>0`. These cases must not be conflated. The zero response can be a sampling node even when the underlying mode coefficient is nonzero; the positive example establishes that the alias obstruction is not merely a zero-signal artifact. The moments do not certify a unique frequency.

## BB5 · More cadences and finite gates

For every integer cadence `j`, the direct identity in BB1 persists. Therefore adding any finite number of exact integer cadences cannot distinguish `p` from `pi-p` when both are admissible and all other record assumptions are shared. This is an exact obstruction, not a claim that arbitrary noninteger timing or an external prior cannot break the alias.

A common finite-gate distribution in `r` also preserves this particular symmetry pointwise: `sin²(j(π-p)r)` does not generally equal `sin²(jpr)` for noninteger `r`. Thus the point-sample alias proof does **not** extend to a gate with nonzero width. The gate can break the alias depending on the distribution and allowed frequencies; no uniform separation or detectability bound is established here. For the planned `h` gate, the exact checker only verifies the interval-width identity, not a finite-gate alias. A full gate comparison remains an explicit limitation.

## Scope and limitations

The conclusions are conditional on the proposed positive calibrated square response, a regular matter-era mode, common proper-time cadence and the stated integer samples. `b` is free. The exact identities establish record equivalence and a node; they do not establish that a scalar exists, that its parameters occupy the R513 illustrative mass interval, that a physical clock has this sensitivity, or that any experiment can resolve the response. No empirical performance is attributed. The specified R511 two-component amplitudes are checked separately and are not represented as a matching single-mode record. Finite-gate aliases, clock systematics, noninteger cadences and any physical prior need separate analysis.

Reproduce: `.venv/bin/python -B experiments/R557/check.py`.
