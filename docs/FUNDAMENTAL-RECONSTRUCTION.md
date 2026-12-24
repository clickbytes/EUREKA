# Fundamental reconstruction · Research graph

Adopted by the owner on 2026-12-24 as the main direction of EUREKA. This page schedules work. Results are in the case pages under reconstruction/ and in the evidence ledger. The outcomes named here are the hypotheses held before execution. FR01–FR11 are labels for questions. Evidence keeps its R, P and E numbers.

**The question behind the program.** What is the smallest set of independent laws needed to rebuild known physics? The program answers it only for the premises and laws it has tested.

**Goal.** For each law, find which premises force it, which are redundant and what replaces it when one is removed.

STO input is pinned at 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters at 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. Both stay read-only.

## The graph

Three shared inputs carry most of the program: the boost constant K, one internal scale A per body, and the phase factor λ.

~~~mermaid
flowchart TD
  subgraph IN["Declared inputs"]
    H["Homogeneity, isotropy, relativity"]
    ACT["Local first-order action"]
    PH["Plane-wave phase is a scalar"]
    O1["STO O1 · light carries no scale, T=0"]
    TWO["STO S2 · two mass origins"]
    BC["Low-entropy boundary condition"]
  end
  H --> FR02["FR02 · boosts with constant K"]
  FR02 --> FR01["FR01 · E0 = A, m = K A"]
  ACT --> FR01
  FR02 --> FR03["FR03 · one K for every clock process"]
  FR02 --> FR06["FR06 · light speed = 1/sqrt K"]
  O1 --> FR06
  FR01 --> FR04["FR04 · p = λ k, common λ = ħ"]
  PH --> FR04
  FR04 --> FR05["FR05 · uncertainty"]
  FR01 --> FR07["FR07 · m_g = m_i"]
  TWO --> FR07
  FR07 --> FR08["FR08 · Newton's law"]
  FR08 --> FR09["FR09 · Einstein's equations"]
  FR07 --> FR09
  FR06 --> FR10["FR10 · redshift"]
  FR07 --> FR10
  BC --> FR11["FR11 · arrow of time"]
~~~

An edge means the target uses the source as a premise. FR11 is nearly independent of the others.

## Existing evidence and the gap

| FR | Reuse | Missing |
|---|---|---|
| FR01 | [P001](../papers/P001/registry.json) F02–F09, [R176](../experiments/R176/RUN-001.md)/F01, STO P1 | Which premises force the action. Status of the energy zero. |
| FR02 | time-matters ARC-026 proves the K family. It cites Ignatowski's theorem without proof. | Uniqueness proof with explicit premises. Reasons for K>0. |
| FR03 | [P022](../papers/P022/registry.json)/F04 and [P044](../papers/P044/registry.json)/F01 (affine clock shares), STO E6d | Condition for a universal rate, in terms of one K per process. |
| FR04 | [P043](../papers/P043/registry.json)–[P046](../papers/P046/registry.json), [R219 plan](../experiments/R219/PLAN.md) | Why λ is common to all species. |
| FR05 | No registry entry | Entire chain. |
| FR06 | [R144](../experiments/R144/proof.md), [R84 Proca](../experiments/R84/proca.md), STO T3, [R218 plan](../experiments/R218/PLAN.md)/F05 | Field equations from symmetry. Complete list of alternatives. |
| FR07 | [R177](../experiments/R177/RUN-001.md)/F02 and F05, [R175](../experiments/R175/RUN-001.md), [P035](../papers/P035/registry.json), STO S3, L12, N2 | Passive, inertial and active mass treated as three separate quantities. |
| FR08 | [R207/F04](../experiments/R207/F04.md), [P039](../papers/P039/registry.json)/F01 | Flux argument, dimension and active mass. |
| FR09 | STO T4, E1b, E4, E7, F3, C1 | No registry entry. Uniqueness theorem and its exits. |
| FR10 | STO E2, E11, time-matters D3-006, [R219 plan](../experiments/R219/PLAN.md) | A list of observables classified as equal or different. |
| FR11 | time-matters P04 and ARC-043 (open), [P048](../papers/P048/registry.json)/F02 | Exact no-go statement and the minimal added condition. |

