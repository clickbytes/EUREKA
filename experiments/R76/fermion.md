# R76 · Cold Fermi gas thermodynamics and local trace (T01, T05)

Frozen plan `experiments/R76/PLAN.md` at `a5fa5ca5bce3f7a62394c751dee2ccd6f1c8b6ba`; execution checkout matches. Pinned source: mass-confusion `81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f`, `analysis/scales.py` and claim C-0003; STO `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `proofs/correspondence.py` E9b/E10. Only `experiments/R76/fermion.md` and `fermion_check.py` changed; no commits.

## T01 · Zero-temperature Fermi mean, pressure and chemical potential

For a spin-1/2 ideal electron gas at zero temperature, let `p_F=ħ(3π²n)^(1/3)`, `x=p_F/(m_e c)`, and `E(p)=sqrt(p²c²+m_e²c⁴)`. State counting gives
`n=p_F³/(3π²ħ³)`.
The exact mean kinetic energy per electron, excluding rest mass as in C-0003, is

`e_kin(n)=3/p_F³ ∫₀^{p_F}p²[E(p)−m_ec²]dp`
`=m_ec²{(3/(8x³))[x(2x²+1)sqrt(1+x²)−asinh x]−1}`.

The full electron energy density is `ε_e=n(m_ec²+e_kin)`. The pressure from the occupied momentum states is
`P_e=(1/(3π²ħ³))∫₀^{p_F}p⁴c²/E(p)dp`
`=(m_e⁴c⁵/(24π²ħ³))[x(2x²−3)sqrt(1+x²)+3asinh x]`.
Differentiating `ε_e` with respect to number density gives the Fermi chemical potential including rest energy,
`μ_electron=dε_e/dn=E(p_F)=m_ec²sqrt(1+x²)`.
At zero temperature the Gibbs-Duhem identity is
`P_e=n μ_electron−ε_e=n² d(ε_e/n)/dn=n² de_kin/dn`.

Limits:
`x≪1`: `e_kin/(m_ec²)=3x²/10−3x⁴/56+O(x⁶)`, `P_e/(n m_ec²)=x²/5+O(x⁴)` (nonrelativistic degeneracy pressure).
`x≫1`: `e_kin/(m_ec²)=3x/4−1+o(1)`, `P_e/(n m_ec²)=x/4+o(x)` (ultrarelativistic gas, `P≈ε_e/3` at leading order).
The terms have dimensions `e_kin,μ` in joules, `P` and `ε` in pascals; `x` is dimensionless.

This verifies the thermodynamic identity needed for STO E9b. E9b additionally assumes a single cold species, local thermodynamic equilibrium, and the static TOV balance `d ln N=−dP/(ε+P)`. Then `d ln μ=dP/(ε+P)` gives `μN=constant` along the star. The gas formulas alone do not supply a stellar metric or equilibrium profile.

Source C-0003 status is **computed**, novelty marked **known**, and its statement check is “not compared.” `analysis/scales.py` evaluates the exact relativistic mean formula for `x≥10⁻³` and switches to the leading nonrelativistic approximation `0.3 x²m_ec²` below that threshold. Its C-0003 model is explicitly a crude uniform sphere with charge-one Coulomb coefficient and Newtonian self-gravity, not a realistic stellar equation of state. Here the exact integral is used throughout; no claim about observed stars is made.

## T05 · Gas, Coulomb and ion material trace

At fixed composition, let `n` be electron number density and take a fixed ion rest mass per electron `μ_comp m_p` (for example `μ_comp=2` as in a fully ionized helium-like composition). Its local energy density is
`ε_i=n μ_comp m_pc²`, with `P_i=0`.

The source's C-0003 Coulomb energy per electron is `−0.9 αħc/r_s`, where `r_s=(3/(4πn))^(1/3)`. Thus a local density with the same scaling is
`ε_C=−A n^(4/3)`, `A=0.9 αħc(4π/3)^(1/3)`.
Thermodynamic pressure at fixed composition is `P=n dε/dn−ε`, so
`P_C=−(A/3)n^(4/3)=ε_C/3`.
Although this Coulomb energy is negative, its homogeneous `n^(4/3)` term is traceless: `ε_C−3P_C=0`.

For the degenerate electron gas,
`ε_e−3P_e=(1/(π²ħ³))∫₀^{p_F}p²(m_e²c⁴/E(p))dp`
`=(m_e⁴c⁵/(π²ħ³))∫₀ˣ y²/sqrt(1+y²)dy > 0` for finite `x>0`.
The combined local material tensor therefore has

`ε_tot=ε_e+ε_i+ε_C`, `P_tot=P_e+P_C`,
`ε_tot−3P_tot=(ε_e−3P_e)+ε_i > 0`.

This sign statement is conditional on the specified zero-temperature ideal gas, fixed-composition ion rest term, and Coulomb scaling. In the ultrarelativistic limit the electron trace fraction tends to zero, while the fixed ion rest contribution remains positive. It is not a trace calculation for C-0003's whole sphere including its Newtonian gravitational binding: `W=−3GM²/(5R)` is a global energy term, not a local material pressure or local `T⁰⁰` contribution. Do not insert `W` into `ε−3P`.

STO E10 concerns the **global** static GR integral `∫(ε−3P)N dV=Mc²−6∫PNdV`, paired with the Tolman mass `∫(ε+3P)N dV=Mc²`. E9b concerns local equilibrium chemical potential and lapse. Neither formula makes the uniform-sphere Newtonian energy minimum a relativistic equilibrium star. The expressions here derive a candidate local material EOS trace only; a full stellar solution would require TOV and boundary matching.

## SI controls and run record

The independent check uses mpmath 1.3.0 at 50 decimal digits and CODATA values copied from the pinned `analysis/scales.py`: `c=299792458 m/s`, `ħ=1.054571817×10⁻³⁴ J·s`, `m_e=9.1093837139×10⁻³¹ kg`, `m_p=1.67262192595×10⁻²⁷ kg`, `α=7.2973525643×10⁻³`. It compares the mean integral to its closed form, tests `μ=(ε+P)/n`, checks the pressure limits at small and large `x`, and evaluates the gas+Coulomb+ion trace.

Command: `.venv/bin/python experiments/R76/fermion_check.py`

```text
PASS mean integral, thermodynamic pressure and chemical potential
PASS nonrelativistic and ultrarelativistic pressure limits
PASS gas+Coulomb+ion local trace identity
x_small,x_large,pressure ratios = 0.00001 10000.0 0.999999999964285714 0.999999990000001398
SI x=2.3: n,mu_total,eps_total,P_total = 7.13613607799e+36 3.00859995972e-10 2.14668868105e+27 2.89190631707e+23
eps_coulomb, P_coulomb, trace = -4.59852342151e+21 -1.5328411405e+21 2.14582110916e+27
```

Numerical residuals are below `1e−35` relative in the EOS identity, much tighter than the frozen `1e−8` tolerance. A first direct finite-difference attempt on `e_kin(n)` was unstable at small `x` because the closed expression subtracts nearby terms; the source thermodynamic check was instead evaluated through `nμ−ε=P` at 50 digits, with the derivative relation established analytically. A first exact-equality assertion for `ε_C=3P_C` also hit final-digit rounding and was replaced by a relative residual. These failures and fixes do not alter the derived identities.
