# Special Theory of Objectivity · derivation tree

[Next 30 minutes](STO-R216-30-MIN.md) · [R216 protocol](../experiments/R216/PLAN.md) · [Session 23 · R214 and R215](../FINDINGS/session-23.md) · [Earlier work graph](STO-45-MIN.md)

Original design, 2026-12-23. The [chapter index](#chapter-index) tracks execution. The original graph below records proposed dependencies. Start with A12 (shared premises), A10 (constants), A09 (mass) and A08 (rates). Keep the [ranked queue](NEXT-FIVE.md) available for later comparison.

**First question.** If the ratio of two masses changes, what would we need to predict a change in the ratio of two clock frequencies?

[STO theory, S2, S3, E6 and O6](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md) and [upstream plan](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/plan.md) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 supply candidates for reconstruction. The separate objectivity lab supplies no premises here. EUREKA baseline 5da082d203f21982810a5dfd20c126dfd6e72bc3.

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

## From counts to a joint test

The arrows show which earlier question motivates a later study. Dashed arrows require a change of physical assumptions. [P100](../papers/P100/README.md) maps the eight chapters to the equation registry.

~~~mermaid
flowchart TD
 R190["21 · Thermal clocks"] --> R191["22 · Span"]
 R191 --> R192["23 · Asymmetry"]
 R192 --> R193["24 · Raw errors"]
 R192 --> R194["25 · Order"]
 R179["10 · Fixed energy"] --> R195["26 · Duration fraction"]
 R191 -. mass responses .-> R195
 R194 -. shared modulation .-> R196["27 · Common weight"]
 R196 --> R197["28 · Two scales"]
 R197 --> R198["29 · Joint calibration"]
 R193 --> R198
 R197 --> R199["30 · One calibration"]
 R198 --> R199
 R199 --> R200["31 · Two windows and their union"]
 R200 --> R212["32 · Overlapping windows"]
 R212 --> R213["33 · Many windows with one common part"]
 R213 -. different incidence .-> R214["34 · Sharing patterns"]
 R214 -. bounded gains .-> R216["Plan · Relative calibration"]
~~~

## Subject areas

| Part | Chapters | Main question |
|---|---|---|
| [I · Clock metrology](../atlas/sto.html#part-clocks) | 01–05 | Which frequency ratios reveal a change? |
| [II · Relativistic mechanics](../atlas/sto.html#part-motion) | 06–10 | How do motion and energy constrain proper time? |
| [III · Radiation and cavities](../atlas/sto.html#part-cavities) | 11–16 | How do boundaries and stresses determine equilibrium? |
| [IV · Photon transport](../atlas/sto.html#part-transfer) | 17–19 | How do direction and recoil affect energy transfer? |
| [V · Thermometry](../atlas/sto.html#part-temperature) | 20–25 | Which thermal histories fit the readings? |
| [VI · Clock models and inference](../atlas/sto.html#part-inference) | 26–34 | What can calibrated or uncertain data exclude? |

## Chapter index

Each row links to the run record with assumptions, exact controls, source pins and review. For a chapter in the [standalone HTML](../atlas/sto.html), enter the run ID in Search. A row is a conditional calculation or a limit to an inference. No experimental validation is implied.

| Chapter | Run | Start from | Main result |
|---|---|---|---|
| 01 · Mass & clocks | [R170](../experiments/R170/RUN-001.md) | STO S1–S4 | Agreement of slopes at one point cannot identify the gap law. |
| 02 · Three clocks | [R171](../experiments/R171/RUN-001.md) | 01 | Two independent sensitivities recover small changes. Reciprocal states can still agree. |
| 03 · Fourth clock | [R172](../experiments/R172/RUN-001.md) | 02 | Disjoint intervals in log readings decide whether calibration can hide a branch. |
| 04 · Shared reference | [R173](../experiments/R173/RUN-001.md) | 02, 03 | A single denominator error must satisfy every comparison. |
| 05 · Unknown magnitude | [R174](../experiments/R174/RUN-001.md) | 04 | Two endpoint values decide the specified family of reciprocal alternatives. |
| 06 · Differential fall | [R175](../experiments/R175/RUN-001.md) | 01, STO S3 | Two crossing paths can separate a spatial gradient from a temporal change. |
| 07 · Moving probes | [R176](../experiments/R176/RUN-001.md) | 06 | Rest agreement does not determine the kinetic action. |
| 08 · One metric | [R177](../experiments/R177/RUN-001.md) | 07, STO E2 | Constant mass ratios characterize a common rescaling with free reference masses. |
| 09 · Trace and duration | [R178](../experiments/R178/RUN-001.md) | 08, STO P1–P3 | A mass interval and endpoints give sharp proper-time limits. |
| 10 · Fixed energy | [R179](../experiments/R179/RUN-001.md) | 09 | The trace determines a second moment while duration depends on the first. |
| 11 · Moving boundaries | [R180](../experiments/R180/RUN-001.md) | 09, STO E6 | Surface movement changes both the centroid and the moment correction. |
| 12 · Wall energy | [R181](../experiments/R181/RUN-001.md) | 11 | A surface energy inequality requires at least half the radiation energy in the wall. |
| 13 · Sphere rigidity | [R182](../experiments/R182/RUN-001.md) | 12 | Exact saturation forces a sphere under the star-shaped hypotheses. |
| 14 · Spheroidal walls | [R183](../experiments/R183/RUN-001.md) | 12, 13 | Compression and the energy switch occur at different axis ratios. Explore the graph at R183/F03. |
| 15 · Radial equilibrium | [R184](../experiments/R184/RUN-001.md) | 12 | The second area derivative of the wall energy enters radial stiffness. |
| 16 · Thermal contact | [R185](../experiments/R185/RUN-001.md) | 15 | A finite reservoir changes the stability threshold. |
| 17 · Photon transfer | [R186](../experiments/R186/RUN-001.md) | 07, 11 | Beam directions bound the incident energy for a chosen rest-energy gain. |
| 18 · Tilted cap | [R187](../experiments/R187/RUN-001.md) | 17 | A projection onto a clipped ball gives the sharp oblique limit. |
| 19 · Donor and receiver | [R188](../experiments/R188/RUN-001.md) | 17, 18 | Donor loss minus receiver gain equals the combined recoil energy in their initial rest frame. |
| 20 · Thermal endpoints | [R189](../experiments/R189/RUN-001.md) | 15, 16, 19 | A specified expanding wall law links the invariant gain to the final temperature. |
| 21 · Thermal clocks | [R190](../experiments/R190/RUN-001.md) | 01, 02, 09, 20 | Two calibrated count ratios test constancy for three distinct power laws. Switch the third response in R190/F05. |
| 22 · Temperature span | [R191](../experiments/R191/RUN-001.md) | 21 | Two moments give a sharp span infimum. Continuity excludes two-edge saturation for a varying temperature. |
| 23 · Cubic response | [R192](../experiments/R192/RUN-001.md) | 21, 22 | A cubic count detects a signed third moment. Smooth dwell corrections realize the entire open interval. |
| 24 · Count uncertainty | [R193](../experiments/R193/RUN-001.md) | 03, 04, 23 | A shared gain leads to one intersection test. Withholding unit endpoints cuts the four-channel log threshold from ln(11/8)/2 to ln(11/8)/6. |
| 25 · Order in time | [R194](../experiments/R194/RUN-001.md) | 21, 23, 24 | Every finite window design admits indistinguishable histories. A proper-time slope cap D limits the bin error to DΔ/2. |
| 26 · Fixed-energy clocks | [R195](../experiments/R195/RUN-001.md) | 09, 10, 22, 25 | With fixed particle energy and mass-sensitive clocks, two ratios bound the proper fraction sharply. A reciprocal response selects it. |
| 27 · Shared scaling | [R196](../experiments/R196/RUN-001.md) | 01, 22, 25, 26 | Common modulation can shift the mean by exactly the state range times (√u−√ℓ)/(√u+√ℓ). Positive weighting preserves the zero-variance test. |
| 28 · Two energy scales | [R197](../experiments/R197/RUN-001.md) | 01, 27 | A four-count ratio cancels species and window gains. Rank two alone does not ensure the prescribed positive composition. |
| 29 · A joint clock test | [R198](../experiments/R198/RUN-001.md) | 24, 27, 28 | Alternating cycles give the least log tolerance for fixed relative rates. Individual rectangles can understate it. |
| 30 · One calibration | [R199](../experiments/R199/RUN-001.md) | 28, 29 | At most three independent windows witness incompatibility. A limiting fit can require a forbidden zero weight. |
| 31 · Two windows and their union | [R200](../experiments/R200/RUN-001.md) | 28, 29, 30 | Joint ratio intervals reduce to affine constraints. Incompatible nominal order has an exact log-graph threshold. |
| 32 · Overlapping windows | [R212](../experiments/R212/RUN-001.md) | 31 | A common reading sharpens the admissible action fraction or excludes the model. |
| 33 · Many windows with one common part | [R213](../experiments/R213/RUN-001.md) | 32 | For one shared piece the nominal-line threshold needs at most a quadratic on each branch. |
| 34 · Sharing patterns | [R214](../experiments/R214/RUN-001.md) | 32, 33 | With free gains a union ratio can exclude pairs while allowing a common overlap. |
