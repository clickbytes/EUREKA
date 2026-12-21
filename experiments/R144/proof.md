# Pressure, Maxwell flux and boundary inertia

## Local comparison and sign

Fixed inertial SI volume, outward normal n, smooth microscopic vacuum fields with charge density ρ_e and current J. Write ε=ε₀, μ=μ₀. Maxwell gives div E=ρ_e/ε, div B=0, curl E=−∂t B, curl B=μ(J+ε∂t E). In source-free vacuum taking a second curl gives ΔE=με∂tt E. Identifying that wave speed with the invariant boost speed is a physical premise, c²=1/(με).

Dot Ampère with E/μ and Faraday with B/μ. Subtract the curl products using div(E×B)=B·curl E−E·curl B to obtain

$$u=(εE^2+B^2/μ)/2,\quad S=E×B/μ,\quad ∂_t u+∇·S=-J·E.$$

Here u is J/m³, S W/m². Momentum density g=ε E×B=S/c² in kg/(m² s) uses the same Maxwell product, and the divergence-free total symmetric relativistic tensor uses x⁰=ct, T⁰ⁱ=S_i/c=cg_i. Define outward momentum flux Π=Tⁱʲ=uI−εEEᵀ−BBᵀ/μ (Pa), the negative of tensile Maxwell stress. Product differentiation gives
$$∂_t g=(∇×B)×B/μ−J×B−εE×(∇×E).$$
For each vector A, div(AAᵀ−|A|²I/2)=A div A+(curl A)×A. Thus with f=ρ_e E+J×B,
$$∂_t g+∇·Π=−f.$$
Integrated field energy changes at −∮S·n−∫J·E and field momentum at −∮Πn−∫f. Matter receives the opposite local sources. The field alone is generally open.

## Moment and boost

Let Σ_ij=∫Π_ij. Multiplying component i by x_j and integrating by parts gives
$$Σ_{ij}=d_t∫x_jg_i+∮x_j(Πn)_i+∫x_jf_i.$$
For a complete isolated system the force term cancels, including walls. The trace with moving origin X adds −V·P to the derivative of ∫(x−X)·g. This reproduces the moving-calorimeter.md virial equation under zero weighted flux. In the rest frame a stationary total with vanishing weighted boundary term has Σ=0. Time averaging can replace stationarity only for bounded moments and appropriate boundary averages.

For stationary distributions with zero rest energy current, an active boost along n has T'⁰⁰=γ²(u+β²Π_nn), T'⁰ⁿ=γ²β(u+Π_nn), T'⁰⊥=γβΠ_n⊥. Contracted lab volume dV/γ gives
$$E'=γ(W+β²Σ_{nn}),\quad cP'_∥=γβ(W+Σ_{nn}),\quad cP'_⊥=β(Σn−Σ_{nn}n),$$
where W=∫u and β=v/c. Thus the longitudinal low-speed coefficient P′∥/v tends to (W+Σ_nn)/c² by two boost conversions, reducing to W_total/c² only for closure in every direction. A single travelling wave has rest current and requires extra terms.

For stationary isotropic radiation (ensemble mean), tr Π=u implies Σ=WI/3. The pressure on the walls supplies the boundary moment, yielding 4W/(3c²) for the radiation coefficient. Including balancing walls cancels WI/3 but adds their energy. A static electric field along (1,1,0)/√2 instead gives Σ/W with diagonal (0,0,1) and xy=yx=−1. Reversing the relative sign of the field components reverses transverse momentum for an x boost while preserving all diagonal pressures and trace. Scalar pressure loses shear.

## What SIRA can supply

SIRA README.md line 70 gives P′=−Gmm′/(4πr⁴) for Newtonian spherical matter only. On a shell it fixes m²−m_a²=(8π/G)∫r⁴(−P′)dr in kg² with an undetermined core. Multiplication by r³ and integration independently gives the pressure contribution to an isotropic stress moment
$$3∫P\,dV=4π[r³P]_a^b+G∫_a^b mm′/r\,dr.$$
The last term is the moment of inward gravity with the opposite sign in the force-on-matter convention (f above is force delivered by the sector). A constant pressure shift leaves the mass increment unchanged but shifts each diagonal moment by volume times that pressure. Consequently even an exact mass increment does not fix a boost correction. A known absolute P fixes the matter pressure moment, not the gravitational or supporting sectors. In weak gravity and slow matter this is a leading mechanical comparison only. SIRA excludes radiation pressure and magnetic support. Its separate energy-density conversion m′=4πr²ε_energy/c² presupposes a mass-energy model. No c² arises in Newtonian hydrostatics itself. Applying a flat closed-system boost to a self-gravitating shell would need a consistent gravitational and boundary model. No such inference is made here.
