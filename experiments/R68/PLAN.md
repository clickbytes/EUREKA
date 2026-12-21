# R68 · Work history and finite pressure measurements

Frozen 2026-12-21 after review of R67/T01–T05.
Parent plan 7c6c09aefa3c835ba597cefeda4ade623bf6b026,
R66 publication f9e43c3. The next publication IDs are assigned at integration.
Development controls only.

```mermaid
flowchart TD
    A["R67/T03 · peak kinetic energy"] --> T1["T01 · minimum cumulative positive work"]
    B["R66/T01 · proper acceleration"] --> T2["T02 · upper bound on positive work"]
    A --> T2
    T1 --> T3["T03 · same record, different work"]
    T2 --> T3
    C["R67/T04 · sensor pressure"] --> T4["T04 · interval-valued point sensors"]
    T4 --> T5["T05 · sharp peak from force and many sensors"]
    D["P016/F01 · reconstruction"] --> T3
    D --> T5
```

| Target | Question or transform | Required outcome |
|---|---|---|
| T01 | At fixed D, T, rest endpoints, acceleration cap and mass, is minimum cumulative positive mechanical work the lowest achievable peak kinetic energy? | Exact minimum and attaining witness. |
| T02 | Does W_plus <= maD/2 follow from force bound and rest endpoints? | Proof, equality criteria and a nondegenerate regime where equality is attainable, or precise gap. |
| T03 | Can two histories have equal D, T and peak kinetic energy but differing cumulative positive work? | Explicit admissible witnesses and exact discrepancy, or obstruction with boundary conditions. |
| T04 | Given any finite collection of point-pressure intervals, what are the least and greatest compatible nonnegative G-Lipschitz fields? | Exact compatibility and sharp integral interval, including inconsistent sensor data and G=0. |
| T05 | Add exact total force to T04. Which peak pressures are attainable? | Exact feasibility criterion and proof of attained sharp interval. Identify at least one concrete case and smallest useful added sensor among declared choices. |

T01–T03 use standard relativistic point-particle energy, constant m>0,
R66 forward straight flat motion, rest endpoints, proper acceleration
cap a>0, optional finite C, SI energy in J. Mechanical force in the
lab is dp/dt=m dw/dt, work integrates force times velocity. Define
W_plus as integral of the positive part of instantaneous lab power;
exclude fuel, heat, internal energy and energy returned by braking.
Signed net work at rest endpoints vanishes. No implicit acceleration
energy cost or material model.

T04–T05 use a stationary 1D plate strip with pressure uniform over
width b>0, length L>0, global Lipschitz bound G>=0, nonnegative
pressure, free endpoints, finite point sensors with closed bounded
nonnegative intervals, exact locations, and at least one sensor.
T05 adds exact total force F>=0. Work and pressure branches use
distinct physical premises.

One analytic proof or obstruction and one independent control per
target with exact algebra or 50-digit quadrature, normalized tolerance
1e-8. Include rest or zero-force degeneracy, cap saturation,
incompatible data, uncertainty and dimensional checks. Log corrections
and actual outputs. Literature/source context screen for each branch.
Three Luna high agents independently assigned. Coordinator publishes
formulas, controls, graph and next targets locally.
