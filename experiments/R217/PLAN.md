# R217 · Can composition-dependent tidal response reveal the spatial variation of STO's two scales?

Proposed on 2026-12-24. Base 987dd05b4b823e9975eeaefc20c3f0b4e9d692c8. STO source 27f8d868ed16cc121bd908dd641cb5859611d6a4, docs/theory.md S1–S3, E2 and proofs/scale.py. EUREKA P031/F01–F02, R175–R177. Prior results, questions and examples visible. R216 remains queued. Reserve P106 if reviewed.

## Question and premises

Under the stipulated two-scale positive mass law m_i=a_i Lambda+b_i v, with fixed nonnegative dimensionless rows, positive smooth mass scales in kg (equivalently energies divided by c²), let delta=ln(v/Lambda). Probe motion uses the positive timelike mass action -c² integral m_i dτ, with metric signature (-,+,+,+), passive noninteracting test probes and prescribed fields. Work locally in one orthonormal laboratory at an event; static flat laboratory for the spatial measurement interpretation, and a covariant projected comparison at common four-velocity for the curved extension. Compare releases at rest at neighboring points, not later relative motion of the freely moving probes. Derivatives have inverse-length units. Use no field equation, experimental calibration assumption or timing law beyond explicit mass-proportional rates if used.

Five targets:
- F01. Differentiate S2 twice, including the derivative of the composition fraction. Establish Hessian and sign, equal composition and constant ratio branches.
- F02. Relate spatial Hessian to the differential acceleration gradient in the static flat frame. Examine the curved local extension with a common velocity extension, and distinguish acceleration gradients from full worldline deviation. Establish which geometric contribution cancels.
- F03. Use three distinct known fractions at the same event to solve for Hessian delta and grad delta outer product from two composition contrasts. State rank, sign, compatibility with first-order gradients and degeneracy. Construct an exact nonzero witness.
- F04. Derive a mass-proportional clock ratio curvature test and a finite-point reconstruction under calibrated response coefficients. Check time dependence, unknown constant gains and inability to infer the absolute common scale.
- F05. Remove composition calibration: assess whether second-order force/clock comparisons identify delta uniquely. Find exact reparameterization preserving all positive masses or a proof of identifiability. State allowed nonnegative-coefficient branch and what calibration breaks it.

40-minute research budget. Use exact symbolic identities, rational examples, counterexamples and independent review. Document failed attempts, signs, dimensions, limits, scientific status. No simulations or new empirical claims. Check source ancestry before promoting any result. Reproduce with experiments/R217/check.py, B02 and tools/check.py --analytical --pins. Publish surviving results and next plan.
