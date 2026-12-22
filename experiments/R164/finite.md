# R164 · Arm 4: a finite-tilt fourth-order contrast

## Scalar response and contrast

At one matched state and center time use the R159 selected cap scalar

\[
A(\beta)=Y/r=M+(B-J\beta^2/2)/r,\qquad r=\sqrt{1-\beta^2},\quad |\beta|<1.
\]

This is the conditional channel formula, not a claim that tensor flux is canonical momentum. Set (x=\beta^2) and (F(x)=(1-x/2)/\sqrt{1-x}). Its expansion is

\[
A=M+B+\frac{B-J}{2}x+\frac{3B-2J}{8}x^2+O(x^3).
\]

For three finite settings (0,h,2h), (0<h<1/2), form the directly measured contrast

\[
C_h=A(2h)-4A(h)+3A(0).
\]

The weights annihilate both a constant and a term proportional to (x=\beta^2); their action on (x^2) is (12h^4). The quartic coefficient is therefore isolated without numerical differentiation: (C_h/(12h^4)) estimates ((3B-2J)/8) up to the stated higher-order remainder.

For the unrestricted two-coefficient model, define (K_A=\sup_{0\le x\le4h^2}|A_{xxx}(x)|), with the exact derivative (A_{xxx}=3(10B+Jx-6J)/[16(1-x)^{7/2}]). Taylor’s theorem gives (|C_h/(12h^4)-(3B-2J)/8|\le(17/18)K_Ah^2).

Under the additional compensated restriction (B=J), the quadratic coefficient vanishes and the quartic coefficient is (J/8). The finite-tilt estimate is

\[
\widehat J_h=\frac{2C_h}{3h^4}=J+\text{remainder}.
\]

Thus the contrast tests/estimates (J) only under compensation. Without it, the same contrast estimates ((3B-2J)/8), a single combination of two unknown coefficients; it does not identify (J). An unrestricted two-coefficient inference needs the independent quadratic contrast (or an equivalent additional calibrated observable).

## Explicit remainder and noise

For (F(x)=(1-x/2)(1-x)^{-1/2}),

\[
F'(0)=0,\quad F''(0)/2=1/8,\quad F'''(x)=\frac{3(x+4)}{16(1-x)^{7/2}}.
\]

For (x\in[0,4h^2]), (F''') is positive and increasing. Taylor's theorem at zero gives (|R(x)|\le K_h x^3/6), where

\[
K_h=\frac{3(4h^2+4)}{16(1-4h^2)^{7/2}}.
\]

Since (C_h=J[F(4h^2)-4F(h^2)+3F(0)]),

\[
|\widehat J_h-J|
\le |J|\,\frac{68}{9}K_h h^2.
\]

This is conservative but explicit, dimensionally consistent, and finite for (h<1/2). It vanishes as (h\to0) at order (h^2); the bound grows as (h\uparrow1/2), reflecting approach of the largest setting (2h) to the light cone. In the exact conditional model there is also a no-remainder one-tilt inversion,

\[
J=\frac{2r[A(\beta)-A(0)]}{(1-r)^2}\quad(B=J),
\]

which becomes ill-conditioned near rest; the contrast above instead explicitly cancels constant and quadratic terms and makes its finite-range remainder visible.

If each of the three matched readings has an independent bounded error (|e_i|\le\epsilon) J, the contrast error is at most ((|1|+|{-4}|+|3|)\epsilon=8\epsilon) J and

\[
|\delta\widehat J_h|\le\frac{16\epsilon}{3h^4}.
\]

A common additive zero cancels because the contrast weights sum to zero. With separate error bounds (\epsilon_0,\epsilon_h,\epsilon_{2h}), replace (8\epsilon) by (3\epsilon_0+4\epsilon_h+\epsilon_{2h}). The (h^{-4}) noise amplification competes with the (h^2) model-remainder bound; no optimum can be selected without a noise scale and a bound on (|J|).

## Exact check and scope

Run `.venv/bin/python experiments/R164/finite.py`. The script checks the expansion coefficients, annihilation/normalization of the contrast, the explicit remainder constant, independent-error amplification, and the exact compensated one-tilt identity. Readings must share matched endpoints, calibration and center time. The bound assumes the stated model over (0\le\beta\le2h); timing, endpoint mismatch, relative channel gains, or omitted support terms require their own error terms. This arm makes no empirical or material-realization claim.
