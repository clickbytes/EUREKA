# Which open verdicts can be decided?

This project rebuilds known laws of physics from short lists of assumptions. Each law with its list is a **case** (FR01, FR02 and so on). Each assumption is a **premise**. For each premise in each case the project records a **verdict**:

- **needed**: a model drops this premise, keeps all the others, and the law fails;
- **redundant**: the law is proved from the other premises;
- **unresolved**: neither is shown.

The table of all verdicts is called the **ledger**. At commit 895b5d8 it had 44 unresolved entries. An entry is a premise in one case, so one premise can appear several times with different results.

We read each of the 44 against the wording of its law and its list. 12 can be decided: 3 premises are needed and 9 are redundant. 32 stay open. Two of the 12 (both in the case on symmetry and conservation, FR12) are decided only for a reworded premise: the ledger speaks of the "free action", and the run needs the action of the whole process. So the ledger takes 2 needed and 8 redundant, and keeps those two unresolved. Several of the open ones would be decided by a choice of wording; the table says which.

Run [R273](../experiments/R273/RUN-001.md). These are conditional results, with no claim of novelty and no empirical test. An [internal review](../experiments/R273/review.md) by a separate worker (not peer review) accepted 12 of 20 proposed changes; the other 8 were withdrawn. Departure from the protocol: the plan asked the reviewer to derive the action and locality results (F01, F02) and five further items before reading the notes; that was not done. The review therefore checks the arguments but is not an independent derivation. Paper [P162](../papers/P162/paper.pdf). The case pages and the ledger are not changed by this page.

## Words used in the tables

- A **boost** changes to a moving frame. An **action** is a single quantity whose stationary points give the equations of motion. An **event term** is a part of the action attached to the moment of a collision.
- The **metric** is the field that gives distances and times in Einstein's theory. **Torsion** is a twist of space-time that Einstein's theory leaves out. The **cosmological constant** is a uniform term in Einstein's equations that acts even in empty space.
- **Minimal coupling** means that matter or charge feels a field only in the simplest way, with no extra terms added. A **gradient term** is the part of a field's action that penalises change from place to place.
- **Spin** is the built-in angular momentum of a particle; particles are bosons or fermions by how their wave changes when two are swapped. A **phase** is the angle of a complex number. A **wave bundle** is the mathematical object a wave of identical particles lives in.

## Needed

| case | premise | what was found | condition | |
|---|---|---|---|---|
| Inverse-square law (FR08) | the sources are at rest or slow | An accelerating source adds a force that falls only as one over distance | Every composition, compared at equal velocity; field momentum counts | [note](../experiments/R273/F04.md) |
| Symmetry and conservation (FR12) | the action is exactly invariant, not only up to a constant | With no limiting speed, an event term can break energy balance | Only for a premise reworded to the whole action (ledger unchanged); limiting speed infinite | [note](../experiments/R273/F03.md) |
| Exclusion and spin (FR21) | the field has finitely many components | A field with a continuous label gives fermions of spin zero | A particle then carries a continuous label | [note](../experiments/R273/F03.md) |

## Redundant

"Redundant" means: given the other premises of that case. Two redundant premises need not be redundant together.

| case | premise | what was found | condition | |
|---|---|---|---|---|
| Lorentz transformations (FR02) | frame changes are continuous in place and time | One frame change per velocity, forming a group, already gives linear changes | One space dimension, and planes through the time axis | [note](../experiments/R273/F03.md) |
| Lorentz transformations (FR02) | frame changes are continuous in the velocity | The group and mirror symmetry give the Galilei or Lorentz changes | Same scope | [note](../experiments/R273/F03.md) |
| Einstein's equations (FR09) | space-time has no torsion | Neither side of the equation uses it | Concerns the form of the equation; uses the listed locality premise with the order premise | [note](../experiments/R273/F04.md) |
| Symmetry and conservation (FR12) | the field equations are local | Balance before and after follows from the invariance of the whole action | Only for a premise reworded to the whole action (ledger unchanged); finite, force dies out; bodies, not fields | [note](../experiments/R273/F02.md) |
| Schrödinger equation (FR14) | translations, rotations and boosts combine up to a constant phase | This rule follows from the other premises | Uses a one-component wave; not to be combined with dropping that | [note](../experiments/R273/F03.md) |
| Schrödinger equation (FR14) | there is no limiting speed | Already contained in the premise of Galilean boost symmetry | A duplicate entry | [note](../experiments/R273/F03.md) |
| Three space dimensions (FR16) | there is no preferred direction | Neither half of the argument uses it | The other premises, flat space included, are kept | [note](../experiments/R273/F04.md) |
| Boltzmann distribution (FR18) | every participant is listed | Used in no step | Energies of part and bath add with no third term | [note](../experiments/R273/F04.md) |
| Exclusion and spin (FR21) | the exchange phase does not depend on the path | Every such wave bundle is one of the two flat ones plus a force | "Boson or fermion" means the symmetry of the wave under a swap | [note](../experiments/R273/F04.md) |