[P018](../papers/P018/registry.json)/F01 concerns synchronization, and [P086](../papers/P086/registry.json) assumes boosts. Neither derives FR02. [P033](../papers/P033/registry.json)/F04 is a horizon phase relation, outside FR11.

STO states its own limits. General relativity's dynamics, the limiting speed and three dimensions are not derived there, and renormalization-group irreversibility does not give an arrow of time ([theory.md](../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md), "What is not proved").

## What each question tests

| FR | Forbidden input | Hypothesis | Removal control | Expected class |
|---|---|---|---|---|
| FR01 | E²−p²c²=m²c⁴, E₀=mc² | K>0 gives E₀=m/K. | At K=0, E₀ and m are independent. A total derivative shifts the energy zero. | Reduction |
| FR02 | Constant light speed | Symmetry leaves one constant K. | K=0 is Galilean. K<0 has no invariant causal order. | Barrier at K>0 |
| FR03 | dτ as the reading of every clock | Rates agree if all constituents and couplings share K. | One process with another K, or a nonzero share b. | Reduction |
| FR04 | E=ħω, p=ħk | Covariance gives p=λk per species. Coupled waves with additive momentum and phase share λ. | Decoupled species keep separate λ. | Partial unification |
| FR05 | [x,p]=iħ in the Fourier step | Δx Δk≥1/2 is mathematics. ħ enters only through FR04. | Classical waves obey the first bound without a momentum bound per particle. | Separation |
| FR06 | Maxwell's equations | Gauge symmetry, locality, linearity and T=0 select Maxwell in four dimensions. | Proca without T=0. Nonlinear conformal theories without linearity. | Conditional reconstruction |
| FR07 | m_g=m_i, geodesic motion | Passive and inertial mass agree iff all A_i share one position dependence. | Two-origin masses with varying v/Λ. | Reconstruction and prediction |
| FR08 | 1/r² | Isotropy and conserved flux give r^−(D−1). | Yukawa range. D≠3. Active mass with another composition. | Reduction |
| FR09 | Einstein's equations | Metric only, D=4, second order and zero divergence give a G + b g. | Added scalar, higher order, D>4, trace-free form. | Import and barrier |
| FR10 | Expansion as the cause | One common scale factor makes both descriptions equal. | Composition-dependent scales. Scalar waves with ξ≠1/6. | Equivalence and prediction |
| FR11 | Second law | Reversible dynamics admits no universally increasing state function. STO duration has no time orientation. | Low-entropy condition at the middle of a history. | Barrier |

**Tension to test in FR09.** STO's selection rule asks v/M_Pl and Λ_QCD/M_Pl to be fields. That removes the "metric only" premise. This page first said that Einstein's equations would follow in the frozen sector (E7) or with the extra global equation for Λ (C1). [FR09](../reconstruction/FR09.md) corrected that on 2026-12-24. C1 assumes Einstein gravity, and in the frozen sector both ratios must sit at a stationary point.

## Work order

~~~mermaid
flowchart LR
  G0["G0 · R217–R219"] --> R220["R220 · FR01<br/>mass and energy"]
  R220 --> R221["R221 · FR02<br/>Lorentz"]
  R221 --> R222["R222 · FR03<br/>clocks"]
  R222 --> R223["R223 · FR04<br/>phase"]
  R223 --> R224["R224 · FR07<br/>equivalence"]
  R224 --> EXT["R225–R230 · FR05 FR06<br/>FR08 FR09 FR10 FR11"]
  EXT --> S["R231 · premise matrix<br/>across all cases"]
~~~

