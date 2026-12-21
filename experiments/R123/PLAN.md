# R123 · A finite phase code with a shared offset

21 Dec 2026, B04 coordinator. Candidate P076. Development sources 524b1b8 P053, P066, P073 and R120. Known development inputs include all prior two-candidate formulas. Pinned dependencies via docs/pins.json. No blind or empirical claim.

~~~mermaid
flowchart TD
 A[1 Finite candidate actions] --> B[2 Remove one shared offset]
 B --> C[3 Intersect circular arcs]
 C --> D[4 Compute worst pair loss]
 D --> E[5 Optimize a finite three-setting menu]
~~~

Within the conditional phase readout, test whether three settings distinguish three or more specified actions with candidate-independent visibility varying by setting. Units I in action, phase in radians, gains dimensionless, disk radius in visibility units. A common unknown rotation per candidate, independent closed complex disks per setting. No assumption that arbitrary action values are realized by the original emission schedule. No independent offset per setting. Do not equate spatial closure with coherence. Derive pair criterion for any finite list, exact worst absolute action error, and optimal design over a declared finite menu. Require a three-arc counterexample to pairwise tests if one exists. Compare zero visibility, equal visibility, touching, alias, two-setting P073, duplicate actions and invalid inputs. Use exact special angles or absolute tolerance 1e-10 away from equality with equality addressed analytically. Cross-check by independent geometric method on at least 3 templates and 4 gains. Negative outcomes admissible. Budget 15 minutes plus review. Run .venv/bin/python experiments/R123/check.py. Log plan commit, commands, dates, assumptions and failures. Stop with proof or obstruction and reproducible finite controls.
