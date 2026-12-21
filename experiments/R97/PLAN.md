# R97 · Moving absorber force as a directional distribution measurement

Five-target continuation of R96/T02/T04 sharp zero-flux stress witness; candidate P050. Read pinned SIRA N13 and physical-sector-separation, MATTER PSS, STO E6c/T1, time-matters frame and motion context, P049. Classical nonnegative axial massless angular measure w(mu) on [-1,1], E>0 lab energy density, absorber moving normal to its plane at constant beta=v/c in (-1,1), ideal two-sided absorption with externally maintained speed, no reflection or re-emission. Instantaneous rest-frame force per area, transverse area invariant under normal boost. For the directional energy transform use SR Lorentz boost of each null beam stress tensor; no independent new gravity theory. Known lab E,c and calibrated beta. R96 source distributions are development controls. Frozen five-target plan, analytic and 50-digit numerical controls normalized/absolute tolerance 1e-8. Budget 12 minutes of ongoing hour. Source pins docs/pins.json.

~~~mermaid
flowchart TD
  A["R96 ideal absorber moment h"] --> T1["T01 boosted directional force kernel"]
  B["R96 identical full T, opposite force"] --> T4["T04 zero-force frame vs zero-flux frame"]
  T1 --> T2["T02 scan derivative / distribution recovery"]
  T1 --> T4
  T2 --> T3["T03 finite noisy scan bounds"]
  T3 --> T5["T05 finite-position null families"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Derive beam E'=gamma²(1−beta mu)²E and aberrated mu'=(mu−beta)/(1−beta mu); normalized force K(beta)=F_rest/(E gamma²)=∫(mu−beta)|mu−beta| dw. Confirm beta=0 returns N13 h, compare transformed full stress via independent Lorentz matrix, including transverse azimuth, beam parallel/antiparallel and boundary beta→±1. Keep lab E in normalization. |
| T02 | Derive K'=-2∫|mu−beta|, K'' one-sided=2[1−2CDF] with atom convention, and distributional K'''=−4 w. Thus exact continuous velocity scans recover angular distribution under calibrated model. Include endpoints, atoms and uniform distribution, explicit finite discrete reconstruction from derivative jumps. Verify monotonicity and continuity differentiability requirements; no measurement of third derivative claimed. |
| T03 | For central second difference with step h, derive triangular smoothing of K'' and conservative CDF enclosure at beta±h with monotone CDF and bounded force errors transformed to K. Use explicit uniform and two-atom tests, sharp sample-noise coefficient 4epsilon/h², uncertainty near atoms and boundaries. If bounded density L, tradeoff O(Lh) smoothing vs O(epsilon/h²), optimize h estimate. Compare exact inversion with finite noisy data and pressure-moment measurements. |
| T04 | For R96 zero-mean extremizers at s∈(0,1), show Landau flux-free lab frame but nonzero force. Derive unique beta at which K=0 for positive and mirrored distributions, compare roots, s=1/3,1/2 endpoints. Calculate full transformed stress flux at force-free speed; distinguish net absorbed force from energy-frame momentum density. Include symmetric distribution and single-beam limiting case (zero may occur only at beta boundary). |
| T05 | Prove arbitrary finite calibrated beta samples cannot determine general angular measure: between neighboring probe velocities, kernels are quadratic polynomials with fixed sign; construct two positive measures supported in same open interval with same m0,m1,m2 yet different higher moments and same all probe readings. Compare if allowed grid finite known: form sensing matrix and rank, explicit reconstructable 3/4-node examples or obstruction. Provide a scan at a separating beta for a chosen witness, compare sensor choices and robust error. No minimality beyond declared probe class. |

Three Luna High agents disjoint T01/T02, T03, T04; coordinator T05 and independent checks. Record pins, plan SHA, errors and full output. No actual detector dynamics or response material assumed beyond prescribed absorption. Publish working paper and atlas; choose next interesting graph based on force-free frame contrast or scan inversion. No empirical claim or novelty declaration.
