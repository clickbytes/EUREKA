# Independent review · R561 density_final

Reviewed the completed profile-correction estimate associated with `b61100e`. Scope was the BF2–BF5 first-draft gaps, cancellation by the specified radial density, signed response conventions, unknown frequency and amplitude, the dark branch, and the point-drift witness. I changed only this review file. The execution requested for this review was only `.venv/bin/python -B experiments/R561/check.py` (Python 3.12.16, SymPy 1.14.0): exit 0. Its complete output is retained in `results.txt`; the script’s exact identities and rational controls pass. Those controls do not certify the inequalities or continuity arguments below.

## Finding

The completed notes repair the main first-draft defect: with `dw₀=r²dr/Zₕ`, multiplication by the squared regular response’s `r⁻²` envelope leaves a uniform `dr` integral. Thus the R559 interval lemma applies to the *reference* profile, and the reference single-mode implication is independent of frequency and nonnegative amplitude. The BF2–BF4 tolerance claim is a conditional sufficient bound for normalized, independently perturbed profiles with `h=10⁻³`, `ρ=10⁻⁹`, zero-mean `uⱼ`, the same support, arithmetic square readings, and the stated signed per-reading boxes. It is not a universal robustness theorem for arbitrary timing or profiles.

No mandatory algebraic correction found in that scoped estimate. The following scope limits are material: the zero-mean condition and common relative support are doing work; density changes are not arbitrary timestamp shifts; the reference width is positive; and no conclusion is proved for a profile-averaged log, a changed field history, or extra drift. A zero gain or zero response is not covered by dividing through by the gain or normalizing a contrast.

## Re-derivation of radial cancellation and bounds

For `gⱼ(p,r)=sin²(jpr)/(j²r²)`, the reference reading is

`F ∫gⱼ dw₀ = F/(j² Zₕ) ∫ sin²(jpr) dr`.

In the R554 contrasts the double/triple/quadruple-angle coefficients combine pointwise into `dₖ=F∫r⁻² sin⁴(pr) sin²ᵏ(pr) dw₀`; substituting `dw₀=r²dr/Zₕ` gives `dₖ=F/Zₕ ∫ sin⁴(pr) sin²ᵏ(pr) dr`. Setting `x=pr` gives the common uniform interval measure used by R559. The factor `1/p` is common to all contrasts. This cancellation is specific to the stated reference density; it does not hold for a generic normalized profile.

For a perturbed row, `∫uⱼdw₀=0` permits subtracting any row-independent constant from `gⱼ` inside the error integral. When `0<p≤π/2`, `|jpr|<√3` for `j≤4`; `sin(pr)≥pr/2` and `0≤p²−gⱼ≤j²p⁴r²/3`. Hence

`|δyⱼ| ≤ Fρ·16p⁴(1+h)²/3` and `d₀* = F⟨sin⁴(pr)⟩₀ ≥ Fp⁴(1−h)²/16`.

The ratio is bounded by `ρ (256/3)(1+h)²/(1−h)²`, which is below `100ρ` at `h=10⁻³`. The common `p⁴` cancels before taking the low-frequency limit. `F=0` gives zero error and zero contrast; it must not be put into a normalized ratio.

For `p≥π/2`, `|sin(jx)|≤j|sin x|` gives `gⱼ≤g₁`. Writing `z=sin²(pr)` and using the zero-mean condition,

`|δyⱼ|≤Fρ⟨z⟩₀/(1+h²/3) ≤ (ρ/⟨z⟩₀)d₀*`,

where the last step is `⟨z²⟩₀≥⟨z⟩₀²`. For phase length `L=2ph`, the interval mean is `⟨z⟩=(1−cos(2a+L)sin(L)/L)/2 ≥ (1−|sin L|/L)/2`. On `πh≤L≤1`, the elementary sine bound gives `⟨z⟩≥L²/16≥9h²/16`; for `L≥1`, the R560 sinc bound gives `⟨z⟩≥1/16`. Therefore the relative row error is at most `16ρ/(9h²)`, below `1/500` at the declared values. This bound is uniform in `p` and removes the unknown `F` from the relative comparison, but it degenerates as `h→0`; it supplies no positive point-gate tolerance.

