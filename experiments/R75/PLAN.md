# R75 · General Theory of Objectivity mass-scale transformations

Frozen 2026-12-21. The author requested explicit comparison of the
theory's checked formulas across pinned repositories. After targeted
nonrecursive initialization, objectivity and mass-confusion are now
available as additional read-only inputs. Baseline a26c012ab4b0eff14bb9ec6b376956957f869081.

~~~mermaid
flowchart TD
    A["objectivity S2 two-origin mass ratio"] --> T1["T01 · finite scale-ratio inverse"]
    A --> T2["T02 · finite gradient and free-fall comparison"]
    B["objectivity S3 position-dependent mass"] --> T2
    A --> T3["T03 · exact finite sensitivity vs linear expansion"]
    C["mass-confusion composition and binding controls"] --> T3
    C --> T4["T04 · fixed energy vs matched gamma"]
    D["P024/F02 calibrated response"] --> T4
    E["STO material-time double ratio"] --> T5["T05 · scale ratio and nuisance rank"]
    F["objectivity S4 common time"] --> T5
    T1 --> T5
    T3 --> T5
~~~

| Target | Direct formula transform | Completion |
|---|---|---|
| T01 | objectivity S1/S2 two-origin mass m_i=a_i Lambda+b_i H | Derive exact finite ratio as a function of x=H/Lambda; invert x with known coefficients, characterize attainable ratio and singularity for proportional coefficients. |
| T02 | objectivity S3 position-dependent mass action and S2 | Derive relativistic one-dimensional variable-mass dynamics and rest acceleration; transform two mass-proportional clock ratios to differential acceleration at rest. Explicitly identify caveat for finite velocities and forces/external field. |
| T03 | S2 derivative f_A-f_B and mass-confusion composition caution | Derive exact finite log-ratio change, second-order term and bound using f_i in [0,1]. Quantify loss from treating total mass coefficient as transition sensitivity; give a consistent two-level energy difference example. |
| T04 | mass-confusion fixed kinetic energy composition confound and P024 rate model | Transform fixed kinetic energy to equal gamma conditions for varying masses; derive exact spurious two-setting double ratio for clock rate at equal kinetic energy but differing masses, contrast matched gamma. |
| T05 | objectivity S4 normalized rate matrix, STO material-time K, mass-confusion C-0001 common-unit invariance | Derive exact finite double ratio with common setting factor and two-origin mass-proportional transition model; compare to T01 inverse. Prove identifiability or nuisance degeneracy if unknown setting-specific channel gains. |

SI m_i in kg, Lambda and H as positive mass-scale quantities in kg
(H denotes Higgs-related scale expressed in mass units, distinct from
Hamiltonian energy); nonnegative known coefficients, each mass positive.
Frequency proportional to mass is the source toy-model hypothesis,
not generally true for transition frequencies. T02 flat prescribed
external static scalar mass field, Lagrangian -m(x)c² sqrt(1-v²/c²),
constant labels, no additional force. T04 use conventional relativistic
kinetic energy, rest rates stable and calibrated, ideal clocks in
named inertial lab. T05 positive rates, no measurement data; unknown
differential gain is explicitly a nuisance. Derive conditional rank
and finite transforms; no empirical physical violation claim.
One proof or explicit obstruction and independent exact or 50-digit
check per target; normalized tolerance 1e-8. Include proportional
coefficients, zero speed and matched gamma, units, bound signs and
invalid inverse. Three high-reasoning Luna agents, separate files.
No native claim or material-time programme update in source repos.
Only EUREKA receives local comparative evidence.

Pinned objectivity fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d,
proofs/scale.py S1-S4, README.md O6;
mass-confusion 81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f,
docs/material-time.md and claims/C-0001.md;
STO 27f8d868ed16cc121bd908dd641cb5859611d6a4,
docs/material-time.md (source proposal and synthetic controls);
time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1,
D3-001, D1-065/068; P024.
