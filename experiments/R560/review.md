# Independent review · R560

Reviewed the frozen R560 derivation and its R559 dependency at base `040a117604dcc8c2a5e54073e5267014453c6980`. Scope: rederive the coefficient rows, gated averages, BE4 bounds, error boxes and calibration-sign cases; test the stated arbitrary-frequency and arbitrary-amplitude quantifiers. Only `experiments/R560/review.md` was written.

## Finding

**No mandatory mathematical fix found for R560 under its stated common-kernel, common-convention premises.** The conclusion is conditional: both clocks must use the same response convention, same calibrated signal scale, constant zero over the four epochs, and the specified common relative `r²` gate. The notes explicitly exclude opposite-sign mode weights, extra drift, other profiles and uncalibrated clock transfers. A comparison in which the generating pair and competitor use *different* response conventions is not proved by BE3/BE4 and must not be included in the theorem’s scope. This is a scope limitation, not a contradiction to the narrower claim.

## Independent hand checks

Let `w_j=sin²(jp)/j²`. Direct evaluation at `p₁=asin(1/4)`, `p₂=π/2` gives the four rows

`Y/A = (33/512, 15/256, 27/512, 735/16384)`.

For example the component rows are `(1/16, 1/4, 9/16, 1)` and `(1,0,1/9,0)`, with the latter weighted by `1/512`. Applying R559’s definitions gives `d₀=3A/512`, `d₁=9A/4096`, `d₂=129A/65536`; hence

`P=d₀−2d₁=3A/2048`, `Q=4d₂−3d₁=21A/16384`.

Expanding from the raw readings independently yields

`P=(-7y₁+16y₂−9y₃)/8`, coefficient sum zero and L1 norm 4;

`Q=(11y₁−40y₂+45y₃−16y₄)/16`, coefficient sum zero and L1 norm 7.

Thus an unknown common additive baseline cancels exactly. At per-reading closed error `A/10000`, the worst-case losses are respectively `4A/10000` and `7A/10000`; the remaining margins exceed `A/2000`. In the two-hypothesis shared-reading argument, each ideal gated record has at most `10⁻⁶ A` exposure discrepancy and each hypothesis has error radius `A/40000`; triangle inequality gives `51×10⁻⁶ A < A/10000`. This is a signed box argument and does not assume independent errors.

For BE2, with `dw=r²dr/[2h(1+h²/3)]`, the regular square `sin²(jpr)/(jr)²` averages to the uniform-relative-`r` mean of `sin²(jpr)/j²`, divided by `1+h²/3`. Taylor’s symmetric-interval bound uses `|d² sin²(jpr)/dr²|≤2(jp)²`, giving `h²p²/3`; normalization contributes at most `h²/(3j²)`. The stated total `h²(p²+j⁻²)/3` follows. For the geometric/log correction, `s_j=sin(jpr)/(jr)` obeys `|s′_j|≤jp²/2`; the vector-norm range bound gives `(sqrt(u)-sqrt(l))²≤A j²h²(p₁⁴+p₂⁴/512)`. The rational bounds `p₁<3/10`, `p₂<11/7` make the sum of arithmetic and geometric errors smaller than `10⁻⁶A`. These estimates hold for the four distinct durations `2hjT`; averaging is in proper time and uses the same relative kernel at every `j`.

R559’s dependency is essential and correctly specialized: the `r²` gate cancels the regular branch’s `r⁻²` square envelope, then `x=pr` gives the *same uniform phase measure* on one connected interval for all rows. Its implication is `P≤0 ⇒ Q≤0` for every `p>0`, including arbitrarily many wraps and the zero-amplitude branch. The primitive, period increment, endpoint margin and reflection cover the all-wrap argument; the script checks these ingredients but does not encode the whole endpoint-minimum proof. R559’s disconnected/two-lobe counterexample therefore does not apply to R560’s specified gate. Changing the kernel or making it phase-dependent would invalidate the transfer.

