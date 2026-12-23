# R197 · Source scope and nonlinear control

[Plan](PLAN.md) 5dbc0f3f6477ebd5484531f7cefd02e986699974. EUREKA inputs ed50fc7b0b25ad516925b4e1cb6a8d1714b5cf76. STO [theory S1–S4](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md?plain=1#L67-L70) and [scale assumptions](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/scale.py#L3-L23) are pinned at 27f8d868ed16cc121bd908dd641cb5859611d6a4.

## F01–F04 · What carries over?

- S1 cancels a common scaling in simultaneous ratios. S2 differentiates a mass ratio for a linear mass model. In energy units write mᵢc² = aᵢΛ + bᵢv. Here v denotes the Higgs energy in joules, unrelated to speed. [R170/C](../R170/RUN-001.md) distinguishes transition gaps from total rest energies. R197 imposes the proportional rates κᵢ(aᵢΛ + bᵢv), with fixed κᵢ > 0 in Hz/J. S3 needs a separate dynamical law. No force or acceleration follows from the count table.
- S4 factors instantaneous rate minors. Integrating preserves the linear form because the coefficients are fixed and every species samples the same local proper-time window in each column. The integrals L = ∫Λ dτ and H = ∫v dτ have units J s. Multiplication by κᵢ gives real unwrapped cycles. Window lengths are already included. No synchronized remote readings or coordinate-time substitution are required.
- As in [R196](../R196/RUN-001.md), H/L averages v/Λ with weight Λ dτ/L. Equal H/L across windows need not mean a constant local ratio. A shared change varying within a window can change this weight. A scalar gain applied to a completed column cannot.
- Row gains must be fixed across windows and column gains common to all species. Positive diagonal scaling preserves rank, minor signs and cross ratios. Arbitrary cell gains destroy these tests. Reconstruction with known relative row calibration must account for both instrument gains and κᵢ. Unknown column gains prevent determination of absolute integrated scales.

## F05 · Two scales can generate three independent response rows

Keep the first two energy responses Λ and v. Replace Λ + v in the third by v²/Λ. The new response is positive, in joules and homogeneous of degree one, so S1-type scaling still holds. Take three one-second windows with Λ = 1 J throughout, v = 1, 2, 3 J respectively, all κᵢ = 1 Hz/J and unit gains. The cycle matrix is

$$
\begin{pmatrix}
1&1&1\\
1&2&3\\
1&4&9
\end{pmatrix}.
$$

Subtract the first column from the other two. The determinant is 8 − 6 = 2. Positive row and column gains leave it nonzero. This rules out the two-column linear response representation under the stated sampling and calibration assumptions. It does not require a third physical scale.

For varying profiles the third response integrates to ∫Λ(v/Λ)² dτ. Replacing it by H²/L discards L times the weighted variance of v/Λ. A vanishing determinant on a restricted set of windows cannot certify a linear law either. Repeating one state in all windows makes even the nonlinear example rank one.
