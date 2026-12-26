# R514 · Two channels and a shared clock trend

E-471 · execution of the frozen plan at `3795163160eb8c06a8b5e36dac06f7ff4a360dc3` · 2026-12-26

**Conditional result.** A known common nuisance direction can be eliminated from two calibrated log readings if and only if the signal response is not parallel to that direction. Under per-channel bounded errors, the three-reading harmonic threshold is the R513 threshold multiplied by a response-to-error factor. An affine trend is instead removed by temporal second differences; three readings then have a zero-curvature phase obstruction, while four readings inherit R513's affine-trend threshold. A direction error is harmless only when its residual nuisance amplitude is bounded.

## Definitions and source pins

Inputs are the stored equations in R511, R512 and R513 at source revision `1e060948b66f07f6e305c41966ecb193a7a7cb31`. In particular, R513's threshold is a conditional minimax statement for equally spaced instantaneous readings, fixed known amplitude and independent absolute errors bounded by ε. Its model and benchmark are not new observations. R511 uses dimensionless calibrated log changes and cosmological proper time; this note treats each simultaneous reading as a dimensionless calibrated log ratio in that same time coordinate. No source material is edited.

For clock channel i=1,2 at times t_j, write

$$x_{ij}=a_i+k_i s(t_j)+b_i d(t_j)+e_{ij},\qquad |e_{ij}|\le\epsilon.$$

Here a_i is an independent unknown constant offset; k=(k_1,k_2) is the known signal response; b=(b_1,b_2) is the known shared-nuisance direction; d(t) is a dimensionless unknown common nuisance amplitude; and s(t)=U\cos^2(\omega t+\psi/2), with U≥0, ω>0 and unknown phase ψ in the harmonic comparison. All terms are dimensionless. ε is an absolute per-reading error, not a standard deviation. The nuisance is common only in the stated channel direction. The clocks are co-located and share the proper-time sampling schedule. This is a measurement model, not an assertion that any particular physical clock has these responses.

## L1 · Raw channels and channel projection

If b≠0, choose the unit vector q=(-b_2,b_1)/\sqrt{b_1^2+b_2^2}. Then q·b=0 and

$$r_j=q·x_j=q·a+(q·k)s(t_j)+q·e_j,\qquad |q·e_j|\le\epsilon\,\|q\|_1.$$

The unknown independent offsets become one unknown scalar constant and are permitted by R513. The nuisance cancels for every function d(t), with no smoothness assumption. The exact signal response is q·k=\det(b,k)/\|b\|_2. If det(b,k)=0, the signal is parallel to b and cannot be identified against an arbitrary d: replace d(t) by d(t)+(q-independent signal coefficient) to absorb it (when b≠0). More directly, for k=λb, the signal-bearing record equals the null record with nuisance d'=d+λs. If k=0 the same is immediate.

If b=0, there is no shared nuisance to remove. Among scalar combinations q·x with q≠0, the largest signal-to-worst-case-error factor is

$$G=\max_{q\ne0}\frac{|q·k|}{\|q\|_1}=\|k\|_\infty,$$

attained by selecting a channel with largest |k_i|. For b≠0 the nuisance-cancelling factor is fixed:

$$G=\frac{|q·k|}{\|q\|_1}=\frac{|b_1k_2-b_2k_1|}{|b_1|+|b_2|}.$$

Thus G=0 exactly for zero signal response or parallel k,b. A global reversal of either vector preserves the threshold. Changing the sign of one component alone can change it. Rescaling b by any nonzero scalar leaves the direction and G unchanged; rescaling k scales G linearly. This confirms the projection does not depend on nuisance normalization.

## L2 · Exact arbitrary-nuisance removal and its obstruction

For b≠0 the channel map P=I-bbᵀ/(bᵀb) is the orthogonal projection onto the one-dimensional space perpendicular to b. It satisfies Pb=0 and Pk=0 exactly when k∥b. In two channels, the projected record has only one informative component. Therefore arbitrary time-dependent d(t) is removable exactly when the known signal has a nonzero component in that quotient space. No operation on time samples alone can guarantee cancellation of an unrestricted d(t): at each sample d_j can be chosen independently, and when k∥b it absorbs the signal pointwise. Independent channel offsets survive projection only as a constant and are handled by the R513 fit.

## L3 · Sharp three-reading threshold with known b

Let z=ωT, and sample at -T,0,T. R513 K1–K3 gives, for scalar signal amplitude A and scalar error bound δ, uniform phase separation from an arbitrary constant exactly when

$$\delta < \frac{A}{4}\sin^2 z\min(1,2|\cos z|).$$

For the projected channel, A=U|q·k| and δ=ε\|q\|_1. Accordingly

