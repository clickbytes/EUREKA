# R511 · A clock test at a zero of the quadratic field

E-468 · 2026-12-26 · [plan](PLAN.md) · [symbolic checks](check.py) · [output](results.txt) · [review](review.md) · [run](RUN-001.md)

**A vanishing drift can hide this field. A vanishing drift and curvature together cannot hide a nonzero solution under the assumptions below.** The expected scale at a node is tiny. No experimental sensitivity to this curvature is claimed.

## Assumptions and sources

At EUREKA 3951ac19d2d22c899bab311dbb90b50f525e0a7d use the [R492 model](../R492/joint.py), [R496 equation and node objection](../R496/review.md), [R486 constants](../R486/quadratic_medium.py) and [R490 share caveats](../R490/NOTES.md). This is an analytical consequence of one proposed STO extension. It assumes the dynamics in addition to the STO scale ratio. No sibling lab was edited or used as observational evidence.

Use cosmological proper time, a homogeneous scalar, natural units and reduced Planck mass M. Write $g=C/M^2>0$. A co-moving clock ratio, converted to changes in log Higgs to strong scale ratio using a known nonzero sensitivity, reads

$$y=y_*+g\phi^2/2,\qquad \ddot\phi+3H\dot\phi+\omega^2\phi=0.$$

The constant calibration offset is unknown. All other clock sensitivities must be held fixed or removed. No sources, gradients, or readout drift. Assume continuous coefficients and positive instantaneous squared frequency. H and ω may vary. A local clock must sample the same field for a cosmological comparison.

## I1–I3 · Exact instantaneous result

Set $D=\dot y$ and $B=\ddot y+3H D$. Differentiation gives $D=g\phi\dot\phi$ and $B=g(\dot\phi^2-\omega^2\phi^2)$. Completing the square gives

$$N=\sqrt{B^2+4\omega^2 D^2}=g(\dot\phi^2+\omega^2\phi^2).$$

Hence $y-y_*=(N-B)/(4\omega^2)$ and $g\dot\phi^2=(N+B)/2$. No division by the field or drift is required. N has units of inverse time squared. It tracks twice the instantaneous effective oscillator energy density times g. It need not be conserved, and a medium term need not belong to the bare field energy.

At D = 0, positive B identifies a zero crossing and negative B a turning point. Both zero force zero field and velocity, hence the trivial solution by uniqueness. A zero frequency can instead hide a static nonzero field. A zero coupling or insensitive clock is silent. The sign of the field and the split between coupling and amplitude remain unknown. The identity requires a specified frequency for reconstruction. The simultaneous-zero obstruction only needs its strict positivity.

## I4 · Scale at a node

For illustration only, set the instantaneous kinetic density at the node equal to $3M^2 H_0^2\Omega_m x$, with C = 1, $H_0=67.4/(977.8\times10^9)$ per year, $\Omega_m=0.315$ and x = 0.0085. This borrows a benchmark share from a related model. It supplies no lower bound. Then

$$\ddot y=N=6C H_0^2\Omega_m x=7.6331\times10^{-23}\ {\rm yr}^{-2}.$$

Over ten years the leading change is $3.82\times10^{-21}$ and the leading end drift is $7.34\times10^{-6}$ of R492's N5 scale of $1.04\times10^{-16}$ per year. N5 is a drift comparison. It supplies no measured curvature error.

## I5 · Three readings in the undamped constant-frequency limit

Restrict to $H=0$ and constant ω. At times −T, 0, T write $y=y_*+U\cos^2(\theta+\omega t)$, $z=\omega T$, $P=y_+-y_-$ and $Q=y_++y_--2y_0$. The angle addition identities give

$$P=-U\sin(2\theta)\sin(2z),\qquad Q=-2U\cos(2\theta)\sin^2 z.$$

Thus $D=\omega P/\sin(2z)$ and $B=\omega^2 Q/\sin^2 z$ at the center. Insert into N to recover $2\omega^2 U$. At integer multiples of π all differences vanish. At odd multiples of π/2 only Q survives in general, and even it vanishes for θ = π/4. Three samples can therefore miss a nonzero solution.

With per-reading absolute errors ≤ ε the errors in P and Q are bounded by 2ε and 4ε. At small z the resulting derivative error bounds approach ε/T and 4ε/T². For T = 10 years **on each side**, the N12 free mass endpoints 7.4 and 50.8 in units of $10^{-30}$ eV give z of 0.00000355 and 0.00002436. Recovering the signed component U cos(2θ) from the even difference multiplies Q by factors of about 40 billion and 0.84 billion respectively. The exact harmonic node change agrees with the leading estimate to relative error below $3\times10^{-10}$. This check does not bound cosmological damping or clock systematics.

Reproduce with `python -B experiments/R511/check.py`. No simulations or novelty assessment.