| Case | Protocol |
|---|---|
| FR01 mass and energy | [R220](../experiments/R220/PLAN.md) |
| FR02 Lorentz transformations | [R221](../experiments/R221/PLAN.md) |
| FR03 moving clocks | [R222](../experiments/R222/PLAN.md) |
| FR04 energy, momentum and phase | [R223](../experiments/R223/PLAN.md) |
| FR07 equivalence of masses | [R224](../experiments/R224/PLAN.md) |
| FR05 uncertainty | [R225](../experiments/R225/PLAN.md) |
| FR06 speed of light | [R226](../experiments/R226/PLAN.md) |
| FR08 inverse square | [R227](../experiments/R227/PLAN.md) |
| FR09 Einstein's equations | [R228](../experiments/R228/PLAN.md) |
| FR10 redshift | [R229](../experiments/R229/PLAN.md) |
| FR11 entropy and time's arrow | [R230](../experiments/R230/PLAN.md) |
| Synthesis: how many premises | [R231](../experiments/R231/PLAN.md) · [result](../reconstruction/SYNTHESIS.md) |
| Second synthesis: 36 cases | [R257](../experiments/R257/PLAN.md) · [result](../reconstruction/SYNTHESIS-2.md) |
| FR12 symmetry and conservation | [R232](../experiments/R232/PLAN.md) |
| FR13 when laws have an action | [R233](../experiments/R233/PLAN.md) |
| FR14 Schrödinger equation | [R234](../experiments/R234/PLAN.md) |
| FR15 outcome rule | [R235](../experiments/R235/PLAN.md) |
| FR16 three dimensions | [R236](../experiments/R236/PLAN.md) |
| FR17 one shared metric | [R237](../experiments/R237/PLAN.md) |
| FR18 Boltzmann distribution | [R238](../experiments/R238/PLAN.md) |
| FR24 gauge interactions | [R239](../experiments/R239/PLAN.md) |
| FR25 Bell bounds | [R240](../experiments/R240/PLAN.md) |
| FR21 exclusion and spin | [R241](../experiments/R241/PLAN.md) |
| FR19 Carnot bound | [R242](../experiments/R242/PLAN.md) |
| FR20 heat radiation | [R243](../experiments/R243/PLAN.md) |
| FR22 Dirac equation | [R244](../experiments/R244/PLAN.md) |
| FR27 cosmic expansion | [R245](../experiments/R245/PLAN.md) |
| FR26 horizon entropy | [R246](../experiments/R246/PLAN.md) |
| FR29 friction and fluctuations | [R247](../experiments/R247/PLAN.md) |
| FR28 fluids | [R248](../experiments/R248/PLAN.md) |
| FR23 electric charge | [R249](../experiments/R249/PLAN.md) |
| FR30 cost of erasure | [R250](../experiments/R250/PLAN.md) |
| FR31 third law | [R251](../experiments/R251/PLAN.md) |
| FR33 flux quantum | [R252](../experiments/R252/PLAN.md) |
| FR32 Hall conductance | [R253](../experiments/R253/PLAN.md) |
| FR34 white dwarf mass | [R254](../experiments/R254/PLAN.md) |
| FR36 critical exponents | [R255](../experiments/R255/PLAN.md) |
| FR35 Hooke's law | [R256](../experiments/R256/PLAN.md) |
| second synthesis | [R257](../experiments/R257/PLAN.md) |
| FR37 Kramers–Kronig relations | [R258](../experiments/R258/PLAN.md) |
| FR38 Onsager reciprocity | [R259](../experiments/R259/PLAN.md) |
| FR39 massless modes (Goldstone) | [R260](../experiments/R260/PLAN.md) |
| FR40 CPT and equal masses | [R261](../experiments/R261/PLAN.md) |
| FR41 four-fifths law | [R262](../experiments/R262/PLAN.md) |
| FR42 law of mass action | [R263](../experiments/R263/PLAN.md) |
| FR43 uncertainty relations | [R264](../experiments/R264/PLAN.md) |
| FR44 quadrupole formula | [R265](../experiments/R265/PLAN.md) |
| FR45 Kepler’s laws and closed orbits | [R266](../experiments/R266/PLAN.md) |
| FR46 superfluid flow and critical speed | [R267](../experiments/R267/PLAN.md) |
| FR47 energy steps | [R268](../experiments/R268/PLAN.md) |
| FR48 gauge symmetry | [R269](../experiments/R269/PLAN.md) |
| FR49 thermal states | [R270](../experiments/R270/PLAN.md) |
| FR50 radiation of a charge | [R271](../experiments/R271/PLAN.md) |
| third synthesis | [R272](../experiments/R272/PLAN.md) · [result](../reconstruction/SYNTHESIS-3.md) |
| open verdicts | [R273](../experiments/R273/PLAN.md) · [result](../reconstruction/OPEN-VERDICTS.md) |
| FR51 homogeneity of space | [R274](../experiments/R274/PLAN.md) |
| FR52 stationary action from quantum evolution | [R275](../experiments/R275/PLAN.md) |
| FR53 momentum conservation | [R276](../experiments/R276/PLAN.md) |
| FR54 lowest energy | [R277](../experiments/R277/PLAN.md) |
| FR55 momentum of light | [R278](../experiments/R278/PLAN.md) |
| FR56 low-energy massless quanta | [R279](../experiments/R279/PLAN.md) |
| FR57 emission and absorption | [R280](../experiments/R280/PLAN.md) |
| FR58 heaviest cold star from the gravity equation | [R281](../experiments/R281/PLAN.md) |
| machine-checked independence in a small group | [R282](../experiments/R282/PLAN.md) · [result](../reconstruction/INDEPENDENCE.md) |
| FR59 heat with a finite speed | [R283](../experiments/R283/PLAN.md) |
| FR60 frequency of a superconducting junction | [R284](../experiments/R284/PLAN.md) |
| FR61 work and free energy | [R285](../experiments/R285/PLAN.md) |
| FR62 circulation in an ideal fluid | [R286](../experiments/R286/PLAN.md) |
| FR63 two distances of a far source | [R287](../experiments/R287/PLAN.md) |
| FR64 scattering straight ahead and total loss | [R288](../experiments/R288/PLAN.md) |
| fourth synthesis | [R289](../experiments/R289/PLAN.md) · [result](../reconstruction/SYNTHESIS-4.md) |
| FR65 exponential decay and a lowest energy | [R290](../experiments/R290/PLAN.md) |
| FR66 no copying of quantum states | [R291](../experiments/R291/PLAN.md) |
| FR67 momentum of light in a medium | [R292](../experiments/R292/PLAN.md) |
| FR68 spectrum of old heat radiation | [R293](../experiments/R293/PLAN.md) |
| FR69 charge and slow light | [R294](../experiments/R294/PLAN.md) |
| FR70 strength of a force and scale | [R295](../experiments/R295/PLAN.md) |
| FR71 thermal states of closed systems (plan only) | [R296](../experiments/R296/PLAN.md) |
| FR72 local equations (plan only) | [R297](../experiments/R297/PLAN.md) |