For BE4, exponentiation after division by signed `k≠0` turns the record into a positive scale times `1+S`; `k<0` reverses raw reading order but does not reverse the normalized signal inequalities. The unknown relative baseline is a positive common multiplier `B`, which cancels from log differences and the amplitude bound. BE4’s first-three-row contrast estimates imply `0<D₁₂<0.006A` and `D₁₃/D₁₂<20/9`. If the competitor’s visible `z=sin²(pr)` never exceeds `1/4`, pointwise `8/3−16z/9≥20/9`; convexity of `−ln(1−x)` then forces `D₁₃/D₁₂≥20/9`, contradiction. Thus some gate phase has `z>1/4`.

For phase length `ℓ=2ph≤1`, from a point with `|sin x|>1/2`, one side has room `ℓ/2`; on length `ℓ/4`, the Lipschitz bound gives `|sin x|>1/4`, so the unweighted mean of `sin⁴x` exceeds `1/1024`. For `ℓ≥1`, the interval mean of `sin²x` is at least `(1−|sinℓ|/ℓ)/2≥1/16` (on `[1,π]` use decrease of `sinℓ/ℓ`; beyond `π` use `1/ℓ≤1/π`), so the fourth moment is at least `1/256`. This is independent of wrap count. Substitution into the positive `D₁₂` lower bound yields `V/(1+V)<7A`, hence `V<8A`, for any competitor amplitude `F≥0`; no externally imposed upper bound on `F` or `p` is used. At `F=0`, the observed strict positive contrast already excludes the constant alternative.

Finally, `J_j=L_j−G_j≥0` is bounded from `e^x≥1+x` and `ln(1+x)≥x−x²/2`: `J_j≤BF²⟨s_j⁴⟩/2`. Using `|sin(jx)|≤j|sin x|` and `s₁²−s₂²=sin⁴(pr)/r²` gives `J_j≤(V/2)(L₁−L₂)`. The displayed numerical chain gives `L₁−L₂<0.007A`, `J_j<0.000028A`, and `|L_j−(1+Y_{*,j})|<0.000084A<A/10000`; R559 then excludes the arithmetic competitor. This argument allows the relative baseline `B` to be any positive value.

## Calibration and scope cases

- **Known common signed gain:** valid for either sign of nonzero `k`; normalize by `k` and scale the error radii by `|k|` as stated.
- **Unknown positive baseline after exponentiation:** valid; it is not set to one and cancels in the log contrasts and `J` comparison.
- **Arbitrary competitor amplitude and phase wraps:** covered by the BE4 visible-phase then `V<8A` argument; arithmetic BE3 is already amplitude-free.
- **Mixed convention across arms, unknown gain sign, or mode-dependent calibration:** not covered. The review recommends retaining the existing equal-convention / known-signed-gain premise in any summary. There is no common monotone normalization if each arm has a distinct unknown transfer map, so this proof cannot be ported by merely reusing P and Q.
- **R559 assumption:** the result is not a generic finite-exposure theorem; it requires the same normalized `r²` relative-time density and connected interval for all four gates. R560 states this and the different absolute gate durations consistently.

## Replay record

Commands executed from the repository root, using the requested interpreter only:

~~~sh
.venv/bin/python -B experiments/R559/check.py
.venv/bin/python -B experiments/R560/check.py
~~~

R559 stdout (exit 0):

~~~text
PASS BD1 positive exposure normalization and absorption of r^-2
PASS BD2 primitive of the signed regular-mode contrast
PASS BD3 reflection, signed period, and full negative lobe plus shoulder -9*sqrt(3)/128 - 5/48 + 7*pi/96
PASS BD4 zero branch and end signs
PASS BD5 same-frequency two-lobe gate at unbounded phase violates connected-law implication
~~~

R560 stdout (exit 0):

~~~text
PASS BE1 algebraic pair, original-reading signs and absolute budgets [33/512, 15/256, 27/512, 735/16384]
PASS BE2 shaped average and square-root range at fixed nonzero duration
PASS BE3 strict signs across all phase lobes with the two error boxes
PASS BE4 log exposure and bound-free envelope V<8A, final discrepancy <A/10000
PASS BE5 complete-period mass, disjoint supports, illustrative mass ratio
~~~

The scripts produced no failed controls in this review replay. R560’s retained RUN-001 records the earlier failed simplification control (uncancelled `cos(6 asin(1/4))` in BE1), then the corrected successful run. The prior R559 review records its first failed BD5 simplification control and correction. No simulations, global checks, network calls, edits to other files, Git index changes, branch changes or commits were made.
