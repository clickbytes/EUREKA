# R76 · Cold-matter mass scales and trace consistency

Frozen 2026-12-21 from mass-confusion C-0003 and STO E9b/E10.
Parent d4eed644403f2a56c7a029997546f8e045431146.
The source is a computed uniform-sphere toy model. Derive analytic
relations and compare its checked numerical rows without running
upstream scripts or treating the model as realistic stellar structure.

~~~mermaid
flowchart TD
    A["mass-confusion C-0003 relativistic Fermi gas"] --> T1["T01 · pressure and chemical potential"]
    A --> T2["T02 · exact variational collapse threshold"]
    A --> T3["T03 · nonrelativistic radius maximum"]
    T2 --> T4["T04 · kinetic virial fraction"]
    T1 --> T4
    B["STO E9b matter lapse"] --> T1
    C["STO E10 trace"] --> T5["T05 · fermion and Coulomb trace"]
    T1 --> T5
    T3 --> T5
~~~

| Target | Question or transform | Completion |
|---|---|---|
| T01 | Source Fermi mean kinetic energy at density n, x=pF/(m_e c), compare zero-temperature identity mu=(eps+P)/n | Derive mean integral, pressure n² d(e/n? specify per-particle e)/dn and chemical potential including rest. Recover nonrelativistic and ultrarelativistic pressure limits. |
| T02 | Uniform Newtonian sphere at fixed mass, binding magnitudes C and W proportional to 1/R | Rewrite energy per electron in x as convex kinetic function minus linear attraction; exact finite-radius existence and critical mass with source Coulomb term. Compare source grid and numerical values. |
| T03 | Nonrelativistic limit of C-0003 sphere | Obtain analytic radius as function of particle number, exact radius-max condition and mass/radius scales with constants; compare source numbers as approximate. |
| T04 | Exact stationary variational energy balance | Derive general kinetic share K/(K+C+W), rigorous bounds and limiting values, distinguish source nonrelativistic one-third from finite-relativistic case. |
| T05 | STO E9b/E10 and source material EOS with degenerate electrons, fixed ions and Coulomb term | Derive energy-density trace eps−3P from gas integrals and Coulomb scale term; show sign for this conditional model and discuss local lapse vs global uniform-sphere energy minimum. |

SI, spin-1/2 zero-temperature ideal electron gas, fixed electron number N,
x=hbar(3 pi² n)^(1/3)/(m_e c). Source kinetic energy excludes electron
rest; T01/T05 include it where total eps needed. C-0003 uniform
sphere N=M/(mu_e m_p), radius R, n=N/(4pi R³/3),
C=N*0.9*alpha*hbar*c*(4pi n/3)^(1/3), W=.6*G M²/R, signs
E_total=K−C−W. Ignore GR in the variational sphere, charge-1 Coulomb
coefficient as source, no observed star predictions. T05 local
energy density includes cold fixed-composition ion rest term
and Coulomb energy density with n^(4/3) scaling; do not treat
Newtonian gravitational binding as local material pressure.
Use source constants at pinned revision, exact dimensionless
analysis and independent 50-digit quadrature or symbolic checks.
Quantify any difference with stored rounded model rows, not
observational fit. One proof plus independent control per target,
normalized absolute 1e-8, document finite-domain and approximation
limits. Three high-reasoning Luna agents, distinct files.
No source changes or native promotion.

Pinned mass-confusion 81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f
claims/C-0003.md, analysis/scales.py and analysis/results/scales.csv;
STO 27f8d868ed16cc121bd908dd641cb5859611d6a4
proofs/correspondence.py E9b/E10; SIRA c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f
mass inversions; P023/P025.
