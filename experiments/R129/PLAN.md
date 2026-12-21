# A03 · R129 · Can a shared relativistic factor be tested without calibrating each instrument?

21 December 2026 UTC. Coordinator and worker. Candidate P082. Known development inputs b74aa41 P001, P022/F03–04, P067, P071, B05 clock trace, pinned time-matters, SEED and SPECIAL-THEORY-OF-OBJECTIVITY via docs/pins.json.

~~~mermaid
flowchart TD
 A[1 Match the rest and moving readings] --> B[2 Cancel offsets and gains]
 B --> C[3 Compare root and scaled root at several settings]
 C --> D[4 Identify or disprove uniqueness of a scale]
 D --> E[5 Exhibit alias and minimal repair]
~~~

Investigate a calibrated momentum coordinate z=pc/U in one lab and positive root family D_k(z)=1/sqrt(1+k²z²) for k>0. Multiple responses may contain unknown stable additive offsets and positive slopes. Can three settings including rest identify k? Compare known z and an unknown common multiplicative scale, a velocity-controlled experiment, zero slope, repeated and reversed settings, drift and a missing rest reading. Distinguish the B05 affine root from the P022 observed-rate norm. Do not assume calibrated b or identify D with a physical clock without a bridge. Prove identifiability, conditioning or obstruction under stated domains. Exact derivatives or inequalities and symbolic controls, no numerical experiment or simulation. Command .venv/bin/python experiments/R129/check.py. Budget 12 min plus review. Log plan commit, source pins, failures and limitations.
