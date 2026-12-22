# R160 · Arm E: four-speed departure from the quadratic

## Question and scope

For matched endpoints define the R159 observable `Y(r)=E-v Δp`, with `r=√(1−v²/c²)` and `0<r<1`. Under its stated transfer model,

`Y(r)=Q−m−j/2 + m r + (j/2)r²`,

where `Q,m,j` are energy changes in joules. This arm asks what four speed magnitudes can establish about departure from this quadratic. It does not interpret such a departure as a new physical channel without additional calibration and system-boundary premises.

## Four-speed discriminator

For four distinct `r_i`, let `D₃=Σ_i Y_i/∏_{k≠i}(r_i−r_k)`, the third divided difference. Every quadratic gives `D₃=0`; thus a nonzero exact `D₃` falsifies the common-endpoint quadratic model. For the R159 control `Q=10 J, m=8 J, j=2 J`, the four chosen settings `(4/5,3/5,1/2,1/3)` give `Y=(201/25,154/25,21/4,34/9) J`. These are constructed exact values, not measurements.

An adversarial witness makes the first three readings exactly unchanged while changing the fourth:

`Y_a(r)=Y_0(r)+a(r−r₁)(r−r₂)(r−r₃)`,

where `a` has units J. Its four-point divided difference is exactly `a`, so the fourth-speed residual is `a∏_{i=1}^3(r₄−r_i)`. The discriminator detects nonquadratic behavior under the exact shared-calibration premise; it does not uniquely identify its cause.

## Finite-data obstruction from an admissible Legendre perturbation

Four sampled speeds cannot establish that the generating law is quadratic between samples. A direct counterexample uses an even perturbation of a convex Hamiltonian. Change one endpoint only. Here M is a mass (kg), p_i=M c √(1−r_i²)/r_i. Set

`φ(p)=p⁴∏_{i=1}^4(p²−p_i²)²`, `H_ε(p)=√(M²c⁴+c²p²)+εφ(p)`.

The new factor preserves rest energy and curvature. The units of ε are J divided by momentum to power 20. At every sampled `p_i`, both `φ(p_i)=0` and `φ'(p_i)=0`. Therefore the energy and conjugate velocity `v=H'(p)` at each sampled state are unchanged, while `H_ε` differs away from the finite sample set. On any compact momentum interval, the baseline has strictly positive Hessian. Since `φ''` is bounded there, choosing `|ε| < min(H₀'')/max(|φ''|)` (with the zero-maximum case trivial) preserves strict convexity. Further reduce the amplitude using the positive compact speed margin divided by the maximum absolute perturbation slope to keep speeds subluminal. The perturbation is even, smooth, has energy units after assigning ε the corresponding coefficient units, and admits a Legendre transform. This is a finite-data obstruction, not evidence that the perturbation describes a real subsystem. The exact script verifies the four double zeros algebraically.

## Quantitative regularity bound

If the calibrated `Y` is three times differentiable and `|Y'''(r)|≤K` on the interval spanning the four settings, the error at `r₄` from the quadratic interpolant through `r₁,r₂,r₃` obeys

`|Y(r₄)−q₂(r₄)| ≤ K |(r₄−r₁)(r₄−r₂)(r₄−r₃)|/6`.

Here `K` has units J because `r` is dimensionless. For the chosen settings the factor is `7/2025`, so the bound is `7K/2025 J` when K is expressed in joules. A residual larger than this bound, after adding the stated measurement-error allowance, excludes every calibration function satisfying that regularity bound. This conclusion is conditional on a justified bound for the full calibrated observable, including timing and channel errors; no such physical bound is supplied here. Without it, a smooth calibration drift can account for any finite residual.

## Exact check and limitations

Run `python experiments/R160/four.py`. It checks the divided difference, the cubic witness, the Legendre perturbation's values and slopes at sampled momenta, and the interpolation-error factor using exact SymPy arithmetic. It performs no sampling, gridding, fitting, or empirical comparison.

The fourth speed gives a falsifier for the quadratic premise and a regularity-based residual bound. It cannot determine whether a departure is a physical state contribution, a shared calibration function, an endpoint mismatch, or an omitted support term. The finite-data Legendre construction shows why finite agreement alone cannot establish the functional law.
