# Extreme relativistic thermodynamics

[Eight-page report](report.pdf) · [Source](report.html) · [E-309–319 and formula registry](registry.md) · [Execution log](RUN-001.md) · [Review index](../../FINDINGS/REVIEW.md)

**What can a collection of particle clocks tell us about a hot moving body?** A complete laboratory census gives R = A/Γ. The number current identifies Γ, leaving the mean internal rate A. A temperature follows when the state is known to be a classical equilibrium gas with known mass. Distinct states can agree even on the whole scalar clock distribution and still have different entropy.

![Internal temperature and bulk speed dependence of the laboratory clock rate](clock.png)

[Values](clock.csv) · [Vector graphic](clock.svg) · [Energy and momentum distributions](spectra.svg)

## Routes through the evidence

~~~mermaid
flowchart TD
    STO["O1, O2 · trace and duration"] --> T["R308 · rest trace"]
    FR["FR18, FR49 · state assumptions"] --> J["R318 · conditional thermometer"]
    T --> A["R355 · laboratory census"]
    A --> B["R356 · equal readings"]
    A --> C["R357 · moment inversion"]
    B --> D["R358 · unknown motion"]
    J --> D
    C --> E["R361 · missing correlations"]
    T --> F["R359 · support stresses"]
    H["R354 · four-momentum"] --> G["R360 · order, cycle, fronts"]
    F --> G
    F --> I["R363 · self-gravity"]
    A --> K["R362 · radiation limit"]
    D & E & G & I & K --> L["R364 · differential test"]
~~~

### I · Reconstruct the premises

Start with the [six postulates and testability audit](../R364/NOTES.md), [R308](../R308/NOTES.md), [R318](../R318/NOTES.md), [FR18](../../reconstruction/FR18.md) and [FR49](../../reconstruction/FR49.md). Use one particle per simultaneous sample. [R355](../R355/NOTES.md) derives the observer distribution, velocity law and pair thresholds. The question then becomes which cell is being observed and how the instrument selects particles.

### II · Compare the heating operations

[A, mass and confinement](../R359/NOTES.md) · [B and C, speed and momentum](../R354/RUN-001.md) · [D, E and F, matched paths, reservoirs and causal propagation](../R360/NOTES.md). The closed body's rest energy fixes its mass. Recovering a gas temperature from that mass requires the energy outside the gas and a state model.

### III · Challenge the inverse problem

[Drift versus a shell](../R356/NOTES.md) · [Tails and anisotropy](../R357/NOTES.md) · [Current calibration](../R358/NOTES.md) · [Entropy](../R361/NOTES.md). A count threshold above 3mc² distinguishes the two R357 populations. A joint position measurement distinguishes the R361 states. [Directional light](../R362/NOTES.md) and [spherical gravity](../R363/NOTES.md) require additional observables.

### IV · Compare with STO

[O1–O6](../R364/NOTES.md) have distinct domains. In the classical gas the kinetic stress calculation and the clock calculation share the same trajectories. Scale drift in O6 needs independent composition sensitivities. The local heating experiment cannot set O5's global average. The unresolved issue is whether an additional law fixes a differential response.

### V · Evaluate the analytical model

[Model](model.py) · [Checks](check.py) · [Figures](figures.py). Run from the repository root with the documented environment.

~~~sh
.venv/bin/python -B experiments/ET/model.py --species proton --temperature 1e12 --beta .999 --volume 1 --count 1000 --mass 1 --store 100 --cosine -1 --energy 2 --impulse 0 --y 25
.venv/bin/python -B experiments/ET/check.py
.venv/bin/python -B experiments/ET/figures.py
~~~

Inputs are SI. Choose electron, muon or proton in separate fixed-composition examples. Temperature is in K, proper volume in m³, initial total mass in kg, additional stored energy in J, net lab energy in J and collinear impulse in kg m/s. The propagation cosine is in the laboratory. The ray is an independent Planck-field diagnostic. The dimensionless y selects E/(mc²) in the initial particle spectrum. The reported momentum density uses q = |p|/(mc) at that same energy. In R355 q instead denotes a velocity component. R359 uses the opposite metric sign, so its positive gas trace corresponds to minus the trace here.

A specified number, temperature and species determine the gas energy. The free store and support budget let the total vary consistently. A negative budget is rejected. Positive budget alone does not establish mechanical feasibility. External transfers determine final mass and speed. Final temperature requires a partition law. The analytical parameter map uses exact probability densities evaluated numerically. No stochastic trajectories enter the evidence. A zero-temperature point mass and light-speed bulk limit are excluded from the smooth density interface.

### VI · Decide what a measurement could reject

[R364](../R364/NOTES.md) separates the stress residual from the equilibrium residual. Source checks cover ion spectroscopy, blackbody shifts, Doppler radiometry, heavy-ion photons, jets and compact stars. No joint data set was fitted. The next measurement design needs independent stress calibration, particle current, a tracked cohort, a bath temperature and their covariance. With the present assumptions a discrepancy could challenge the common description. E3–E5 remain unassigned.

## Relations to earlier EUREKA cases

| Existing result | Use in ET | Limit on reuse |
|---|---|---|
| [R178](../R178/RUN-001.md) and [R179](../R179/RUN-001.md) | R355 takes the instantaneous point trace mc²/g. | A fixed-energy time average on one trajectory is a different measure from a census of many clocks. |
| [R180](../R180/RUN-001.md) | During R360 heating, boundary fluxes and the change in the virial enter a finite time window. | Only settled endpoints in R359 admit the stationary cancellation without those terms. |
| [R184](../R184/RUN-001.md) and [R185](../R185/RUN-001.md) | A spherical photon cavity can have equilibrium yet lose radial stiffness. At fixed tension the earlier model is marginal at bath capacity three times radiation capacity. | A support energy budget in the ET evaluator cannot certify stability or confinement. |
| [R186 F05](../R186/RUN-001.md) and [STO moving calorimeter](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/moving-calorimeter.md) | Both costs in R354 were known. For initial rest energy 4 J, cp = 3 J and rest gain 1 J, the earlier values are √34−5 J at fixed momentum and 5/4 J at fixed speed. | Equal costs cannot be assumed across illumination patterns. R354 supplies an opening control for the clock study. |