The order follows the owner's priorities. Independent cases can run in parallel. Each case has five linked targets, one author, one independent reviewer and a case page that answers five questions.

1. From which premises was the law derived historically?
2. Which of them can be removed?
3. Does the same result follow from STO?
4. Which other mathematically consistent results exist?
5. Which experiment separates them?

## Rules for every run

- Tag each premise as STO, imported, or new. List forbidden inputs before deriving.
- Show that a premise is redundant with a proof, or needed with a countermodel that keeps all the others. Otherwise mark it unresolved.
- Claim minimality only within the tested premise list. A raw count of assumptions depends on how they are worded.
- Search prior work before the review. Most of these laws have known reconstructions, so expect REDISCOVERED or KNOWN.
- Follow [the methodology](../METHODOLOGY.md). Use exact derivations and published measurements only.

| Program result | Registry status |
|---|---|
| Reconstruction | REDISCOVERED or DERIVED |
| Reduction | DERIVED, with the redundant premise named |
| Unification | DERIVED or EQUIVALENT, with an explicit map |
| Barrier | COUNTEREXAMPLE, or DERIVED for a no-go proof |
| Prediction | PREDICTIVE, only after the evaluation protocol is frozen |

## Finish line

The program closes when all eleven rows have a reviewed outcome and the premise matrix is published. A barrier counts as completion. FR01–FR03, FR06 and FR07 also answer P002–P004, P006, P007 and part of P014 in the [paper queue](../ROADMAP.md).

## Priority

The owner's instruction of 2026-12-24 places this program ahead of R216 and the open A01–A12 questions. Both stay in the queue. R216 needs a new paper number because R217 uses P106. Whether T=0 for light is a premise or a consequence is target F02 of R226.