## Open

| case | premise | what was found | what is missing, or which reading would decide | |
|---|---|---|---|---|
| Mass and energy (FR01) | the laws come from an action | The argument uses only conservation and the free motion of each body | Reading needed: the conserved energy and momentum are those of the free actions. Without it the premise is needed | [note](../experiments/R273/F01.md) |
| Light and Maxwell (FR06) | the laws come from an action | A model without an action was tried and fails: its weak fields are not smooth | Missing: a model with smooth weak fields, or a proof | [note](../experiments/R273/F01.md) |
| Light and Maxwell (FR06) | the field equations are local | No model with a meaningful bounded energy, and no proof | Missing: model or proof | [note](../experiments/R273/F02.md) |
| Inertial and gravitational mass (FR07) | there is a finite limiting speed | The premise "one metric" has two meanings without it | Missing: one meaning of "one metric" | [note](../experiments/R273/F04.md) |
| Inertial and gravitational mass (FR07) | the body has negligible self-gravity | No listed premise reduces a large body to a point | Missing: that reduction, or a model | [note](../experiments/R273/F04.md) |
| Einstein's equations (FR09) | no fixed background exists | Only the linear case is settled | Missing: a theorem at second order, or a model | [note](../experiments/R273/F04.md) |
| Einstein's equations (FR09) | the field equations are local | Contained in the order premise if that means a function of the metric and two derivatives at a point | Reading needed: that meaning of "second order" | [note](../experiments/R273/F02.md) |
| Einstein's equations (FR09) | the metric responds to the stress of matter alone | What removing it means depends on a reading | Missing: that reading | [note](../experiments/R273/F04.md) |
| Einstein's equations (FR09) | all matter follows one metric | The left side of the equation does not use it; the source may | Reading needed: the source is any symmetric tensor built from matter | [note](../experiments/R273/F04.md) |
| Einstein's equations (FR09) | matter couples minimally to the metric | The earlier run defines the source as minimally coupled matter | Reading needed: as for one metric | [note](../experiments/R273/F04.md) |
| Redshift (FR10) | light follows rays in a slowly expanding space | For Maxwell's equations no ray approximation is needed to compare the two descriptions | Missing: what atoms do when expansion is not slow | [note](../experiments/R273/F05.md) |
| Outcome rule (FR15) | probabilities depend only on the state and the measurement | The premise about joint probabilities already speaks of one rule for a state | Reading needed: that rule may not depend on anything else, which is the premise itself | [note](../experiments/R273/F05.md) |
| Outcome rule (FR15) | a measurement has one outcome with a probability | All other premises assume it | Cannot be tested inside the list | [note](../experiments/R273/F05.md) |
| Three space dimensions (FR16) | the cosmological constant is negligible | Flat space alone does not force it to vanish | Reading needed: the empty background is flat and static | [note](../experiments/R273/F04.md) |
| Three space dimensions (FR16) | space is flat | An argument exists for curved space | Reading needed: electron energy and electric force defined on curved space, smooth at the charge | [note](../experiments/R273/F04.md) |
| One metric for all matter (FR17) | species that interact share one metric | Some interactions are not decided | Missing: those cases | [note](../experiments/R273/F05.md) |
| One metric for all matter (FR17) | each species has a standard gradient term | No proof for general kinetic terms | Missing: proof | [note](../experiments/R273/F05.md) |
| One metric for all matter (FR17) | the field equations are local | Not separated from the premise of minimal coupling | Missing: that separation | [note](../experiments/R273/F02.md) |
| One metric for all matter (FR17) | the laws come from an action | Without it nothing ties a source to the response | Missing: that tie | [note](../experiments/R273/F01.md) |
| Exclusion and spin (FR21) | fields are free with one commutation rule | Only a partial link for interacting fields | Missing: a field rule for interacting fields | [note](../experiments/R273/F03.md) |
| Gauge interactions (FR24) | the laws come from an action | Equations without an action were found, but no conserved energy for them | Missing: an energy | [note](../experiments/R273/F01.md) |
| Gauge interactions (FR24) | the field equations are local | As for light | Missing: model or proof | [note](../experiments/R273/F02.md) |
| Gauge interactions (FR24) | space has three dimensions | In four or more, only free fields remain | Missing: one and two dimensions | [note](../experiments/R273/F02.md) |
| Bell bounds (FR25) | a measurement has one outcome with a probability | All other premises assume it | Cannot be tested inside the list | [note](../experiments/R273/F05.md) |
| Horizon entropy (FR26) | the black hole's energy is its mass times c squared | No premise links it to the energy of matter falling in | Missing: a conservation premise | [note](../experiments/R273/F05.md) |
| Quantized Hall conductance (FR32) | charge couples minimally | Without that the average over fluxes has no agreed meaning | Missing: that meaning | [note](../experiments/R273/F05.md) |
| Flux quantum h/2e (FR33) | one complex field describes the material | The other premises do not extend to two fields in one way | Missing: that extension | [note](../experiments/R273/F05.md) |
| Largest mass of a white dwarf (FR34) | the star does not rotate | The listed value is the energy limit; with rotation fixed piece by piece it is open | Missing: a bound or a collapse | [note](../experiments/R273/F04.md) |
| Largest mass of a white dwarf (FR34) | the electrons act as a local free gas | True in a limit, not as an exact statement | Reading needed: which is meant | [note](../experiments/R273/F04.md) |
| Equal mass of particle and antiparticle (FR40) | space and time are the same everywhere | Without it mass is not defined | Missing: a definition of mass | [note](../experiments/R273/F05.md) |
| Quadrupole formula (FR44) | the laws come from an action | Nothing says how the source reacts to the wave | Missing: that premise | [note](../experiments/R273/F01.md) |
| Closed orbits (FR45) | a body moves by Newton's law | Relativistic motion admits no force law that closes all orbits near every stable circle, given that a stable circle exists, or a non-circular orbit with nonzero angular momentum whose radius stays between two positive values for all times; so it is no counterexample | Missing: other laws of motion | [note](../experiments/R273/F04.md) |

