# R537 · Finite averages and weak clock tests

E-494 execution of the frozen plan at `8a9276f`. Conditional analytical result under the undamped oscillator model and finite-exposure framework in R511–513, R515 and R531 as pinned by the plan. No data, fitting, phase scan, or claim of experimental availability.

## AH1 · Exposure kernels and the signed target

Work on a compact proper-time interval `I=[a,b]`. A normalized exposure kernel `w_i(t)≥0` is integrable with `∫_I w_i dt=1`; it has units time⁻¹. Its reported calibrated dimensionless log average is `A_i[y]=∫_I w_i(t)y(t)dt`. Let `W(t)` be a signed integrable target weight and `L_W[y]=∫_I W(t)y(t)dt`. The weight's units determine the target functional; the weak oscillator example below has `W` in time⁻³, so `L_W` has units time⁻². Coefficients multiplying normalized averages then have units time⁻². Unknown constant offsets are handled only when the target and comparison coefficients have matching total mass.

## AH2 · Exact representability from finitely many averages

For fixed kernels `w_1,…,w_n`, an identity

`L_W[y]=Σ_i c_i A_i[y]` for **every** continuous record `y∈C(I)`

holds iff `W=Σ_i c_iw_i` almost everywhere. The forward direction follows because an `L¹` density whose integral against every continuous function is zero is zero a.e.; the reverse direction is substitution. Thus finite averages determine the target on arbitrary continuous records exactly only when the desired weight lies in the finite linear span of their kernels. If it does not, there is a continuous record in the common nullspace of the averages on which the target differs.

If `∫W=0`, any representing coefficients must satisfy `Σ_i c_i=0`, so the test is insensitive to an unknown additive constant in `y`. A nonzero zero-mass signed `W` can, in principle, be synthesized from two specially chosen normalized gates: normalize its positive and negative parts to obtain `w_+`, `w_-`, then `L_W=m(A_+-A_-)`, where `m=∫W_+=∫W_-`. This is a mathematical construction, not evidence that a clock can realize those gates. For a fixed finite set of gates, the span criterion still decides exact implementability.

## AH3 · Undamped oscillator weak equation and polynomial target

In R535's undamped constant-frequency limit, the dimensionless record satisfies

`y'''(t)+4Q y'(t)=0`, with `Q=ω²≥0` in time⁻². Let `T>0`, `s=t/T∈[0,1]`, and choose `ψ_T(t)=χ(s)` where `χ(s)=s³(1-s)³`. Then `ψ_T`, `ψ_T'`, and `ψ_T''` vanish at both endpoints. Three integrations by parts give the exact weak identity

`∫_0^T ψ_T(t)[y'''(t)+4Qy'(t)]dt = ∫_0^T W_T(t)y(t)dt = 0`,

where

`W_T(t)=−T⁻³χ'''(s)−4Q T⁻¹χ'(s)`.

Explicitly, `χ'=3s²−12s³+15s⁴−6s⁵` and `χ'''=6−72s+180s²−120s³`. The weight is signed and nonzero; `W_T(0)=−6/T³` and `W_T(T)=+6/T³`. Its units are time⁻³, and `∫_0^T W_Tdt=0` because `χ,χ''` vanish at the endpoints. Hence the weak test is offset-insensitive and cannot equal a nonzero multiple of one normalized nonnegative exposure average on arbitrary records. Two deliberately designed gates could represent it through AH2, but any preselected set must contain its weight in their span.

The dimensionless frequency scale is `ωT`; the two terms in `W_T` have relative parameter `Q T²=(ωT)²`. For R511's illustrative decade and reference masses, `ωT≈3.55×10⁻⁶` to `2.44×10⁻⁵`, so the `Q` term is small relative to the `T⁻³` polynomial term. This is only a scale comparison, not a sensitivity forecast.

## AH4 · Piecewise constant gate replacement

Partition `[0,T]` into cells `I_j` of widths `Δ_j`, and set the cell-average target weight `W_j=Δ_j⁻¹∫_{I_j}W`. The top-hat gate `w_j=1/Δ_j` on `I_j` is normalized and nonnegative; with signed coefficient `c_j=∫_{I_j}Wdt`,

`Σ_j c_j A_j[y]=∫_0^T W_h(t)y(t)dt`,

where `W_h=W_j` on each cell. Each cell has `∫_{I_j}(W−W_h)=0`, so a constant offset cancels exactly. If `y` is Lipschitz with `|y'|≤L_y`, then

`|L_W[y]−L_{W_h}[y]| ≤ L_y Σ_j Δ_j ∫_{I_j}|W−W_j|dt`.

If also `W` is Lipschitz with constant `L_{W,lip}` (units time⁻⁴), then `∫_{I_j}|W−W_j|≤L_{W,lip} Δ_j²/2`, giving

`|L_W[y]−L_{W_h}[y]| ≤ (L_y L_{W,lip}/2)Σ_j Δ_j³`.

Here `L_y` has units time⁻¹ and the error has units time⁻², as required. The bound tends to zero under mesh refinement. Without a known record regularity bound, no uniform error bound over arbitrary continuous records follows from piecewise gates alone. Signed coefficients are essential because `W` changes sign; the physical exposure kernels themselves remain nonnegative.

## AH5 · Missing support and the role of dynamics

If finitely many gates all vanish on an open interval `J` where `W` is not identically zero, choose a continuous bump `y` supported inside a smaller interval where `W` has fixed nonzero sign. Every average is zero, while `L_W[y]≠0`. The target is then not representable, regardless of how accurately the averages are measured. More generally, if `W` lies outside the span, AH2 supplies an invisible record even when the gates' supports cover all of `I`.

This obstruction is for arbitrary continuous records. An independently justified dynamical prior changes the function class: for a known `ω`, an exact undamped oscillator record is in the finite-dimensional span of `1`, `cos(2ωt)`, and `sin(2ωt)`, and fewer observations may determine a target on that restricted class if the corresponding finite matrix has sufficient rank. Such inversion is conditional on the oscillator law, fixed frequency, calibration, and absence of other drivers. It cannot be used to claim that finite averages recover a general record or to infer experimental availability.

## Scope

The weak identity requires a sufficiently smooth record (three derivatives, or the corresponding weak regularity), known constant `Q`, and the stated endpoint conditions on the test function. Gate replacement adds a Lipschitz regularity assumption. Neither the oscillator equation nor a realizable gate family is established by these algebraic results.
