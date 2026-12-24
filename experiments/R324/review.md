# R324 · Independent hostile review

2026-12-24. `check.py` replayed: PASS. It was not edited. The derivation below was redone by hand.

**Verdict.** The identity and the inequality are correct. I found no counterexample inside P1–P5′. Four wording errors need fixing. The bearing on measured Ω_K is weak for a lumpy universe.

## Rederivation

Signature (−+++), θ = tr K, unit normal n, lapse N.

- Gauss–Codazzi gives h^ij R_ij = n·∂θ + θ² + ³R − D²N/N. On flat de Sitter both sides are 9H².
- Einstein gives h^ij R_ij = κ(h^ij T_ij − 3T/2) + 3Λ = (3/2)κ(ρ−p) + 3Λ, with ρ = T_nn and p = h^ij T_ij/3.
- N√h(n·∂θ + θ²) = ∂t(√h θ) plus a shift divergence. √h D²N is a divergence. Both vanish on compact or periodic slices.
- With Λ = κ⟨−ρ+3p⟩/4: **⟨³R⟩ = (3/4)κ⟨ρ+p⟩ − [∫√h θ d³x]ᶠᵢ / ∫√−g d⁴x.** This agrees with NOTES.
- NEC with k = n ± e_i gives ρ ± 2T(n,e_i) + T(e_i,e_i) ≥ 0. Adding the two signs gives ρ + p_i ≥ 0, and averaging over i gives ρ + p ≥ 0. This holds for every n, so tilt, flux and anisotropic stress are covered. ρ and p are what the normal observer measures, so ⟨ρ+p⟩ depends on the slicing.
- Canonical scalar with any V: ρ+p = (n·∂φ)² + |Dφ|²/3 ≥ 0. V cancels.
- Flat sheared dust: Vdot² = (3/2)s² + 3MV − 3LV² and L = ⟨ρ⟩/4 give 2 sin α + (π−α) cos α = 0. On [0, π/2] both terms are ≥ 0 and never vanish together. Correct.
- Cut witness (α = π/3): ⟨V⟩ = 1/4, ⟨ρ⟩ = 4/3, V4 = 0.13390, Θf − Θi = sin(1.558785) − sin(2π/3) = 0.13390. So the end term is −1.000 and (3/4)⟨ρ⟩ = +1.000, giving ⟨³R⟩ = 0. The identity holds. `check.py` does not assert this; adding it would be a good test.

## Findings and exact fixes

1. **End condition with a non-uniform lapse.** ∫√h θ is not dV/dt of the slicing, which is ∫N√h θ. "Total volume not shrinking" can therefore be read wrongly. Fix P4′: "∫√h θ d³x (the rate of change of the slice volume per unit proper time, equal on every part of the slice) is ≥ 0 on the initial slice and ≤ 0 on the final one. This is not the t-derivative of V unless N is constant on that slice."
2. **F03 contradicts F02.** "No witness exists with matter obeying the NEC" is false, because the cut witness is NEC dust. Fix: "No witness that also meets P4′ exists with matter obeying the NEC." RUN-001 F03 is already worded correctly in substance.
3. **Prior art statement is out of date.** "No search was made" should be replaced by the section below. Kaloper–Padilla also say, straight after eq. 47, "Small inhomogenous universes may evade this". R324 should quote that sentence and say what it changes: under P4′ they cannot evade ⟨³R⟩ > 0, although a local background k is not fixed.
4. **Verdict wording.** F05 "Flat is excluded too" should read "Everywhere-flat slicings are excluded under P4′". NOTES "The counterexample the plan looked for ... does not exist" should add "under the end condition".

Optional strengthening, to be checked before use: if N is constant on the end slices (or θ has one sign on them) and V → 0 at both ends, the mean value theorem gives cuts with the right signs. P4′ is then automatic and no limit of θ is needed. A CMC slicing from θ = +∞ to −∞ would do this. Its existence for crushing singularities with R_ab u^a u^b ≥ 0 (Marsden–Tipler, from memory, not opened) would reduce the weakest step for such matter. Dust with Λ < 0 satisfies that condition.

