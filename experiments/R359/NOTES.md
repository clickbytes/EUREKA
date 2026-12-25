# R359 · What is weighed when a gas is heated?

[Plan](PLAN.md) · [Exact checks](check.py) · [Prior gas translation](../R308/NOTES.md) · [Endpoint control](../R354/RUN-001.md). STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4. Conditional E1 throughout. Compare stationary endpoints in flat spacetime. The boundary encloses the walls, supports, fields and stores, excluding the external heater. Use signature (+---), coordinates (ct,x,y,z), energy density in J/m³. Average over a stationary ensemble. Gravity and external supports are excluded.

## F01 · Rest gas to stress

For a uniform, isotropic, dilute gas of identical particles of mass m>0, sample each particle once on a box rest slice. Set r=dτ/dt₀=mc²/ε, ε²=m²c⁴+q²c², q the momentum magnitude. At number density n the kinetic energy density including rest energy is e=n⟨ε⟩. Momentum transfer to a reflecting wall gives P=n⟨q²c²/ε⟩/3 by isotropy (twice the normal momentum times the incident normal flux over the incoming half). Thus

$$e-3P=nmc²⟨r⟩.$$

The right side counts proper time per box time weighted by rest energy density. The STO trace reading supplies this combination only. Cold particles give P=0. Free photons have e=3P yet can add energy to a cavity. A massive gas with ε≫mc² approaches the radiation pressure ratio. The trace alone misses that leading energy.

## F02 · Why pressure appears in a boost

Let T be stationary and spatially localized, conserved for the complete box. Integrate ∂ₖ(xⁱTᵏʲ)=Tⁱʲ over space. The surface flux vanishes, hence ∫Tⁱʲd³x=0. The wall and other supports contribute −PV to each diagonal integral for proper gas volume V. This is a stress integral in joules, not a negative wall energy.

Boost to a lab where the box moves along +x at βc. For zero rest energy flux the tensor transformation gives T_lab⁰⁰=γ²(T⁰⁰+β²Tˣˣ), T_lab⁰ˣ=γ²β(T⁰⁰+Tˣˣ). The stationary lab slice contributes d³x₀/γ. Gas alone therefore gives (E,cp)=γ(eV+β²PV,β(eV+PV)). Subtracting βE from cp leaves βPV/γ. The supports cancel this residual exactly. At β=0 it vanishes even for the open gas subsystem. During energy injection the stationarity proof cannot be reused.

## F03 · Mass of the complete system

Writing W for all rest-frame energy outside the gas, the cancellation yields (E,cp)=γ(eV+W)(1,β). The invariant mass is (eV+W)/c². Equivalently, integrating the total trace yields (e−3P)V+W+3PV. Free photon trace zero therefore coexists with a cavity mass increment. Interaction energies must be assigned once, with the same partition at both endpoints. For fixed composition one may write eV=Nmc²+K_random. Do not add a separate thermal term to eV.

## F04 · A, heating at rest

For reversible quasistatic volume work and fixed particle number d(eV)=δQ₀−P dV, positive heat inward. Hence d(Mc²)=δQ₀−P dV+dW. In a lossless elastic enclosure storing all expansion work dW=P dV, so only the incoming heat changes the total. Fixed volume removes this work term. For a classical ideal gas at equilibrium, the Boltzmann weight exp(−aε), a=1/(k_B T₀), gives d⟨ε⟩/dT₀=Var(ε)/(k_B T₀²)>0 by differentiation. Since q²=ε²/c²−m²c², the same differentiation gives a positive covariance of q² with ε and increasing rms momentum. The mean vector remains zero. Integration by parts of q³ exp(−aε) from zero to infinity gives 3⟨1⟩=a⟨q²c²/ε⟩ and P=nk_B T₀. These monotonic pressure statements hold at fixed n. Ionization, pair production or leakage require new composition and energy balances.

## F05 · Can the clock determine the weighing result?

At fixed gas state add an isolated, symmetric store of rest energy B>0 to an otherwise identical box. The gas clocks and pressure agree and the mass differs by B/c². Even identical initial masses can yield different heating increments if one store supplies heat internally and the other stays charged during external heating ([R360](../R360/NOTES.md)). When ΔW=0 the change is exactly Δ(eV)/c². The next input needed for total mass is the support and store energy, or a measurement of net four-momentum transfer.
