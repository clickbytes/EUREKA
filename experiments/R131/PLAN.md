# A05 · R131 · Remove mass and momentum calibration from a finite transfer

Coordinator, 21 December 2026 UTC. Candidate P084. Inputs at b74aa41 P070/F01–05, P044/F01, P061/F02, P001, mass-confusion C-0001 and SEED dispersion control at docs/pins.json. All root models and proposed calibration arrangements are development inputs. No historical or experimental claim.

~~~mermaid
flowchart TD
 A[1 Remove the state energy offset] --> B[2 Linearize the squared dispersion]
 B --> C[3 Eliminate the momentum gain and inertias]
 C --> D[4 Exhibit the ambiguous two-reading family]
 D --> E[5 Derive a mass-free transfer diagnostic]
~~~

In one fixed lab for two internally stable states use H_j=U_j-M_j+sqrt(M_j²+q²), M_j=m_j c²>0 an inertia energy in J, q=pc=s x with x a dimensionless setting, unknown s>0 in J shared across states. The kinetic gap K_j=H_j(q)-H_j(0) uses a common energy calibration with a separately measured Q=U_2-U_1>0. Test identification of lambda=(M_2-M_1)/Q, including sign, from paired K values at one setting, then one extra reading of state 1 at a distinct magnitude. Require a necessary and sufficient image test including all singular or boundary cases, an explicit indistinguishable family and a second derivation or exact symbolic check. Study common rescaling, distinct state gains, reversal, and a fourth reading as a falsifier. Compare the lambda=1 rule with a general affine transfer. Avoid imposing U=M, inferring coupling from a speed limit, treating the common momentum calibration as universal, or counting the rest reference as free data. No simulations, exact algebra and rational cases only. Command .venv/bin/python experiments/R131/check.py. Budget 12 min plus review. Stop with proof or obstruction and an analytical diagnostic with scope. Record commit, controls, failures, sources and timings.
