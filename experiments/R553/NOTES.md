# R553 notes · E-510

## Scope and pins

Frozen protocol: `experiments/R553/PLAN.md` at EUREKA commit `fe588473b2f971c7ce58a85d24097c40fbf66efc`. Session-specific premises supplied by the coordinator define this bounded run: `H=2/(3t)`, positive `t`, common `lambda in [99/100,101/100]`, `x''+3Hx'+lambda^2/T^2 x=0`, supports `|u-v|<=1/500` at `v=1,2,1/2,1/4`, and the stated two-mode target. Source pin: SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. R551 is referenced in the supplied task as the source of the illustrative records and proper per-reading discrepancy threshold; no R551 executable record was present in the checkout at run time.

## Derivation

With `s=t/T`, `H=2/(3t)` makes `3H=2/t`. Substituting `x=y/t` gives `x''+2x'/t=(y''/t)`, hence `y''+lambda^2 y/T^2=0`. Thus `x=(c_s sin(lambda s)+c_c cos(lambda s))/s`; in normalized `u=s/pi`, the two indicated modes are `sin(pi lambda u)/u` and `cos(pi lambda u)/u`.

The two-mode square specified in the task is `q_2=A(sin^2(pi lambda u)+cos^2(pi lambda u)/2)/u^2`. At the admissible value `lambda=1`, its normalized center values `v^2 q_2/A` are `[1/2,1/2,1,3/4]`. A single sine mode has normalized center values `[0,0,1,1/2]`; a single cosine mode has `[1,1,0,1/2]`. Therefore neither mode can match the exact four center records for any amplitude `B>0`. This is amplitude-free: multiplying a zero by any finite `B` leaves zero. There is no need for an external upper bound on competitor amplitude for this *exact-center* obstruction.

A positive log-response map `L(q)=log(1+kq)` is strictly increasing when `k>0`; it preserves the zero-versus-positive obstruction. For `k<0`, the map is decreasing on its domain and the response sign reverses; require `1+kq>0` on every support before taking logs. At `k=0` there is no signal. These sign/domain conditions cannot be omitted.

## Limitation / open condition

The center calculation does **not** prove uniform exclusion for the requested finite supports and closed `A/50` discrepancy allowance. In particular, when `lambda` varies in the band, the center zeros move, and log-averaging is not the same operation as evaluating the log at an averaged square. An explicit uniform interval bound (including arbitrary amplitude and the exact averaging convention) remains required. No claim of finite-support exclusion is made here; the exact-center argument only answers that an external competitor amplitude ceiling is not intrinsically required for a zero-based exact obstruction.

Reproduce: `.venv/bin/python -B experiments/R553/check.py`.

## Completed transfer after the first draft

The draft at ab55abe stopped at two pure phases. Its zero-versus-positive comparison assumed a fixed offset. Allowing a free zero changes that point comparison. The arbitrary single-field competitor, four independent finite profiles, unequal constant zeros and both error boxes are treated here using [R551](../R551/NOTES.md) at f4b263e. The hypotheses here have positive quadratic scale shifts and signed clock sensitivity k. In the first draft k was used for the coefficient inside a logarithm. Below the coefficient inside is absorbed into the nonnegative square, and k is exclusively the clock sensitivity outside it.

### AX1 · Two completions with the same linearized calibration

With dimensionless $R=v/\Lambda_{\rm QCD}$ and fixed reference $R_*$, let $Y=Y_0+k\ln(R/R_*)$ be a point clock record, with a known common nonzero k and a constant unknown zero for each explanation. A change of k sign reverses the direction of log readings. Independent variation of other drivers would require extra channels. Reference [S2 and N12](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L159) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 through [R546](../R546/NOTES.md) at 93cf91a. S2 specifies a differential response. N12 supplies a quadratic shift and one conditional field equation. The constant clock sensitivity, fixed $\Lambda_{\rm QCD}$ when using the shift in v alone, positive-square response and two independent initial states are additional model choices.

Write $q\ge0$ for the square with its response magnitude included. A log quadratic gives $Y=Y_0+kq$. A fractional quadratic gives $Y=Y_0+k\ln(1+q)$. A proper-time exposure may deliver an average of Y or an integrated scale ratio. In both cases the instrument law must be known. We compare like records in each hypothesis.

