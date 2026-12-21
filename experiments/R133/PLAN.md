# A07 · R133 · Electromagnetic inertia and the missing wall

21 Dec 2026 UTC. Candidate P086. Known inputs P036, P070, R127, objectivity docs/physical-sector-separation.md, SEED dispersion control at docs/pins.json. One stationary localized field subsystem with zero rest energy flux, integrated stress, chosen lab slice. Compare electromagnetic field alone with closed stationary device including walls and supports. All energies in J and momenta times c in J. Assume a Lorentz tensor transformation explicitly, uniform boost, flat spacetime. No inference of dynamics from the free Hamiltonian or separate physical sectors from bookkeeping.

~~~mermaid
flowchart LR
 A[1 Boost a stress tensor] --> B[2 Include slice volume]
 B --> C[3 Resolve longitudinal inertia]
 C --> D[4 Add closing stresses]
 D --> E[5 Identify which momentum observations suffice]
~~~

Test isotropic radiation and anisotropic field stress including sign and zero velocity. Ask whether a finite set of directional momenta can detect a nonzero integrated stress even if axial checks pass. Prove minimal scope with explicit symmetric counterexample or limitation. State the conservation, compactness and simultaneity assumptions for a vanishing integrated total stress. Exact identities only. Command .venv/bin/python experiments/R133/check.py. Budget ten minutes plus review. Log plan commit, sources, corrections and limitations. No simulations, observations or priority claims.
