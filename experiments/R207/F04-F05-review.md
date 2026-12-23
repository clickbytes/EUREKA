# R207 · Independent review of the finite-range comparisons

Checked the [R86 transfer](../R86/spherical.md), [R87 pressure](../R87/pressure.md) and [pressure cap](../R87/bounds.md) against the exact scripts [F04](F04.py) and [F05](F05.py). Both pass under the following restrictions.

## F04

The radial Green solution outside a shell has only the decaying branch for positive inverse range and the zero-at-infinity branch at zero. Continuity with the regular interior and the outward jump of $r^2\psi'$ by $-gS/(4\pi)$ fix the sign and normalization. The radiation and tension shell energies are in ratio $2:1$ for the stipulated equal surface energy density and tension. Radiation gives no trace and the wall contributes its own negative energy minus twice that energy, accounting for the full negative total. The first size-dependent charge term is quadratic in inverse range. The exterior field also has the common exponential factor, which can have a linear term for a single source.

The four-shell example cancels the total and both range rows exactly. The greatest absolute entry of the perturbation is 209, so a baseline of 210 leaves at least one unit in every component for either sign. Distinct second moments survive. These are signed source assignments with a positive example. Mechanical admissibility would require further information.

## F05

For the uniform pressure change with both energies fixed, the potential difference inside obeys $\nabla^2\Delta U=12\pi G\Delta p$. Regularity and zero exterior difference fix $\Delta U=2\pi G\Delta p(r^2-a^2)$ and the outward derivative jump is $-4\pi Ga\Delta p$, consistent with the wall's active energy change. The finite-range charge decreases with increasing pressure because the ball average is below the wall kernel.

For positive total energy set $z=E_i/E$, $t=pV/E$. At fixed $z$ the largest span of $3t$ is $\min(3z,2-2z)$, zero at either end of the split interval and maximal at $z=2/5$. The $6/5$ factor applies only to comparisons with the same split. The normalized charge is $-h+(z-3t)(h-f)$. Comparing $(1,0)$ and $(2/5,2/5)$ gives a $9/5$ span if the split may change. The zero-energy case has no pressure freedom. None of these bounds establish material realizability.

This review covers the static source comparisons only. Both commands passed.

    .venv/bin/python -B experiments/R207/F04.py
    .venv/bin/python -B experiments/R207/F05.py
