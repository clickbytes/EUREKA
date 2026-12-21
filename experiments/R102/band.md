# R102 · T01 and T05 · Band instability and sensor choice

## T01 · Sharp instability at a band edge

Fix the target band `B=[0,1]` and the second moment `s=1/3`. For `0<d<1`, set

\[
 w_d=\frac{1-s}{1-d^2/3},\qquad
 \nu_+(d)=w_d\left(\frac34\delta_{-d/3}+\frac14\delta_d\right)
 +\frac{1-w_d}{2}(\delta_{-1}+\delta_1),
\]
\[
 \nu_-(d)=w_d\left(\frac14\delta_{-d}+\frac34\delta_{d/3}\right)
 +\frac{1-w_d}{2}(\delta_{-1}+\delta_1).
\]

Both are positive probability measures, with `m1=0` and `m2=s` exactly. Their common endpoint component does not affect the difference; the local pair has equal mass and first two moments, so
\[
 |K_{\nu_+}(\beta)-K_{\nu_-}(\beta)|\le 8w_d d^2\le 8d^2
 \quad (|\beta|<1).
\]
Indeed outside the local atom hull the scan kernel is a quadratic and cancels exactly against the local signed difference. Inside that hull, `|beta|≤d` and each local kernel value has magnitude at most `4d²`, giving the stated bound. Yet
\[
 |\nu_+(B)-\nu_-(B)|=w_d/2\longrightarrow 1/3.
\]
Thus a fixed band mass remains non-identifiable uniformly from scans with a fixed positive noise tolerance, even with both lab moments held fixed. This is a finite-measure obstruction under the ideal P050 absorber kernel, not an empirical detector statement.

## T05 · Noise and next sensor design

With scan errors bounded by `epsilon`, the two record boxes overlap when `8w_d d²≤2epsilon`. Any estimator then has worst-case absolute band-mass error at least `w_d/4`, tending to `1/6` as `d→0`. The bound is uniform over the allowed speed interval, so sequential adaptive choices cannot separate this pair; uniform acquisition has the same obstruction. Exact zero-noise finite scans also retain P050 F05's unsampled-interval null space. Adaptivity can improve constants when the unknown measure has specified regularity or a known finite support grid, but cannot remove this lower bound for arbitrary measures. Under a known finite support grid, a full-rank calibrated response matrix gives a constructive reconstruction; this restricted guarantee does not extend to unrestricted measures.

**Controls and scope.** Constants, linear and quadratic acceptances are determined exactly by `m0,m1,m2`; point atoms follow the P050 convention. No regularity of the unknown measure is assumed. The construction uses fixed band `[0,1]` and fixed `m2=1/3`. Source inputs: local P050 F02/F05 and pinned SIRA N13 (commit `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f`, contextual mirror obstruction). Reproduce with `python experiments/R102/band_check.py`.
