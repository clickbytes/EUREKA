# R70 · Objectivity, gravitational lapse and matter records

Frozen 2026-12-21, following R69 direct cross-project derivations.
Parent ee88ef58f10158777a5cef864ecf7eb1f474c8b5.
Use source formulas as conditional inputs; investigate discrepancies
in assumptions, domains, signs and observational interpretations.

~~~mermaid
flowchart TD
    A["STO E9 · d ln N = -dP/(eps+P)"] --> T1["T01 · lapse bounds from uncertain density"]
    A --> T2["T02 · hot matter and chemical potential"]
    B["STO E9b · mu N constant"] --> T2
    C["STO E10 · trace vs Tolman mass"] --> T3["T03 · exact uniform-star trace and sign"]
    D["time-matters D3-001 · conformal cycle invariance"] --> T4["T04 · clock ratios and nonuniversal scaling"]
    A --> T4
    E["SIRA pressure-based mass formula"] --> T5["T05 · relativistic correction to pressure inversion"]
    A --> T5
    F["R68/T04 · interval enclosure"] --> T1
~~~

| Target | Direct transformation | Required outcome |
|---|---|---|
| T01 | E9 lapse integral from pressure-ordered matter data, pressure endpoints exact and layer-wise bounded energy density | Sharp interval on log lapse and ratio in stated record class; identify what changes if only normalized pressure or local ratio is known. |
| T02 | E9b cold matter, finite-temperature Gibbs-Duhem and Tolman thermal equilibrium | Derive the condition under which mu N remains constant, compare with source cold-only scope and identify missing equilibrium assumptions. |
| T03 | E10 Tolman and trace difference, E9 exact incompressible Schwarzschild interior | Compute exact global trace/Mc² versus compactness, verify weak-field limit, sign and domain including dominant energy bound. Distinguish trace estimator from individual clock. |
| T04 | time-matters D3-001 and STO E2/E8 static conformal scale | Derive cycle-count and redshift transformation for universally and nonuniversally scaled clock frequency, show explicit measurable discrepancy with same optical geometry. |
| T05 | SIRA Newtonian pressure mass inversion and STO E9 TOV identities | Transform TOV to a corrected pressure integral for m²; prove direction of Newtonian bias for positive pressure and a conditional enclosure with given compactness and pressure bounds. |

Premises: static spherical isotropic perfect fluid in GR correspondence
sector, regular centre, no horizon, pressure and energy density in Pa
with eps>0 where matter considered, G,c physical constants. For T01
monotone pressure with exact pressure endpoints and layer-wise known
positive eps intervals, record class regards eps(P) as arbitrary
measurable profile within each interval. Global self-consistency with
TOV would need further checks. T02 single species, local equilibrium,
number and entropy densities, thermodynamic differentiability;
chemical equilibration and Tolman law are premises to examine.
T03 ideal constant energy-density exact interior, compactness
0<u=2GM/(Rc²)<8/9, DEC subset evaluated separately.
T04 universal frequency scaling under conformal transformation as
in D3-001, and explicitly conditional species exponents for alternate
calibration, no claim of empirical violation. T05 positive pressure,
nonnegative mass, TOV and density identity, regular centre,
monotone P; exclude vanishing eps where quotient used.

One proof and one independent symbolic or 50-digit numerical control
per target; normalized absolute tolerance 1e-8, test limiting cases,
incompatible inputs and units. Document external literature query
and relevant source passage. Three Luna high agents, isolated evidence
files. Coordinator integrates results and checks source provenance.
No empirical fit or novelty claim.

Pinned sources: SPECIAL-THEORY-OF-OBJECTIVITY
27f8d868ed16cc121bd908dd641cb5859611d6a4
(proofs/correspondence.py E9/E9b/E10/E2/E8, docs/correspondence.md);
time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1
(proofs/D3-001.md); SIRA c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f
(README.md, research/notes/A94-readers.md, models.py);
MATTER bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323 measurement context.
