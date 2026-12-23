# R198 · Independent hand review

2026-12-23 · [Plan](PLAN.md) c7adb01 · [Run record](RUN-001.md). I reconstructed the interval and cycle tests before reading the draft. The review concerns positive complete count tables with co-located measurements, stable row gains, common window factors and a Cartesian box of log errors.

**F01 · Pass.** Vanishing log rectangles give yᵢⱼ = yᵢ₁ + y₁ⱼ − y₁₁. Exponentiating gives an exact positive product fit. Relative factors within each set are determined, while absolute normalization can move between the sets. A fit alone cannot prove constant instantaneous ratios. The [source control](sources.md) inserts a zero-integral perturbation invisible to a finite list of windows.

**F02 · Pass.** Four absolute log errors of at most ε change the contrast by at most 4ε. Opposite diagonal corrections attain that limit. For rows (1,1),(1,2) the threshold is ln(2)/4. Known equal effective row factors force agreement within each corrected column, requiring ln(2)/2. Equal intrinsic rates alone would not impose that constraint under unknown relative gains.

**F03 · Pass.** The edge directions give the upper and lower bounds on rᵢ−cⱼ. Alternating sums reverse sign on reversal while the tolerance cost is unchanged. The two indexing conventions in the run and [construction](construction.md) enumerate the same set of cycles. Removing nonnegative loops gives finite shortest distances even at a tie. Exponentiate the negative column potential for the physical column factor. With only one row or column the threshold is zero.

**F04 · Pass.** Each row difference has range 3. No rectangle requires more than 3/4, yet the diagonal minus the cyclic negative entries totals 6, requiring tolerance 1. The zero log table attains it. The determinant of the actual counts is (e³−1)²/e³ > 0. This last assertion rejects the exact affine fit only. The fixed-response threshold does not solve the noisy affine problem.

**F05 · Pass.** At equal integrated scale ratios the models can coincide. The rows (1,1),(1,2) can instead arise from two ordinary positive transition rates on common proper-time windows despite rejecting the fixed-relative null at zero error. Unknown cell gains or unmatched durations are separate violations of the model. The forward counts alone cannot choose a kinematic theory.

The chapter text agrees with these hand checks. Exact replay `.venv/bin/python -B experiments/R198/check.py` passed. No material corrections required.
