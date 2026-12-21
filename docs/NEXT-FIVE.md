# Five questions for review

Generated from [research priorities](research-priorities.json). Scores schedule work. All ten proposals await a frozen research protocol. See [the method](RESEARCH.md).

~~~mermaid
flowchart TD
    P057_F02["P057/F02"] --> review["Independent review"]
    P051_F04["P051/F04"] --> review["Independent review"]
    P050_F05["P050/F05"] --> review["Independent review"]
    P053_F04["P053/F04"] --> review["Independent review"]
    P046_F01["P046/F01"] --> review["Independent review"]
    review --> next[Select next five]
~~~

### [P057/F02](../papers/P057/registry.json) · 0.830

Which emission order minimizes mass action for a fixed photon list and unequal waiting times?

R101 enumerated six orders. R111 asks whether a subset recursion and a local swap test can replace enumeration.

### [P051/F04](../papers/P051/registry.json) · 0.810

How much spectral information do simultaneous signed force and unsigned energy readings recover?

R112 extends the collinear Doppler example to finite coverage and noisy channels.

### [P050/F05](../papers/P050/registry.json) · 0.770

How much does a density cap estimated with uncertainty widen the three-speed error bound?

R110 assumes an independently known cap. Uncertainty in that input changes the choice of probe speed.

### [P053/F04](../papers/P053/registry.json) · 0.718

Which integrated bounds remain sharp under a rate cap on emissions?

R101 resolved fixed-list prefix feasibility. A continuous emission-rate cap requires a new reachable class.

### [P046/F01](../papers/P046/registry.json) · 0.680

Which additional slope sample most reduces the worst-case finite reconstruction interval?

R104 bounds reconstruction error for a given grid. Optimizing the next sample is open.

## Reserve questions

### [P047/F01](../papers/P047/registry.json) · 0.680

Which pressure data and normalization choices determine the integration constant in the cold equation of state?

F01 reconstructs epsilon/n up to C; F02 is a conditional route to recover C from calibrated lapse and density data.

### [P052/F02](../papers/P052/registry.json) · 0.680

How does the recoil mass interval change when the axial second moment is only partially known?

F02 gives bounds conditioned on a known axial second moment and identifies s=1 as the unrestricted case.

### [P040/F03](../papers/P040/registry.json) · 0.655

Under the stated DEC caps, when is the pressure bound attained and how does that limit the charge difference?

F03 gives a pressure cap and a charge-difference bound for a fixed endpoint split.

### [P053/F05](../papers/P053/registry.json) · 0.645

Which support and boundary terms distinguish the closed-coasting mass-phase identity from an emission-impulse claim?

The conditional registry identity explicitly requires complete finite-moment support and excludes an emission impulse.

### [P017/F05](../papers/P017/registry.json) · 0.635

Which endpoint or feasibility conditions determine the clipped ramp parameter in the minimum proper-time profile?

F05 gives a clipped ramp expression on a feasible-mean domain but does not state the endpoint cases in the formula itself.