$$\boxed{\epsilon < \epsilon_{3,2}=\frac{UG}{4}\sin^2 z\min(1,2|\cos z|)}.$$

This is sharp: R513's phase attaining its minimum projected range, scaled by |q·k|, gives distance 2ε\|q\|_1 at equality; the midpoint of the two closest scalar predictions is then a common record. Every scalar error in the allowed interval lifts to a raw error by choosing channel errors proportional to the component signs of q. The remaining discrepancy lies along b and can be absorbed by an arbitrary per-epoch nuisance. This proves sharpness for the unrestricted raw model too. Strict inequality is needed for disjoint error sets. If U=0, G=0, z∈(π/2)ℤ, or ω=0, the threshold is zero and there is no all-phase guarantee. At b=0 use G=\|k\|∞; at b≠0 and k∥b use G=0 and the explicit nuisance absorption above. The three-reading result does not cover finite exposure, correlated errors, uncertain response coefficients, or clock readout drift outside the common direction.

## L4 · Affine nuisance and why projection still matters

If d(t)=d_0+d_1t, temporal second differences annihilate it. For three readings at -T,0,T, Δ²s=s(-T)-2s(0)+s(T)=-2U\cos\psi\sin²z. The phase ψ=π/2 makes Δ²s=0, so a test that keeps only temporal second differences loses that phase completely. This does **not** make the full two-channel record indistinguishable: channel projection still removes the affine nuisance and retains the projected signal's linear component. For a projected-only test the sharp threshold remains ε₃,₂. This is sufficient for the raw affine-nuisance record. The raw record may retain more information, as studied in [R520](../R520/NOTES.md). Temporal annihilation alone is insufficient as a uniform test; projection in channel space (or another statistic retaining the signal component in the nuisance quotient) is needed.

For comparison, if one first compresses the projected scalar record to a residual after fitting a free line, four equally spaced readings give R513 K5's sharp threshold

$$\boxed{\epsilon < \epsilon_{4,2}=\frac{UG}{4}\sin^2z\min(2|\cos z|,|\sin z|)}.$$

The same G follows because bounded channel errors pass through the channel projection with support bound ε\|q\|₁. This four-reading bound is valid but weaker than retaining all three projected readings when b is known: the free-line fit discards a signal component that the two-channel quotient preserves. The single three-point second difference loses the ψ=π/2 branch. The two adjacent differences for four readings retain complementary quadratures as in R513. For arbitrary d(t), temporal annihilation cannot guarantee nuisance removal, and the known channel projection is necessary in this two-channel model. At zeros of either displayed threshold, no all-phase guarantee follows. For small z, ε₃,₂∼UG z²/4 and ε₄,₂∼UG z³/4, with z dimensionless.

## L5 · Uncertain direction and nuisance magnitude

Suppose b=Bv, where B≥0, \|v\|₂=1, and the analysis uses unit q₀ perpendicular to a nominal unit direction v₀. If the true direction is within angle α of v₀, with 0 ≤ α ≤ π/2, then |q₀·b|≤B|\sin α|. If additionally |d(t)|≤D, the projected nuisance is bounded by BD|\sin α|. The scalar effective error is therefore at most

$$\delta_{\rm eff}=\epsilon\|q_0\|_1+BD|\sin\alpha|.$$

Provided q₀·k≠0, replace ε\|q\|₁ by δ_eff in R513's scalar threshold; equivalently the sufficient (and worst-case sharp for only these independent amplitude bounds) condition is

$$\epsilon\|q_0\|_1+BD|\sin\alpha|<\frac{U|q_0·k|}{4}\sin^2z\min(1,2|\cos z|)$$

for three readings, or replace the last phase factor by min(2|cos z|,|sin z|) for four readings. If α=0 or B D=0 this reduces to the known-direction result. If α>0 and D has no finite bound, there is no positive uniform tolerance for the nominal scalar projection when B>0: choose any nonzero allowed angular error, then scale d until its projected component matches the signal difference. For the full two-channel model, if the two hypotheses can choose different nonparallel admissible directions, their span contains k. Write k as a linear combination of those directions and scale each nuisance by the signal to obtain exactly equal records. This argument requires nuisance histories free at each sample. It cannot be applied to a fixed common direction or to a shared affine history without further work. Direction uncertainty cannot be treated as a small harmless correction without an amplitude bound.

## Scope and next question

These are deterministic conditional bounds for two channels and an idealized known harmonic. They do not establish clock response vectors, nuisance bounds, sensitivity, or physical detectability. No simulations, measurement data, or empirical claims were used. The frozen five targets are complete; the next useful question is whether finite exposure averaging preserves these projection and sharpness statements for a specified response model.
