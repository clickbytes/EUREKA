# Special Theory of Objectivity · derivation tree

Original design, 2026-12-23. The [chapter index](#chapter-index) tracks execution. The original graph below records proposed dependencies. Start with A12 (shared premises), A10 (constants), A09 (mass) and A08 (rates). Keep the [ranked queue](NEXT-FIVE.md) available for later comparison.

**First question.** If the ratio of two masses changes, what would we need to predict a change in the ratio of two clock frequencies?

[STO theory, S2, S3, E6 and O6](../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md) and [upstream plan](../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/plan.md) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 supply candidates for reconstruction. The separate objectivity lab supplies no premises here. EUREKA baseline 5da082d203f21982810a5dfd20c126dfd6e72bc3.

## Dependency tree

```mermaid
flowchart TD
 D["D · Events, units, frames and allowed changes"] --> X["X · Dimensionless scale ratio"]
 X --> M["M · Composition model for masses"]
 X --> C["C · Transition model for clocks"]
 M --> F["F · Force law and differential fall"]
 M --> B["B · Compare sensitivities"]
 C --> B
 B --> N["N · Eliminate shared variation if possible"]
 F --> G["G · Spatial and temporal comparisons"]
 N --> G
 D --> P["P · History, proper time and phase"]
 P --> C
 P --> T["T · Stress trace and closed systems"]
 T --> L["L · Optional global closure"]
```

Arrows give the order of questions. Each physical law needs its own premises. At D record what changes under coordinates, common units, reference clock, monotone history labels and renormalisation scale. Check whether any changes overlap. Keep the prescription for running parameters fixed when comparing events.

## First batch · five linked targets

Use two local comparisons at matched events 1 and 2, positive masses and frequencies, the same observer convention and a fixed environment. Use energy units for both the Higgs scale v and the QCD scale Λ_QCD. Here v is unrelated to velocity. All equations below are inputs or targets for review.

| Node | Derivation to request | Test that could stop the route |
|---|---|---|
| X | Set x = v/Λ_QCD. Derive which ratios survive a common rescaling at each event. | Vary both scales together. Distinguish units from physical variations relative to a third scale. |
| M | Assume mᵢc² = aᵢΛ_QCD + bᵢv with fixed dimensionless coefficients. Recover S2 by differentiating ln(m_A/m_B) with respect to ln x. Also derive the finite ratio between events. | Check proportional coefficient pairs, vanishing terms and the positive domain before inversion. |
| C | Independently assume hνᵢ = ΔEᵢ = Λ_QCD Fᵢ(x) for specified transitions. Derive Kᵢ = d ln Fᵢ/d ln x and the sensitivity of ν_A/ν_B. | Compare equal sensitivities and different transition gaps at fixed total mass. Do not equate transition energy with rest energy. |
| B | Find necessary and sufficient conditions for the two logarithmic ratio responses to coincide locally and over an interval. | Seek a positive pair of gap functions matching the slope at one point but differing elsewhere. |
| N | Eliminate d ln x between the two responses. Seek a division-free null relation and state when it loses information. | Allow a second varying dimensionless parameter. Check rank, both zero responses and whether a null can hold without a shared cause. |

For a finite comparison use the double ratio Rν = (ν_A/ν_B)₂ / (ν_A/ν_B)₁ and its mass counterpart Rm. Do not extrapolate a local slope across a finite interval without controlling its variation.

## Next branches

- **P · A03/A04/A08.** Begin with phase increments and cycle counts along a specified worldline. Derive the effect of replacing the history parameter and the reference clock. Specify the extra law connecting proper time to phase. Compare [R169](../experiments/R169/PLAN.md) only after matching the held momentum and phase convention.
- **F and G · A09/A12.** Supply a point-particle action before recovering S3 in a declared rest frame. Check the sign, the common acceleration limit and units of acceleration. A spatial gradient and a clock drift along a worldline need a field profile and trajectory to be related. Test static and spatially uniform profiles separately.
- **T · A06/A07.** Compare point matter, radiation in a cavity and the complete stationary apparatus. Track wall stresses, metric signature and factors of c in the integrated trace. State where the closed-system argument fails.
- **L · A11/A12.** Only after T, compare local and global closure assumptions for O5. Keep the cosmological constant distinct from Λ_QCD. Leave the closure choice open if the premises do not select it.

If B fails, catalogue admissible transition laws before G. If B needs additional assumptions, repeat N with and without each assumption. If N is degenerate, seek a third transition with independent sensitivity.

## Working rhythm

Before execution, freeze one [plan](../templates/PLAN.md) separately. Derive M and C independently after X. Have a separate reviewer challenge B and N. Keep one card per equation with parents, assumptions, units, held quantities, steps, singular branches, exact witness and status (definition, imported law, conditional consequence or obstruction). Preserve rejected routes. End each batch with the next dependency graph.

Only open a measurement protocol once two alternatives predict distinguishable observables and the required independent calibrations are explicit. Use existing measurements under that separate protocol. No simulation or fitting in the derivation stage.

## Chapter index

[R170](../experiments/R170/RUN-001.md) · Mass and clocks. X → (M,C) → B → N. Open the [standalone HTML](../atlas/sto.html) locally to follow the graph.

[R171](../experiments/R171/RUN-001.md) follows N into two-parameter recovery. F01 → F02 → (F03 inverse, F04 rank loss) → F05 reciprocal pair. [R172](../experiments/R172/RUN-001.md) follows this pair into F01 additional law → (F02 bounded gain, F03 reference) → F04 two unanchored events → F05 gain drift. These branches assume hypothetical transition functions beyond STO's proportional-rate premise.

[R173](../experiments/R173/RUN-001.md) replaces separate error bars with one raw reference. F01 residuals → (F02 interval intersection, F04 marginal failure) → F03 two-pattern test → F05 best comparison.

[R174](../experiments/R174/RUN-001.md) replaces known magnitudes with independent intervals. F01 cross-pair → (F02 endpoint rule, F03 unequal pair) → F04 capped test → F05 open boundary. This closes the reciprocal example for the prescribed domains. Return to F and G for the physical clock premise.

[R175](../experiments/R175/RUN-001.md) · Clock histories and differential fall. Moving-probe graph. Action → momentum → acceleration → low-speed limit → disagreement witness.

[R176](../experiments/R176/RUN-001.md) · Moving probes and kinetic truncation. Conformal comparison proposed. Timelike action → conformal metric → two-body condition → history restriction → phase.

[R177](../experiments/R177/RUN-001.md) · One metric for several probes. Next freeze P1–P3 in SI. Point trace → phase → clock reading → null limit → duration bounds.

[R178](../experiments/R178/RUN-001.md) · Trace and duration. Next freeze fixed laboratory energy. Mass fraction → second moment → duration → displacement bound → attaining paths. Extended systems remain open.

[R179](../experiments/R179/RUN-001.md) · Fixed energy and admissible proper time. Next freeze the stress boundary graph. Local tensor → moving surface → virial → closed system → cavity.

[R180](../experiments/R180/RUN-001.md) · Moving boundaries and integrated trace. Next freeze the surface energy question. Stress balance → wall energy → slack → saturation → local counterexample.

[R181](../experiments/R181/RUN-001.md) · Radiation wall energy and anisotropy. Next freeze the star-shaped saturation test. Surface moments → curvature defect → rigidity → cap obstruction.

[R182](../experiments/R182/RUN-001.md) · Sphere rigidity under exact saturation. Next freeze spheroidal walls. Curvature → equilibrium → energy minimum → smoothness → shape penalty.

[R183](../experiments/R183/RUN-001.md) · Spheroidal wall energy and compression. Next freeze radial thermodynamics. Adiabatic work → equilibrium → stiffness → saturation → zero stiffness. First integrated run interrupted, unchanged replay passed.

[R184](../experiments/R184/RUN-001.md) · Radial equilibrium and zero stiffness. Next freeze thermal boundary conditions. Entropy → pressure response → stiffness → capacity threshold → marginal case.

[R185](../experiments/R185/RUN-001.md) · Thermal contact and the marginal sphere. Next freeze photon transfer. Invariant gain → angular cap → recoil → inversion → boundary.

[R186](../experiments/R186/RUN-001.md) · Photon transfer under angular limits. Next freeze misaligned caps. Mean disk → projected recoil → extrema → inverse bounds → oblique control.

[R187](../experiments/R187/RUN-001.md) · Tilted photon caps and recoil. Next freeze the donor. Two mass shells → packet cost → recoil loss → inverse → small transfer.

[R188](../experiments/R188/RUN-001.md) · Donor and receiver recoil. Next freeze the endpoint comparison. Force balance → energy fractions → heat capacity → donor range → thermal response.

[R189](../experiments/R189/RUN-001.md) · Thermal endpoints of a moving receiver. Next freeze a gap law. Endpoint temperatures → transition ratios → cumulative phase → missing history → independent clock test.
