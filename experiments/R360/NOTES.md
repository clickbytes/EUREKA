# R360 · Which changes survive a reversal of operations?

[Plan](PLAN.md) · [Exact checks](check.py) · [Endpoint derivation](../R354/RUN-001.md) · [Confinement](../R359/NOTES.md). STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4. Conditional E1. Track a complete receiver between inertial, settled states in flat spacetime. The heater and accelerator are external unless stated. Energy into the receiver is positive. Write each transfer as (ΔE,cΔpₓ) in joules. Let A=M₀c²>0 and H≥0 be the requested increase in total rest energy. Use b=v/c, g=(1−b²)^(−1/2), 0≤b<1. Mechanical acceleration here preserves rest state between endpoints. It may require distributed forces and relaxation.

## F01 · D, matched endpoints

Define j=(1,0), u=g(1,b). Starting at Aj, accelerating and then heating costs A(u−j) followed by Hu. Heating and then accelerating costs Hj followed by (A+H)(u−j). Both sums are (A+H)u−Aj. The accelerator's extra cost on the second path equals H(u−j), exactly what the heater saves. The environment receives the opposite transfers. For H=0 or b=0 this difference is zero.

Equal final mass and speed fix total four-momentum. Matching a thermodynamic state additionally requires equal volume, composition, constraints, support state and equilibration within a unique phase. A shock, a metastable phase or a residual temperature gradient defeats the inference from endpoints alone. With entropy balance ΔS=∫δQ_rev/T for a reversible reference path, an irreversible path to the same equilibrium endpoint must compensate entropy production by changing entropy exchange. No STO clock rule here specifies that exchange.

## F02 · A–C, the impulse selects the protocol

At rest symmetric absorption deposits (H,0). At constant speed the two opposite lab beams must carry energies gH(1±b)/2, since their sum is gH and their difference is gbH. At b=0.999 and H=1 J this requires exactly 1000/√1999 J and 999/√1999 J/c of net momentum (the former is energy). At fixed lab momentum, equal beams deposit (Q,0). Squaring the final vector gives

$$Q=H(2A+H)/[\sqrt{g²A²+H(2A+H)}+gA],\qquad b_f=gbA/(gA+Q).$$

The rationalized expression avoids subtracting nearly equal energies. For H>0 and b>0, 0<Q<H<gH. The loss of bulk kinetic energy H−Q funds part of the rest gain. Sending (H,0) after acceleration instead of Hu gives a squared rest energy larger than (A+H)² by 2AH(g−1). This failed comparison changes the impulse. Expansion at small b gives Q=H−AHb²/[2(A+H)]+O(b⁴), consistent with the classical kinetic energy drop at fixed momentum.

## F03 · E, a store inside the boundary

An isolated coasting box at rest converts B joules of stored energy to gas energy. For negligible partition changes ΔW=−B, ΔU_gas=B. Intermediary radiation is included. Thus ΔP_total=0 in every inertial frame, even when a thermometer warms. External rest absorption with the same gas gain and unchanged W adds B/c² to the mass. Cooling by internal transfer reverses the energy redistribution. Passive equilibration does not recharge a spent battery.

For a concrete cycle take a working gas with two comoving thermal reservoirs at T_h>T_c>0 and a work store. Use symmetric or balanced inputs, with supports included. In one cycle the gas returns to its initial state, receiving Q_h>0, rejecting Q_c>0 and delivering work W_out=Q_h−Q_c. Reservoirs and store change by (−Q_h,+Q_c,+W_out) in rest energy. Their sum and the total impulse vanish in the box frame and under any common boost. The whole apparatus returns to its initial state only if these changes are also undone.

## F04 · Entropy distinguishes histories

For ideal reservoirs and an entropy-free work store the full change is Q_c/T_c−Q_h/T_h≥0 in J/K by the second law. Equality gives reversible efficiency 1−T_c/T_h. A conducting bypass transferring Q_h directly gives zero work and strictly positive production. A fully restored isolated apparatus requires zero net production. Heat flow between equal temperatures has zero reservoir entropy change. A second witness uses equal constant heat capacities C at T±δ with 0<δ<T in an insulated rigid receiver. Equilibration to T conserves energy while entropy increases by C ln[T²/(T²−δ²)]. Fixed total mass therefore admits a changing entropy. These are thermodynamic inputs beyond clock counting.

## F05 · F, where the energy arrives

Use box coordinates (t₀,x₀), with a slab extending from −L to L and initially at rest. In a weak disturbance model a trigger at (0,a) can influence x₀ only after t₀≥|x₀−a|/c. A front with constant material speed 0<w≤c arrives at |x₀−a|/w. Both surfaces firing together give (L−|x₀|)/w. A central source gives |x₀|/w. A local source at a reaches the far edge after (L+|a|)/w. A transparent direct photon path reaches the causal bound, with absorption and scattering potentially delaying thermalization. No front travels across L instantaneously.

For example, near equilibrium put C_v ∂ₜ₀T=−∂ₓ₀j+S and τ_R ∂ₜ₀j+j=−κ∂ₓ₀T, with volumetric capacity C_v>0, conductivity κ>0, relaxation time τ_R>0, heating density rate S and heat flux j. Eliminating j gives τ_R C_v T_tt+C_v T_t=κT_xx+S+τ_R S_t. The source-free characteristics have w²=κ/(τ_R C_v), requiring τ_R≥κ/(C_v c²). Temperature gradients drive a delayed flux. This one-dimensional linear rest-medium example excludes flow backreaction. The Fourier limit τ_R→0 at fixed κ fails this causal bound.

With Δx₀=2L along the boost, Δt_lab=g(Δt₀+vΔx₀/c²). Simultaneous box triggers differ by 2gLv/c² in the lab. Simultaneous lab triggers require Δt₀=−2Lv/c², so identical inward fronts from the two faces arrive at the center separated by 2Lv/c² in box time. Their spacelike source separation permits prearranged triggers. Timelike propagation remains ordered. The bound fixes first possible contact, leaving relaxation rates and actual temperature profiles to transport data.
