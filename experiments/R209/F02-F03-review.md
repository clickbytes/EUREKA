# R209 · Independent cross-check of cold and thermal pressure inverses

Reviewed [F02](F02.md) and [F03](F03.md) including the corrected scopes of P047 and P048. Both pass under the stated thermodynamic and measurement assumptions.

## F02

The quotient derivative $(\epsilon/n)'=P/n^2$ fixes energy per particle only up to the reference constant on a connected density ray. Integrating a polytrope from $n_*$ subtracts $Kn_*^{\Gamma-1}/(\Gamma-1)$ from the coefficient of the linear density term. This is the required conversion between $C_*$ and $C$. Differentiating $q$ gives $P'/n$, so flat pressure provides no independent chemical gradient. At a unit lapse ratio only equal $q$ values are compatible and they leave the constant free.

The dominant energy inequality requires $C\ge B$. Positive enthalpy and the sound bound together require $C\ge\Gamma B$. For $1<\Gamma<2$ the first is stronger and tightest at the lower density, while for $\Gamma>2$ the second is stronger and tightest at the upper density. The inverse radial equilibrium expression also passes the surface check at $r=5,m=1$ since $D=15$ and $A=1$ there. Varying composition gives $C'$ from the chemical difference, so one anchor on a connected interval suffices with the full derivative supplied.

## F03

At fixed composition the thermal pressure null $nC$ changes entropy density by $-nC_T$. Its energy shift loses the linear-in-temperature term. Heat capacity requires the second derivative on the positive-temperature interval. The cusp example preserves first differentiability while invalidating a finite heat-capacity formula at the cusp. For the smooth alias the second derivative estimate follows from $6|w||w'|^2+3|w|^2|w''|\le42$, preserving the specified signs.

The independent hydrostatic check uses the product rule for $s\,d(NT)+n\,d(N\mu)$. The zero-entropy branch cannot enforce Tolman by division. In the anisotropic example $2\Delta/(rw)=2\lambda r/(1+P_0)$ integrates to the declared log lapse ratio with a regular central limit. This is a conservation calculation on prescribed geometry. The composition loop sign follows by integrating $x\,dT$ counterclockwise in $(T,x)$, giving minus the enclosed area.

Both exact controls passed on independent replay.

    .venv/bin/python -B experiments/R209/F02.py
    .venv/bin/python -B experiments/R209/F03.py
