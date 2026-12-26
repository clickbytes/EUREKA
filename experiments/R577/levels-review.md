# R577 · Independent challenge to the exact level evaluator

E-534. Reviewed the local [evaluator](levels.py) and [controls](levels-test.py) under the [implementation addendum](LEVELS-PLAN.md) at 3da5a94, following the [BV1–BV5 proof](NOTES.md) through 81f218d. STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4 is inherited through the physical comparison only. **Pass for closed symmetric level boxes, increasing effective proper times and a free affine comparator.** The inputs below are arithmetic exercises.

## Independent five-row instance

Before inspecting the implementation I chose proper times $t=(1,2,4,7,11)$, reported log levels $Y=(9,8,16,17,28)$ and closed radii $e=(1/10,1/4,1/2,1/3,1/5)$. For an alternating orientation $\sigma_i$ define $r=(t_j-t_i)/(t_k-t_i)$. Half the sum of the signed residuals with weights $(1-r,1,r)$ cancels both line parameters. Use the same nonnegative weights on the absolute costs for either orientation. In triple order 012, 014, 034, 123, 234 the resulting upper bounds are

$$
M_+=(57/40,127/100,109/75,217/120,361/210),
\qquad
M_-=(-229/120,-163/100,-146/75,-311/120,-509/210).
$$

For positive-first the witness $287/50+(189/100)t$ attains row margins $(127/100,127/100,11/5,491/300,127/100)$. Its minimum $127/100$ equals the 014 upper bound. For negative-first the line $271/40+(107/60)t$ gives $(-13/24,-311/120,-311/120,-311/120,-217/120)$. Its minimum $-311/120$ equals the 123 upper bound. This direct lower and upper match verifies both optima without assuming that any particular minimizing triple can reconstruct the line. The two reported witnesses and active triples matched exactly.

## Closed boxes and a strict decision

Adding a common radius h to every error decreases each triple by h and leaves each recovered line unchanged. With $h=63/50$ the command-line run returned $1/100$ and $-2311/600$, hence STRICT ALTERNATION. With $h=127/100$ it returned $0$ and $-2317/600$, hence INCONCLUSIVE. In the latter instance the closed perturbation $z_i=-(-1)^i(e_i+h)$ makes rows 0, 1 and 4 tie the first witness. By the zero maximum every other candidate line also fails strict uniform certification. A strictly open symmetric box in every active coordinate excludes those adverse endpoints. At zero optimum it can preserve strict signs for each realization while admitting no positive uniform slack. The evaluator's strict rule is correct for the declared closed radii. Its result makes no assertion about every open or correlated uncertainty model.

Adding an arbitrary common line $b+ct$ to Y shifts the optimal zero and slope by b and c. Scaling Y by a nonzero signed factor k scales all radii by $|k|$, multiplies each witness line by k, and swaps the orientations for negative k. These operations explain the exact $10^{-35}$ translated exercise. A transferred affine comparator needs actual centroids for arithmetic log rows or shared relative shape for the translated log of a positive mean. Distinct input dates alone cannot detect [a varying profile alias](../R578/NOTES.md). A slope-dependent shape allowance must be justified at the chosen line or bounded before applying this fixed-cost calculation.

## Replay and scope

From the repository root, `.venv/bin/python -B experiments/R577/levels-test.py` exited 0 with all three lines matching [levels-results.txt](levels-results.txt). I also replayed `.venv/bin/python -B experiments/R577/levels.py` on the example and the two enlarged boxes above. All three invocations exited 0. The parser constructs exact fractions from text and rejects unordered times, negative errors, zero denominators and a row count other than five. The five selected triples have strictly increasing time coordinates. Their interpolation uses the **signed** error-adjusted outer levels and the internal achievement check verifies the minimum over the full record. With sign-independent symmetric boxes, reversal reuses the same radii. General asymmetric supports need a separate orientation-specific correction.

The controls establish arithmetic consistency. Positive support order, the proper-time prior, fixed calibration and the admissible one-mode shape theorem must be verified outside the evaluator. Neither a likelihood nor an observed detection follows from this exercise.