### AX2 · Log quadratic and a conservative joint budget

Adopt the exact supports and mode convention of R551 with arbitrary $A>0$. On either side a per-reading deterministic error $\epsilon_Y$ in the gated Y gives $\epsilon_Y/|k|$ in the normalized log square. The two budgets add. Therefore $\epsilon_Y\le |k| A/100$ rules out one field for that log-quadratic example, with arbitrary additive zero, signs of k and field nodes retained. At k zero all field levels are invisible.

### AX3 · Transfer to gates which average the log

For the fractional response suppose $\bar Y_i=Y_0+k\int\ln(1+q)\,dw_i$ with a nonnegative normalized gate. Define $B=\exp(Y_0/k)>0$. The exact transformation gives

$$\frac{\exp(\bar Y_i/k)}B=\exp\!\left[\int\ln(1+q)\,dw_i\right]=1+q(\xi_i)$$

for some $\xi_i$ in the **closed support interval** around the nominal epoch. Indeed q is continuous there and the log average lies between its extreme values. A disconnected actual support may require a point in its convex hull. Every such point satisfies the R551 uniform row bounds. The representative point may be different in every gate and for every hypothesis. The proof never requires one common representative time shared between two records. If the instrument instead averages the scale ratio before taking a logarithm, the same display holds with the arithmetic mean of q in place of its selected value. For the actual difference between those two calibrated values see [R548](../R548/NOTES.md). This argument uses a common enclosing interval to test both possibilities; the two observables can differ.

Let $B_*$ be the true baseline and $B_c>0$ the candidate's. If both descriptions are within $\epsilon_Y$ of the same four reported values then the ratio of their exponentiated ideal readings lies in $[\exp(-2\epsilon_Y/|k|),\exp(2\epsilon_Y/|k|)]$. After dividing by $B_*$ the absolute difference is at most

$$
(1+A/(1/4-h)^2)\left(e^{2\epsilon_Y/|k|}-1\right),\qquad h=1/500.
$$

Only the true record used $q_*(u)\le A/u^2$. The alternative becomes a free positive constant $B_c/B_*$ plus the field square multiplied by that same positive number. Absorb its square root into both field coefficients. R551 admits every such alternative, even allowing an arbitrary real offset. No bound on the candidate calibration zero or its amplitude is required. The true field must still meet the chosen signal scale A. The construction applies to one record and one common calibration over the four epochs.

### AX4 · A common positive error allowance

Put $D=1+A/(1/4-h)^2$. With

$$\epsilon_Y\le\frac{|k|}{2}\ln\left(1+\frac{A}{50D}\right),$$

the last discrepancy is at most $A/50$. This transfers the strict R551 contradiction to the fractional model for every admissible profile and frequency. The same tolerance fits the log-square law because $\ln(1+x)\le x$ for $x\ge0$. This compares each generating law to its matching single-field family. It gives no general identification of the response convention from four readings.

For $A=1/2000$ one has $A/(1/4-h)^2<1/100$ and the simpler per-hypothesis allowance $|k|A/102$ works by $\ln(1+x)\ge x/(1+x)$ for $x\ge0$. In the limit $A\downarrow0$ the common error scale tends to zero linearly. A constant record from zero amplitude is compatible with a zero field. Unknown gains approaching zero remove any positive uniform absolute tolerance. The inverse error budget would also need a new argument for changing gains, signed kernels or readout drift. A negative scale coefficient would require a separate domain and response test.

### AX5 · Transfer scope

A clock can specify a calibrated gain, a proper-time profile and an averaging convention. The positive-response assumption must be supplied as part of the hypothesis. If a single field is required to be regular all the way to the matter-era origin, the cosine branch is forbidden even in the candidate family. R551 already allows all such competitors. Its two-component witness also needs a second independent solution on a **positive-time interval**, so a universal regular-origin condition on both components removes that generating mechanism. No observed pair of independent fields is inferred. The very long intervals in R551 remain material under either convention.

[Challenge 1](review.md) · [Challenge 2](review-2.md) · [Full replay](results.txt)