## Attempts to break it

- **3-torus.** T³ admits no metric with ³R > 0 everywhere, and ³R ≥ 0 everywhere forces flatness (Schoen–Yau, Gromov–Lawson; from memory). A positive integral is still easy. For h = u⁴δ, ∫³R √h d³x = 8∫|∇u|² d³x > 0. So there is no topological contradiction. The result says something sharper: on T³ no admissible slicing can be flat throughout or have ³R ≤ 0 throughout. ³R must take both signs, and the positive average is made entirely by inhomogeneity. This agrees with the Bianchi I no-go. No size estimate was made, so it is unknown whether the real universe could supply it.
- **Black holes.** A slice that hits a singularity has an inner boundary. The D²N and shift fluxes and the θ flux then do not vanish automatically. The slicing must avoid the singularities until the final limit. Hawking evaporation and other quantum effects violate the NEC. This is a real gap, already named as the weakest step.
- **Slicing dependence.** There is no inconsistency. Both sides change with n, and the inequality holds separately for every admissible slicing of the same region. A slicing that violates it must violate P3′ or P4′. ⟨R⟩ = 0 must hold on the region used, or in the limit of cuts.
- **Integrability.** "> 0" needs ρ+p > 0 on a set of nonzero measure, and finite or cut-limit averages. A pure constant-potential history has ρ+p = 0 and gives only ≥ 0.

## Verdict per target

| Target | Verdict |
|---|---|
| F01 identity | Accepted |
| F02 flat anisotropic and ³R ≤ 0 | Accepted. The Bianchi I–VIII sign is from memory, as stated |
| F03 matter | Accepted after fix 2 |
| F04 size today | Accepted: shear cannot flip the sign of the average. No statement about magnitude today |
| F05 observation | Accepted after fix 4. For lumpy universes it does not yet constrain measured Ω_K without a representativeness premise |

## Bearing on measured Ω_K

In exact FRW, k has one sign for all time, so a secure open detection contradicts P1–P5′. In a lumpy universe Ω_K is a fit to the observed region today. ⟨³R⟩ is weighted by 4-volume over the whole history and all of space, and is dominated by large-volume epochs that may lie in the future. The theorem gives no lower size of |Ω_K| today.

## Prior art (limited search, two passes plus one paper)

- Kaloper–Padilla, arXiv:1406.0711, section 4. Text extracted and read at eq. 47. It gives the FRW identity, says it "would appear to have ruled out" open and flat universes, calls that hasty because of Planckian cuts, and concludes that large old FRW universes require k = 1. This is direct prior art for the sign. R324 extends it to lumps and shear, conditionally on the end condition.
- Barrow–Shaw, arXiv:1007.3086 and 1105.3105. Search summary only. A different action whose averaged constraint predicts closed curvature, Ω_k0 ≈ −0.0055. Related, not the same result.
- Buchert, gr-qc/9906015. Search summary only. Spatial-domain averaging and curvature from backreaction, not this 4-volume statement.
- I found no statement of the inhomogeneous ⟨³R⟩ identity. This does not establish novelty. The identity is one line from a textbook equation.

## Accepted plain wording

"If the unadopted global closure holds, and the universe has a finite history that does not end with its total volume still growing or begin with it shrinking, then spatial curvature averaged over all of space and time must be positive, however lumpy or sheared the universe is. This assumes Einstein's equations, matter that never has negative ρ+p, and a smooth slicing into closed spaces, which has not been shown to exist for a universe with black holes. It is a statement about that grand average, not about the curvature we measure nearby today."

## Weakest step

The existence of one global compact slicing, from first to last singularity, with vanishing boundary fluxes and the correct sign of ∫√h θ at both ends. The step from the grand average to local Ω_K is not a weak step but a missing one.
