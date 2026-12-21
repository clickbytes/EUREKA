# A01 · R127 · Which measurements fix an absolute mass-energy relation?

21 December 2026 UTC. Coordinator and independent reviewers. Candidate P080. Known inputs at b74aa41 P001/F06–F09, R01, P016, P070, B05, pinned SEED and SEED-G via docs/pins.json. Historical comparison to September 1905 in the cited English translation, distinguished from modern reconstruction. Development questions and examples only.

~~~mermaid
flowchart TD
 A[1 Two light pulses and kinetic coefficient] --> B[2 Graph of rest-state transitions]
 B --> C[3 Composite reactions and residual offsets]
 C --> D[4 Absolute anchors or hidden conserved charges]
 D --> E[5 Compare invariant four-momentum and offset Hamiltonians]
~~~

In one fixed lab use rest-state energies U in J, inertial coefficients m in kg, calibrated c in m/s. Test whether a connected network of recoil-free transition differences fixes absolute U. Add finite signed reaction rows only with independently justified energy and mass accounting. Determine rank, consistency, local identifiability and minimum independent external anchors. Construct positive states sharing all stipulated observations, test disconnection, a cycle, a many-to-one balance, conserved composition, one false row and a zero-momentum control. Check a continuous Hamiltonian family for consistency with the two kinetic balances without assuming an absolute four-vector in that arm. Treat boosts, recoil, photons and interaction boundaries explicitly. No use of U=mc² in the difference arm, no inferred dynamics from a free model, no simulation or fitting. Exact symbolic and integer identities. Independent historical and algebraic review. Command .venv/bin/python experiments/R127/check.py. Budget 12 min plus review. Stop with theorem or explicit gap and report failures, source scope, plan commit and all checks.
