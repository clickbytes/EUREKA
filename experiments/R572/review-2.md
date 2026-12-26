# R572 · Independent audit after second correction

## Verdict

The revised ordered-gate contrasts and continuous-band compatibility argument are sound under the explicit common-reference, gate-hull and unbounded fitted-amplitude premises. The exact script passes. The “four is minimal” statement is valid only for the particular comparison class and five-reading witness stated here; it is not a universal sample-count theorem.

## Gate contrast and rank

For normalized positive measures on compact, strictly ordered disjoint supports, determinant multilinearity writes the contrast denominator as an integral of the positive Vandermonde and the numerator as that same weight times the point divided difference. Therefore $k!D_k(h)$ lies between the extrema of $h^{(k)}$. This applies separately to the first three gates for $D_2$ and all four for $D_3$, even when widths differ. Both contrasts annihilate the common constant and slope exactly. The four-row affine design has rank two because its distinct gate means give independent columns $1$ and $G_i[t]$; the quotient is two dimensional. The two contrast rows are independent: the $D_3$ functional has nonzero fourth coefficient, while $D_2$ uses only the first three rows. Thus the fixed map is invertible on the quotient. Near-colliding supports preserve exact rank but can make noisy contrasts ill-conditioned.

## Scaling, bounds and extension

The corrected third coordinate uses fixed $\omega_+$, not the running frequency. Its leading sine term carries $\omega/\omega_+$; this factor is retained in the full-band comparison. On the chosen upper two-turn interval, both exposure-averaged jet coordinates remain within the stated coordinate bounds of the same fixed-epoch rotating reference. The Euclidean deviation is below $1/25$, so the response is nonzero and has a continuous relative-angle lift within $(-\pi/2,\pi/2)$. The reference turns twice and the lift spans more than $3\pi$ in absolute net change; every direction is attained. This is directional coverage, not a ball claim.

The selected-interval bound gives $\|v\|\ge24/25$, hence arbitrary contrast $w$ is matched with $A\le25\|w\|/24$ when amplitude is uncapped. For mixture data, the full-band bound with exposure-dependent $\omega/\omega_+$ retained yields $\|w\|\le(26/25)N$, and therefore $A\le(26/24)N$. The latter is a sufficient budget for this construction, not a necessary optimum. Extending an argument that used an arbitrary input $Y$ from the selected interval to mixture inputs over the total prior is justified only by this separate whole-band norm estimate; the revised NOTES states that distinction. If the total prior lacks the full selected turn, either extension fails. A hard cap can likewise remove compatibility.

The normalized gate assumptions matter: positive measures and strict ordering give the positive Vandermonde; overlapping or signed gates do not inherit this proof. The result also removes only one shared affine nuisance over proper time. Nonlinear transfer, independently varying drift, unknown gate profiles, or additional nuisance curvature change the model.

## R570 relation and minimality scope

R570's witness uses a common base frequency $\omega$ and $\lambda\omega$ with $\lambda=2+1/(2n)$; at $n=1200$, $\lambda=2.000416\ldots$. Its rival interval permits frequencies up to $3\omega$, so it contains both generating frequencies and a full continuous band above the $3000/t_c$ threshold at the stated late epoch. Thus R572's premise that the allowed comparison band covers the two R570 generating modes is consistent, not contradictory. R570 separately excludes its specially constructed alternating five-gate pattern using the stated transfer-image and uncertainty premises. R572 says four gates cannot reject the unconstrained one-mode family in its broader affine-nuisance compatibility setting. These are compatible claims because they concern different records and constraints.

In R572's setting, four readings have two quotient coordinates and continuous frequency direction coverage plus free nonnegative gain fits any such contrast; two affine parameters then fit the residual. Three readings have one contrast coordinate, whose sign is attained in the broad band. The stated five-vector counterexample is rejected by the one-mode family under R569's phase assumptions, while an affine line fits no arbitrary five-vector. This supports minimality for that particular conditional comparison. It does not show that every four-reading record is uninformative under narrower priors, bounded gain, known mass, calibrated drift or other extra information.

## Reproduction

Command: `.venv/bin/python -B experiments/R572/check.py` (Python 3.12.16; SymPy 1.14.0; working tree commit 5000de56eb5b03b0ced3fca8dc872dec37c2e99f). Exit status 0. Ordered contrast identities, continuous-box coordinate bounds, phase return and rank-loss controls passed. The script does not independently prove every prose inequality or the physical premises; the review above checks those algebraic bounds and scopes.