## Two further results

- **Closed orbits with relativistic motion.** Take the relativistic law of motion under a central force that depends only on distance, and suppose that a stable circle exists, or a non-circular orbit with nonzero angular momentum whose radius stays between two positive values for all times. Then no such force closes all orbits near every stable circle. The force is assumed to have a continuous derivative. ([note](../experiments/R273/F04.md))
- **Rotating stars.** For a gas of massless electrons, rotating stars exist above the largest mass of a non-rotating star. This uses an existence theorem of [Jang and Makino](https://arxiv.org/abs/1611.02812), taken from the literature. Real electrons have mass, so this is partial. ([note](../experiments/R273/F04.md))

## Index by key

| case | key | old | new |
|---|---|---|---|
| FR01 | ACT | UNRESOLVED | UNRESOLVED |
| FR02 | CTX | UNRESOLVED | REDUNDANT |
| FR02 | CTV | UNRESOLVED | REDUNDANT |
| FR06 | ACT | UNRESOLVED | UNRESOLVED |
| FR06 | LOC | UNRESOLVED | UNRESOLVED |
| FR07 | FIN | UNRESOLVED | UNRESOLVED |
| FR07 | NSG | UNRESOLVED | UNRESOLVED |
| FR08 | STA | UNRESOLVED | NEEDED |
| FR09 | NBG | UNRESOLVED | UNRESOLVED |
| FR09 | LOC | UNRESOLVED | UNRESOLVED |
| FR09 | SRE | UNRESOLVED | UNRESOLVED |
| FR09 | MET | UNRESOLVED | UNRESOLVED |
| FR09 | TOR | UNRESOLVED | REDUNDANT |
| FR09 | MIN | UNRESOLVED | UNRESOLVED |
| FR10 | RAY | UNRESOLVED | UNRESOLVED |
| FR12 | STR | UNRESOLVED | NEEDED |
| FR12 | LOC | UNRESOLVED | REDUNDANT |
| FR14 | PRJ | UNRESOLVED | REDUNDANT |
| FR14 | GAL | UNRESOLVED | REDUNDANT |
| FR15 | SVO | UNRESOLVED | UNRESOLVED |
| FR15 | OUT | UNRESOLVED | UNRESOLVED |
| FR16 | ZLA | UNRESOLVED | UNRESOLVED |
| FR16 | FLT | UNRESOLVED | UNRESOLVED |
| FR16 | ISO | UNRESOLVED | REDUNDANT |
| FR17 | BLK | UNRESOLVED | UNRESOLVED |
| FR17 | KNT | UNRESOLVED | UNRESOLVED |
| FR17 | LOC | UNRESOLVED | UNRESOLVED |
| FR17 | ACT | UNRESOLVED | UNRESOLVED |
| FR18 | CLS | UNRESOLVED | REDUNDANT |
| FR21 | FLB | UNRESOLVED | REDUNDANT |
| FR21 | FRF | UNRESOLVED | UNRESOLVED |
| FR21 | FNC | UNRESOLVED | NEEDED |
| FR24 | ACT | UNRESOLVED | UNRESOLVED |
| FR24 | LOC | UNRESOLVED | UNRESOLVED |
| FR24 | DIM | UNRESOLVED | UNRESOLVED |
| FR25 | OUT | UNRESOLVED | UNRESOLVED |
| FR26 | MGE | UNRESOLVED | UNRESOLVED |
| FR32 | MCP | UNRESOLVED | UNRESOLVED |
| FR33 | OPR | UNRESOLVED | UNRESOLVED |
| FR34 | NOR | UNRESOLVED | UNRESOLVED |
| FR34 | LFG | UNRESOLVED | UNRESOLVED |
| FR40 | HOM | UNRESOLVED | UNRESOLVED |
| FR44 | ACT | UNRESOLVED | UNRESOLVED |
| FR45 | NWT | UNRESOLVED | UNRESOLVED |
