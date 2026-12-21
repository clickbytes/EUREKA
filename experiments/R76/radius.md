# R76/T03–T04 · Radius maximum and kinetic virial share

## Source scope

Inputs are the uniform Newtonian cold sphere in mass-confusion C-0003 and `analysis/scales.py` at pinned revision `81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f`. The source uses a zero-temperature ideal electron Fermi gas, fixed `μ_e`, a charge-1 Coulomb term `C=0.9 α ħc N/r_s`, and Newtonian self-gravity `W=3GM²/(5R)`. It minimizes `E=K−C−W` in radius. This is the source toy model, not realistic stellar structure. Stored rows are rounded and the reported maximum is selected from a finite mass grid.

## T03 · Nonrelativistic analytic radius maximum

For electron number `N=M/(μ_e m_p)` in a uniform sphere, `n=3N/(4πR³)`, and `x=p_F/(m_ec)=ħ(9πN/(4R³))^(1/3)/(m_ec)`. In the nonrelativistic limit the source mean kinetic energy is `(3/10)x²m_ec²`. Hence

`K=A N^(5/3)/R²`, `C=B N^(4/3)/R`, `W=D N²/R`,

with `A=(3/10)(ħ²/m_e)(9π/4)^(2/3)`, `B=0.9 α ħc`, and `D=(3/5)G μ_e²m_p²`. At fixed N, the stationary minimum is

`R_*(N)=2A N^(5/3)/(B N^(4/3)+D N²) = 2A N^(1/3)/(B+D N^(2/3))`.

Differentiating its logarithm with respect to N gives a unique positive maximum at `D N_max^(2/3)=B`, i.e.

`N_max=(B/D)^(3/2)`, `M_max=μ_e m_p(B/D)^(3/2)`,

`R_max=A/sqrt(BD)`.

The radius scales as `μ_e^-1`, and the maximizing mass as `μ_e^-2`. The condition is equality of Coulomb and gravitational coefficients in the `1/R` attraction, not a Chandrasekhar stability limit; the nonrelativistic formula is only a scale/control.

Using the source constants, analytic maxima are `R_max=8.8445868447e7 m`, `M_max=4.2201318699e27 kg` for μ_e=1; and `4.4222934224e7 m`, `1.0550329675e27 kg` for μ_e=2. The stored radius rows (`8.844e7`, `4.422e7`) agree to their four-significant-digit rounding. Stored masses (`4.141e27`, `1.101e27`) are nearby grid-selected masses, about −1.87% and +4.36% from the analytic maximizers; they are not the exact derivative roots.

Dimensions: A has J·m², B has J·m, D has J·m, so R_* is metres and M_max kg. The idealized term definitions consistently give K,C,W in joules.

## T04 · Exact kinetic fraction at a stationary radius

For the exact relativistic mean kinetic energy per electron

`e(x)=m_ec²[3/(8x³){x(2x²+1)sqrt(1+x²)-asinh(x)}−1]`,

`K=N e(x)` and `x=κ N^(1/3)/R`, `κ=ħ(9π/4)^(1/3)/(m_ec)`. At a stationary radius, differentiating `K−C−W` with respect to R gives the exact virial identity

`C+W = −R dK/dR = N x e'(x)`.

Therefore the exact kinetic share of the positive magnitude sum is

`f_K=K/(K+C+W)=e(x)/(e(x)+x e'(x))`.

This fraction is not identically 1/3 for relativistic electrons. The integral form `e(x)=3∫_0^1 s²[ sqrt(1+x²s²)−1] m_ec² ds` implies `1 < x e'(x)/e(x) < 2` for finite x>0: pointwise, `1 < y u'(y)/u(y) < 2` for `u(y)=sqrt(1+y²)−1`, and integration preserves these inequalities. Thus `1/3 < f_K < 1/2`. In the nonrelativistic limit `x→0`, `e∝x²`, so `f_K→1/3`; in the ultrarelativistic kinetic limit `x→∞`, `e∝x`, so `f_K→1/2`.

For the source's hydrogen examples, independently solving the exact stationary equation gives `f_K=0.3333365863` at `M=1.90e27 kg` and `0.3383734421` at `M=M_sun`. The stored rows are `0.3333` and `0.3384`, consistent to four significant figures. At the Jupiter mass, the nonrelativistic one-third result is an excellent approximation; at solar mass the finite relativistic correction is visible.

This virial relation concerns the uniform-sphere variational model's global energy terms. It is not STO E10's local material trace or a local clock rate. Numerical controls use 50-digit mpmath evaluation/root solving and exact symbolic scaling identities; they do not upgrade C-0003 beyond its stated computed toy-model status.

## Verification

Run `.venv/bin/python experiments/R76/radius_check.py`. It computes the analytic maximum and source-grid comparisons, solves the exact finite-relativistic stationarity condition for both stored share rows, verifies the virial formula and limiting shares, and checks dimensions by explicit powers of SI units in this note. No source script is run or modified.
