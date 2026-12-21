# R86 · Does a finite-range mediator retain hidden stress information?

Frozen research question following R85/T04 and T05. Candidate P039. Classical static linear scalar mediator introduced as an explicit comparative model. No empirical claim. Parent baseline R85 boundary and spatial-probe evidence reviewed during design; all displayed expected controls are development evidence. Start after recording the frozen commit and input hashes. Use c=hbar=1, -+++ signature, positive scalar range parameter mu>=0, real weak coupling g with mass dimension -1, scalar response psi with dimension one, trace source density T with dimension four. Flat prescribed geometry; no gravitational backreaction or actual atomic clock model. Source inputs read only at pins in docs/pins.json: STO TC1–TC2, E6/E6c, Objectivity S2/S3, time-matters D3-008, and EUREKA P037 and R85. The Helmholtz response is a new conditional ansatz.

~~~mermaid
flowchart TD
  A["R85/T04 complete trace cancellation"] --> T1["T01 finite-range spherical exterior charge"]
  B["R85/T04 cavity balance"] --> T2["T02 matched-energy wall model and form factor"]
  T1 --> T2
  C["R85/T05 coherent spatial weight"] --> T3["T03 periodic transfer function and detector averaging"]
  T2 --> T4["T04 two-range inverse and moment obstruction"]
  T3 --> T5["T05 differential clock and acceleration transfer"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Solve (nabla²−mu²)psi=−g T for static spherical compact signed trace using regularity at origin and decay at infinity. Derive exterior Yukawa amplitude from angular Green integral and radial ODE, including surface delta sources. Derive mu→0 monopole and first nontrivial dimensionless mu R correction. Controls uniform ball, thin shell, zero integrated signed source, singular radial point excluded except distributional limit. |
| T02 | Use R85 thin shell isotropic stress balance, shell energy and tension as independent inputs. Build two stationary idealized spherical sources with same total E and P=0 but different radial trace. Derive exact finite-range charge difference and small-mu limit. Test p=0, p=epsilon/3, a shell energy chosen to satisfy surface DEC and positive total energy. Distinguish matching E from matching size and shell constitutive law. Source inhomogeneity must be modeled explicitly. |
| T03 | Solve periodic Helmholtz equation for mean and cos(2kx) components of R85 coherent trace. Compare uniform detector and W=1+cos(2kx), phase randomized control, spatial shift by half harmonic wavelength. Examine mu=0 zero-mode solvability and constant gauge, finite positive mu and k→0. Compute exact transfer and detector normalization. |
| T04 | For spherical sources with known total signed trace, examine whether two calibrated finite-range charges identify radial structure. Construct finite signed shell measures at distinct radii; test rank, exact null family and low-mu moment conditioning. If using nonnegative densities, choose positive baseline plus signed perturbation with sufficiently small amplitude. Distinguish imposed trace distribution from mechanically admissible full stress history. |
| T05 | Assume a local mass sensitivities model ln m_i = ln m_i0 + s_i psi/psi_ref and conditional transition ln nu_i = ln nu_i0 + K_i psi/psi_ref, psi_ref>0 mass scale. In flat rest model derive differential acceleration and clock gradients; compare P031/F05 and D3-008 common mode. Combine mediator form-factor attenuation with rank of measured contrasts, unknown coupling, unknown detector gain. Controls matched sensitivity, unknown relative gain, uniform mode, two radii or two harmonics, spatial reversal and null signal. Keep local clock phase law and scalar propagation declared separately. |

Methods: two independent algebraic derivations where specified; exact symbolic and 50-digit mpmath checks, absolute and normalized tolerance 1e-8, report singular limits and invalid domain. No upstream scripts executed. Three Luna High agents with disjoint evidence: T01/T02, T03/T04, T05 plus independent cross-review. Coordinator integrates and independently tests representative control. Budget 12 minutes of the active one-hour session, or mark incomplete targets OPEN. Compare alternatives on the same input records. Next graph selected from whether the exterior amplitude, spatial filtering or calibration provides a useful discriminator. All outcomes conditional on stipulated propagation and couplings. Preserve failure logs. Run wrappers and full atlas/negative controls before publication. Source hashes, commands and exact plan SHA in RUN-001.md.
