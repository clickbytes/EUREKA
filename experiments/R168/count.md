# R168 · Arm 4: a finite midpoint rejection with a shared source budget

## Added constraint and source variation

Use the R165 pair (p=4/5), (q=12/13), the same axis, paired signs, and one uninterrupted history on the window ([-T/2,T/2]), with (T=2R/c). Take b_max=q for exact speeds. In all uncertain-speed extensions use b_max=q+1/1000 to cover the actual fastest setting. Assume compact spatial support inside |X| ≤ R and the independently supplied constraint

\[
\mathcal E_{\rm abs}=\int_{-T/2-b_{\max}R/c}^{T/2+b_{\max}R/c}\!\int_V |g(t,\mathbf x)|\,dVdt\le W\quad\text{J},
\]

where (g=\partial_tu+\nabla\cdot\mathbf S) is the selected part's local power density. If the boundary is open, include its measured outward-power term in the effective source budget; here the compact support removes that term. This is a new constraint and does not follow from DEC or from the static total energy alone.

For exact signed tilt, conservation gives

\[
\partial_s A_e(\beta,s)=\tfrac12\int_V[g(s-\beta X/c,\mathbf x)+g(s+\beta X/c,\mathbf x)]dV.
\]

The expanded slab contains both shifted center-time intervals for every (|\beta|\le q). Therefore, for every such tilt,

\[
\operatorname{Var}_{[-T/2,T/2]} A_e(\beta,\cdot)
\le\int_{-T/2}^{T/2}|\partial_sA_e|ds
\le\mathcal E_{\rm abs}.
\]

The same budget works for every speed; it is not multiplied by the number of sample points. For (D(s)=A_e(q,s)-A_e(p,s)), total variation is at most (2\mathcal E_{\rm abs}\). A common additive offset (H(s)) shared by both speed channels cancels in (D(s)) pointwise, both continuously and at every matched sample time.

## Midpoint approximation and count

Take (N) equal cells of width (T/N), with midpoint times (s_i=-T/2+(i+1/2)T/N). For any continuous bounded-variation function (D),

\[
\left|\frac1T\int_{-T/2}^{T/2}D(s)ds-\frac1N\sum_{i=0}^{N-1}D(s_i)\right|
\le\frac{\operatorname{Var}(D)}{N}
\le\frac{2\mathcal E_{\rm abs}}{N}.
\]

This follows cellwise from (|D(s)-D(s_i)|\le\operatorname{Var}_{I_i}D), then summing the cell variations. No bound on source gradients or on pointwise time derivatives is used.

R165's continuous contrast has nuisance radius (28W/325) and candidate value (7W/65), leaving gap (7W/325). If every instantaneous reading has an independent absolute error at most (epsilon), the averaged two-speed contrast in either explanation has error at most (2epsilon). Thus the candidate and nuisance sample-record sets are disjoint whenever

\[
\frac{2\mathcal E_{\rm abs}}{N}+4\epsilon < \frac{7W}{325}.
\]

The (4\epsilon) accounts for the two speed errors in each of the two compared explanations. A common time-dependent offset cancels before this error accounting if it is genuinely identical at both speeds.

For an explicit design set (mathcal E_{\rm abs}\le W), (\epsilon=W/1000), and (N=120) matched time midpoints. Then the quadrature allowance is (W/60), the two-explanation measurement allowance is (W/250), and the residual separation is

\[
\frac{7W}{325}-\frac{W}{60}-\frac{W}{250}=\frac{17W}{19500}>0.
\]

So 120 paired time samples at each speed suffice under the stated budget and error limits. More generally the smallest integer satisfying the strict inequality is an explicit count for any calibrated (E_abs, ε, W); if the inequality has no positive solution, this argument supplies no finite count.

## Exact check and scope

Run `.venv/bin/python experiments/R168/count.py`. The script checks the R165 contrast values, shared-offset cancellation logic, midpoint BV radius, and the positive exact margin for (N=120). The source-budget assumption is an independently measured or imposed physical constraint; this proof does not infer it from total energy. Errors in speed labels, mismatch of endpoint histories, unmeasured side power, or speed-dependent offsets need separate allowances. The guarantee concerns time-integrated source bounds and paired readings at the same center times, not arbitrary asynchronous samples.

## Tighter midpoint count

For equal time cells the midpoint rule gives half the preceding general bound. Each half-cell error is bounded by the variation on that half times half the cell length. Summation gives a radius of Var(C)/(2N), hence at most E_abs/N. Thus 60 center times already give the same positive margin under the declared exact speeds. Using 80 instead leaves W/80 sampling error. Even combining this with the ordered true-speed interval of speed.md gives separation since 0.0177 > 1/80 + 4/1000. This last result requires readings formed at the actual speeds and those speeds fixed and matched within each window. It does not cover forming both factors from an uncertain nominal setting.
