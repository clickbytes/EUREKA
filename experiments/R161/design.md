# R161 · Arm 5: minimax three-speed curvature design

## Scope and declared error model

R161's frozen plan says “a fixed interval” but does not give its endpoints. I declare (r\in[1/3,4/5]), the inverse-Lorentz-factor envelope explicitly used in R160. The result below is conditional on this choice. Let

\[
Y(r)=A+mr+\tfrac12jr^2,
\]

with three or four distinct selected (r_i) in that interval. Observations are

\[
y_i=Y(r_i)+z+e_i,
\]

where (z) is one arbitrary shared additive zero and each independent ordinate error satisfies (|e_i|\le\eta) J. No timing error is included. This is a fixed-abscissa box model; it does not certify the joint timing/channel uncertainty treated in R160.

## Exact three-setting optimum

For nodes (r_1<r_2<r_3), the unbiased curvature estimator is the second divided difference multiplied by two:

\[
\widehat j=\sum_{i=1}^3w_i y_i,\qquad
w_i=\frac{2}{\prod_{k\ne i}(r_i-r_k)}.
\]

It annihilates both (A) and (mr), so the common zero (z) cancels exactly, and it maps (jr^2/2) to (j). Its sharp worst-case ordinate-box error is

\[
\eta\sum_i|w_i|.
\]

For the declared interval let (L=4/5-1/3=7/15), with nodes at the two endpoints and their midpoint (17/30). The exact weights are \((900/49,-1800/49,900/49)\), giving the certified error radius

\[
|\widehat j-j|\le\frac{3600}{49}\eta\approx73.47\eta.
\]

This is minimax among all three-node designs and, in fact, among arbitrary estimators using any number of readings in the interval. To see the lower bound without assuming an estimator is linear, use the monic quadratic

\[
q(r)=(r-17/30)^2-L^2/8.
\]

It has absolute value at most (E=L^2/8=49/1800) throughout the whole interval and alternates (+E,-E,+E) at the endpoint-midpoint-endpoint triple. Two admissible laws can differ by \(\Delta Y=(\Delta j/2)q(r)\), with \(\Delta j=4\eta/E=7200\eta/49\). At every possible reading their separation is at most (2\eta). Assign each world half the difference as an opposite-sign independent error; then both yield exactly the same observed vector while their curvatures differ by \(7200\eta/49\). Any estimator must therefore err by at least half that separation, \(3600\eta/49\), in one world. The endpoint-midpoint-endpoint divided-difference estimator attains this lower bound, proving exact minimaxity. The shared zero can be chosen equal in both worlds and cancels in the estimator.

## Fourth reading and comparison with R160

A fourth reading cannot lower this worst-case radius under the same box model, even for a nonlinear estimator: the same (q(r)) is bounded by (E) over the entire interval, so the indistinguishable-world construction applies to every fourth-node location (and to any further readings). If the endpoint-midpoint triple is already measured, a fourth datum can test quadratic consistency, but an adversarial independent box error prevents guaranteed improvement to the worst-case curvature error. This conclusion depends on the independent bounded-error model; stochastic assumptions, correlations beyond a common zero, or a separately justified error law could change the design question.

R160's timing script reports an additive ordinate L1 gain of 200 for nodes ((4/5,3/5,1/2)), which is worse than (3600/49) for the minimax triple. R160 also derives a separate conditional timing propagation bound at that design and a joint energy/impulse example. The present (73.47\eta) factor applies only to independent ordinate boxes at exact, known (r); it must not be added as if it subsumed timing uncertainty. A fair comparison with R160's numeric bounds requires translating all channel, timing, stress, and shared-zero terms into the same declared ordinate-box radius.

## Exact checks and limitations

Run `.venv/bin/python experiments/R161/design.py`. It checks the equioscillation witness, exact estimator weights and normalization, the box-error radius, and the arbitrary-estimator indistinguishability construction. No grid, fit, or simulation is used. Values are analytic controls, not measured data. No claim is made that the interval endpoints or the error model are physically mandated, that errors are stochastic, or that three exact-(r) observations characterize behavior between settings.
