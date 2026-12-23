# R202/F04 · Independent review of E-142

**Conditional pass.** Compared [F04](F04.md) with the [R185 plan](../R185/PLAN.md), [run](../R185/RUN-001.md) and STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, docs/pressure-radiation-stress.md line 5 and docs/moving-calorimeter.md line 7. The sources give the radiation pressure and a warning about heat versus retained energy. The thermal bath, wall and quasistatic protocol are explicit additional assumptions.

- At fixed combined entropy, the radiation entropy is proportional to R³θ³. Its radius derivative at fixed θ is Cᵣ/R. The common temperature therefore changes by d ln θ = −d ln R/(1+b), where b is the local capacity ratio. Pressures agree at the comparison point and vary along the finite-bath displacements.
- At balance write the outward force as 8πRσ times (pR/(2σ)−1). The logarithmic derivative of the pressure-to-tension ratio is 1−4/(1+b)−2m. Hence k = 8πσ[2m−1+4/(1+b)] in N/m. The sign switch at b = 3 uses constant tension. A prescribed-temperature bath requires the potential W−pV, with the same local slope as the infinite-capacity limit.
- For a rigid photon bath, differentiating ln P with respect to ln z gives 3(1−z³)/(z³+3). At λ = 1 the unique maximum is P = 1 and its second log derivative is −9/4. Thus 1−P starts with 9(z−1)²/8. Integration of z(1−P) yields the cubic coefficient 3/8, excluding a minimum. Changing the entropy across preparations shifts this maximum through unity. The two stated y values have ratio 16 and their y+3 values have ratio 2, so the cubed balance law gives the same entropy on both branches. The signs match the independent stiffness test.

Replayed from the repository root. Both commands exited zero.

~~~text
.venv/bin/python -B experiments/R202/F04.py
R202 F04: entropy derivative, matched pressure, thermostat and photon fold PASS
.venv/bin/python -B experiments/R185/check.py
R185 F01–F05: thermal boundaries, stiffness, power laws and photon fold PASS
~~~

The review concerns the reversible radial mode only. No dynamical stability or experimental validation follows.