For BF4, the four row perturbations imply a coordinatewise reference/actual discrepancy bounded by `d₀*/500`; this is valid even when the four `uⱼ` differ. Combining the two per-hypothesis boxes gives the stated `52·10⁻⁶ A` tube around the true point record (the reference-shape and perturbed-shape errors each contribute at most `10⁻⁶ A`, with `2A/40000` from the boxes). The first signed contrast then yields

`(1−2/500)d₀* ≤ A(3/512+104·10⁻⁶)`, so `d₀*<0.007A`.

The competitor’s reference record is consequently within `(52·10⁻⁶+7·10⁻³/500)A < 10⁻⁴A` of the point center record. R560’s two strict signs, each with margin exceeding `A/2000` under its reference single-mode theorem, exclude it. This argument handles any finite competitor frequency and amplitude because the preceding bounds are relative to its own `d₀*`; when `F=0`, `d₀*=0` and the positive first contrast of the target already contradicts the tube inequality. The comparison uses signed contrasts, not a division by an observed contrast.

## Signs, unknowns, and dark branch

The square amplitudes in the mathematical comparison are nonnegative. For a clock `Y=Y₀+kS` with known finite `k≠0`, first transform to `(Y−Y₀)/k` (or apply the contrast and divide by `k`); if `k<0`, raw contrast signs reverse, while normalized square-response signs do not. Error radii scale with `|k|`. If `k` is unknown in sign, zero, mode-dependent, or differs between hypotheses without a transfer calibration, the stated test does not follow. Likewise, unknown common additive zero cancels because both contrast coefficient rows sum to zero; unknown time-varying offsets do not.

At a dark point gate (`sin p=0`) the point contrast is zero and `d₁/d₀` is undefined. At a positive-width reference gate, isolated nodes do not make the integral dark: `sin⁴(pr)` is positive except at a discrete set, so `d₀*>0` for `F>0`. The `F=0` branch is dark at every width. BF2 handles it without normalization, and BF4 treats it separately. The claims should retain this distinction.

## Independent point-drift witness

Take a single mode centered at `p=π`. At relative coordinate `r=1+v`,

`gⱼ(π,1+v)=sin²(jπv)/(j²(1+v)²)`,

which is zero at `v=0`, positive for every sufficiently small `v>0`, and has expansion `π²v²+O(v³)` for each `j=1,…,4`. Given any finite strictly positive target vector `U`, choose finite `F>maxⱼ Uⱼ/gⱼ(π,1+ℓ)` for an allowed `ℓ>0`. Continuity gives, independently for each row, `vⱼ∈(0,ℓ)` with `F gⱼ(π,1+vⱼ)=Uⱼ`. A common additive zero can move any finite four-vector into the strictly positive orthant, so this construction defeats a universal separation claim based on timestamp displacement alone, however small the allowed positive `ℓ` is. It does not refute the common-profile result or the density-bounded BF2–BF4 statement.

The exact row realization uses a point gate. To realize positive-width gates, choose narrow intervals around a low point near zero response and a high point whose response exceeds `Uⱼ/F`; continuity keeps their averaged responses on opposite sides of the target, and a convex mixture sets the average exactly. The supports can be contained in the allowed timing neighborhood but must be allowed to differ by row. This is the independent-profile freedom that the witness needs. A requirement of one common profile, or the BF2 relative-density constraint around `dw₀`, blocks this construction.

## Universal-claim challenge and disposition

The broad conjecture that the signed two-contrast exclusion survives all small timing uncertainty is false under independently movable gate supports and unbounded competing amplitude, by the witness above. The narrower density theorem remains conditional and sufficient, not necessary. It does not establish a universal detector result, empirical exclusion, robustness to arbitrary profile perturbations, or a uniform limit as gate width vanishes. The exact script passes its stated symbolic controls; R559 supplies the interval proof used by the argument, while the independent calculations above check the reduction and budget chain. No other study was executed or edited.
