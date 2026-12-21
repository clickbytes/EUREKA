# R80 · Compton count conventions and variable-mass histories

Frozen 2026-12-21. Direct comparison of STO E3/E5/E5b/E5c,
mass-confusion C-0002/C-0007 and time-matters cycle convention.
Parent 2234a5ba7867c30ae381edc9b4a6db5b8e405bf9.
All black-hole and cosmology formulas are conditional imported
semiclassical or background models; no new microscopic clock claim.

~~~mermaid
flowchart TD
    A["STO E3 and E5 Compton phase"] --> T1["T01 · phase vs cycles"]
    A --> T2["T02 · variable emission coefficient"]
    B["STO E5c entropy"] --> T4["T04 · entropy cutoff and count"]
    T2 --> T4
    C["mass-confusion C-0007 CMB crossing"] --> T3["T03 · crossing with bounded absorption"]
    D["mass-confusion C-0002 Hubble mass count"] --> T5["T05 · integrated Hubble-volume record"]
    T1 --> T5
~~~

| Target | Direct transformation | Completion |
|---|---|---|
| T01 | STO E3/E5 phase Phi=∫Mc²dt/ħ vs Compton cycle period h/(Mc²) | Derive the exact factor 2pi, E5 lifetime and cycle/phase formula; document any source terminology discrepancy with units. |
| T02 | E5b loss dM/dt=−g(M) ħc⁴/(G²M²) and finite mass cutoff | Derive exact lifetime and phase integrals, bounds for positive bounded g, countermodel to universal fourth-power scaling when g depends on M, compare source limitation. |
| T03 | C-0007 exponential CMB cooling with Hawking temperature ∝1/M | Reproduce fixed-mass crossing times using pinned constants. In a declared simple net blackbody absorption model dM/dt=-K/M²+B M² T_CMB⁴ with balance coefficient chosen consistently, derive conditional upper bound on mass growth and crossing-time shift or precise obstruction. |
| T04 | E5c S/k_B=4pi(M/m_Pl)² | Transform finite-cutoff lifetime and phase/cycles to entropy endpoints, compare general g interval and unit convention; distinguish radians from cycles. |
| T05 | C-0002 current Hubble volume mass times age vs historical integrated Hubble-volume mass in dust+Lambda FLRW | Derive exact time integral using Hdot=−(3/2)Omega_m H² and M_H=c³ Omega_m/(2GH); compare snapshot count and integrated count with source historical parameters. Clarify variable system boundary and model epochs. |

Use positive M, physical constants in SI, Schwarzschild semiclassical
law where explicitly assumed, constant g for E5; mass cutoff M_f>=0
with M_f>0 when avoiding unknown endpoint physics. Count cycles using
h=2pi ħ, angular phase in radians. No assertion a black hole is an
actual operational Compton clock. T03 de Sitter approximation H_L
constant, cooling T0 exp(-H_L t). Classical effective blackbody
net transfer is a conditional additional toy assumption, no greybody
or environment fit. Bound only under declared positive coefficients
and small absorption parameter (if condition fails, state obstruction).
T05 flat dust+Lambda model starting at a->0, no radiation, current
H0 and Omega_m from pinned source, variable Hubble-radius region,
not an isolated material worldline. Use exact background identities
and explicitly distinguish phase/cycles.
One proof or explicit obstruction and independent exact or 50-digit
numerical check per target, normalized tolerance 1e-8. Include
cutoff, constant and variable g, balance sign, units and scale changes.
Three Luna high agents, distinct evidence files. Source terminology
correction recorded in EUREKA only. No present-day astronomical fits.

Pinned STO 27f8d868ed16cc121bd908dd641cb5859611d6a4
proofs/correspondence.py E3,E5,E5b,E5c and docs/correspondence.md;
objectivity fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d trace proposal;
time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 D3-001;
mass-confusion 81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f
claims/C-0002.md, C-0007.md, analysis/scales.py.
