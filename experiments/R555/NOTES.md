# R555 notes · E-512 · Session 75

## Scope and pins

Executed the frozen `experiments/R555/PLAN.md` at EUREKA commit `d8c99aa411f282c1d148d13883b245bd46550c8c` (plan commit). The checkout HEAD is the same commit, on `research/R549-four-gates`; the coordinator owns Git operations. Development context is the plan's stated EUREKA commit `1993972` and records R511–515, R538, R540, R543, R545–553. The read-only physical-context source is SPECIAL-THEORY-OF-OBJECTIVITY commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. R553 and R552 inputs inspected locally are pinned in their own notes (R553 plan `fe588473b2f971c7ce58a85d24097c40fbf66efc`; R552 inherited R545 `93cf91af597d1b0db880c2ef7c65a7caaad2b828`). They provide context, not independent evidence for R555.

Conditional premises: dimensionless readings, positive `T`, `H=2/(3t)`, proper times `jT`, one additive constant `b`, known positive calibrated response to the square, and nonnegative incoherently added mode weights. Point law is `y_j=b+Σ A_i sin²(j p_i)/j²`, `p_i=ω_iT>0`, `A_i≥0`. For gates, one common normalized nonnegative probability law `w` for `r=t/(jT)`, supported on `[1−h,1+h]`, `h<1`, replaces the point integrand by `sin²(jp_i r)/(jr)²`. This gate convention is a premise, not a measured exposure model. `y_j`, `b`, and `A_i` are dimensionless; `p_i,r,h` are dimensionless. The additive zero cancels in differences. No new data, simulations, or external research were used.

## Five targets

**AZ1 — raw contrasts before normalization.** Define exactly in the requested order
`d0=y1−y2`, `d1=3d0/2−9(y1−y3)/16`, and `d2=(y1−y4)/4−5d0/4+2d1`. These are linear contrasts and annihilate `b`. They are not scale-normalized observables; retain their raw units and values through the comparison. The check verifies the rational coefficient expansion without dividing by `d0` or any other contrast.

**AZ2 — direct trigonometric identity and gate moment.** The direct identity is `sin²(jpr)/(jr)² = [1−cos(2jpr)]/(2j²r²)`. For normalized `w`, set `Z=∫r⁻²dw>0` and `dν=r⁻²dw/Z`. Then each mode's gated contribution is `A_i Z E_ν[sin²(jp_i r)]/j²`. Thus the exposure induces a positive normalized moment measure `ν`, with one common positive scale `Z` for all four gates. This is a measure change derived directly from the trigonometric identity; it is not a point-frequency replacement. It preserves positivity and linear sums. Exact control checks the identity for j=1,…,4 and the push-forward normalization algebraically.

**AZ3 — continuous-band hard width bound.** Let `g_{j,p}(r)=sin²(jpr)/(jr)²`. Differentiating directly gives
`g' = (p/(jr²)) sin(2jpr) − 2 sin²(jpr)/(j²r³)`.
Consequently, for every `p∈[p₋,p₊]`, `r∈[1−h,1+h]`, and j=1,…,4,
`|g'| ≤ M_j := p₊/[j(1−h)²] + 2/[j²(1−h)³]`.
The pointwise full range across the entire gate support is at most `2h M_j`; any normalized continuous exposure differs from its center value `g_{j,p}(1)` by at most `h M_j`. These are hard bounds from the mean-value theorem, uniform in the continuous frequency band and not a scan. For a finite nonnegative mixture with total weight `S=ΣA_i`, the corresponding bounds are multiplied by `S`. In the induced `ν` representation, the common factor `Z` must also be retained; `Z≤(1−h)⁻²`. These conservative bounds establish continuity and control exposure width, but alone do not prove a uniform exclusion margin against every one-mode competitor. That stronger margin is unresolved here.

**AZ4 — finite-width one-mass correction and exact witnesses.** For one fixed mass with phase parameter p and common exposure density w, put z(r)=sin²(pr). Directly from the gated law, for i=0,1,2,

`d_i = A ∫ r⁻² z(r)^(2+i) dw(r)`.

For d0 positive, normalize the measure to dμ = A r⁻² z² dw / d0. The coefficient A is part of the numerator. The ratios d1/d0 and d2/d0 are the mean and mean square of z under μ. Therefore

$$d_0d_2-d_1^2=d_0^2\\operatorname{Var}_{\\mu}(z)\\ge0.$$

An explicit continuous control has h = 1/3 and a uniform density on [2/3,4/3]. Fix the **same mass** p = π/4 throughout the gate. Here $z(r)=\\sin^2(\\pi r/4)$, so $z'(1)=\\pi/4>0$. The normalized weight is positive in a neighborhood of r = 1. Hence z has strictly positive variance. A single physical mode violates the zero-variance point identity even in the absence of reading errors. If d0 is zero, all weighted terms vanish and normalization is undefined.

For the requested exact positive two-point exposure, take p=π/4, h=1/3 and equal exposure masses at r=1±h. The phases are π/6 and π/3, so z=1/4 and 3/4. The raw moments are `(d0,d1,d2)/A=(117/512,279/2048,765/8192)` and the exact determinant is `729 A²/262144>0`.

The upper bound follows from `|d(sin²(pr))/dr|=|p sin(2pr)|≤p`: on an interval of radius h the z-range is at most 2ph, and any probability variance is at most one quarter of its squared range. Hence `Varμ(z)≤(ph)²`, and `0≤d0d2−d1²≤d0²(ph)²`. This is a one-frequency finite-width bound, not a frequency scan.

The old two-mass claim is retained as a failed one-mass control: phases π/6, π/3 and coefficients A,A/9 give `y/A=(1/3,5/24,1/9,5/96)` and determinant `A²/1024`; it proves a positive mixture can have positive determinant, but says nothing by itself about one mass. The unequal-profile control in `check.py` gives an exact negative determinant, demonstrating that the common-profile premise is necessary for the moment representation. No normalization by d0 is used in the raw reported determinant.

**AZ5 — boundary of the result.** Equal relative exposure profiles are essential to the common measure and variance identity. Unequal gate profiles instead have four different measures/scales, and the moment reduction no longer applies. Nodes are retained by the sine square; no division by a mode value is valid. An unknown origin changes r and phase jointly; the stated support about r=1 then does not identify it. The free additive b is removed only because it is common. These cases are obstructions to transferring AZ2–AZ4, not evidence that a different model is excluded.

## Limitations and interpretation

The regular-origin motivation and matter-era equation are conditional context only; R555 does not derive observational truth of that cosmology, the oscillator law, clock response, gate profile, or common zero. Exact symbolic checks certify the stated identities and rational witness, not arbitrary TeX or physical realizability. AZ3 is a conservative exposure-width certificate, not a complete continuous-band model-selection proof. The two-frequency point witness shows non-uniqueness of the stated summaries, not a verified exact alias to a one-mode record. No empirical claim, priority claim, or novelty claim follows.

## Reproduction

Run from the repository root with the expected Python 3.12.16 and SymPy 1.14.0:

```sh
.venv/bin/python -B experiments/R555/check.py
```

Full command output, initial failed control, and independent arithmetic replay are in [RUN-001](RUN-001.md). Source code is [check.py](check.py).

[Challenge 1](review.md) · [Challenge 2](review-2.md) · [Challenge 3](review-3.md) · [Full replay](results.txt)
