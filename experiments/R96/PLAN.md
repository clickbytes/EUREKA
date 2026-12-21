# R96 · Radiation force from directional moments and stress records

Five-target continuation of R95 anisotropy and MATTER/SIRA physical-sector-separation proposal. Candidate P049. Read pinned SIRA research/notes/N13-no-scalar.md, research/n13_check.py and models.py moment cases (read only), MATTER docs/physical-sector-separation.md, STO trace/Maxwell T1 and E6c pressure caveats. Source pins docs/pins.json. Classical nonnegative angular radiation measure with total energy density E>0 at a planar two-sided ideal absorber at rest. Let mu in [-1,1] be direction cosine w.r.t. normal, normalized measure w, m_j=∫mu^j dw, h=∫mu|mu| dw. Incident energy flux c E|mu| and normal momentum per energy mu/c yield signed force per area E h for the stated absorber; neglect re-emission and body acceleration. Trace-free massless stress has scalar mean pressure E/3, axial flux c E m1 and normal stress E m2. Axially symmetric measure in 3D uses uniform azimuth. No claim a universal pressure determines radiation force. Frozen plan, exact rational controls, normalized and absolute precision 1e-8, use 50 digits where needed. Budget 12 minutes of ongoing session. No upstream scripts executed.

~~~mermaid
flowchart TD
  A["SIRA N13 mirror obstruction"] --> T1["T01 sharp h range from m1 only"]
  B["R95 anisotropic pressure / MATTER PSS"] --> T2["T02 sharp zero-flux bound at fixed m2"]
  T1 --> T3["T03 feasible general m1,m2,h"]
  T2 --> T3
  T2 --> T4["T04 identical full stress tensor / different absorber force"]
  T3 --> T5["T05 more odd moments and direct sensor"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Reproduce SIRA N13 parity and linear m1 minimax result independently. Derive sharp conditional h envelope for arbitrary signed m1 via convex/concave hull of mu|mu| on [-1,1]. Find optimal estimator at fixed m1 and global minimax error, compare native linear result. Include point masses, tangent/chord equality, m1=0 and endpoints; distinguish fixed m1 uncertainty from worst-case global. |
| T02 | Given m1=0,m2=s in [0,1], derive sharp max/min h with positive/negative half moments and Jensen/Cauchy. Construct finite angular distributions attaining endpoints for every s, including s=0,1. Compute global worst-case over s and compare N13 m1-only error. No force inference solely from zero flux. |
| T03 | For arbitrary feasible m=m1,s=m2, split second moments a=E[mu² 1_mu>0], b=s-a. Let q=E[mu 1_mu>0], negative first q-m. Derive necessary/sufficient feasibility for a,b via half-moment constraints and total mass, construct at most three atoms including zero. Handle a=0,b=0 and m²<=s<=1. Obtain h interval by piecewise algebra or exact optimization, check s=1, s=m², m=0 and nonzero examples. |
| T04 | Lift T02 attaining distributions to axially symmetric 3D massless angular ensembles. Compare all components T^{00},T^{0i},T^{ij} and trace; prove same full local tensor (including flux) but different two-sided absorber force. Distinguish tensor transformation under boosts from detector rest frame and colliding/re-emission dynamics. Compare STO Maxwell trace and MATTER sector-reduction test. Include explicit s=1/3 and s=1/2 rational examples. |
| T05 | Add odd m3 observation. Construct exact signed perturbation on six directions ±1/3,±2/3,±1 preserving m0,m1,m2,m3 and changing h, with positive baseline and small admissible perturbation. Compare direct two hemisphere second-moment readings P+,P− giving h exactly and error interval, native SIRA sensor. Give an explicit polynomial m1,m3 estimator and certified uniform residual bound via extrema, compare N13. State minimality only within candidate sensors; no emission law or empirical radiative measurement. |

Three Luna High agents disjoint T01/T02, T03, T04; coordinator T05, exact independent controls and cross-review. Track SHA, source file hashes and exact checks. No external empirical data. Record failures and model boundary; publish paper/registry and next graph. Next graph selected based on achievable moment bounds, sensor cost or full tensor information loss.
