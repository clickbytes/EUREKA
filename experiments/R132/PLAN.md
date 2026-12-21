# A06 · R132 · Where a pressure profile stops fixing mass

21 Dec 2026 UTC. Candidate P085. Coordinator and reviewer. At b74aa41 inspect P025, P027 and the pinned SIRA static mass inverse, MATTER I-0005 (context only). Known development inputs. Compare isotropic Newtonian static self-gravity on an observed spherical shell a<=r<=b, a>0, with known inner enclosed mass or unknown nonnegative core. SI, G fixed, differentiable decreasing pressure, continuous nonnegative density, no rotation or external body force. Do not extrapolate to the centre, assume an equation of state or use the relativistic correction silently.

~~~mermaid
flowchart LR
 A[1 Hydrostatic equations] --> B[2 Eliminate density]
 B --> C[3 Retain unknown integration constant]
 C --> D[4 Compare equal pressure shells]
 D --> E[5 Identify minimal additional measurement]
~~~

Seek exact image, sharp mass and density ranges, core-mass degeneracy and possible repair by one local reading. Treat inner zero, flat gradient, boundary singularity and physical core realizability carefully. Include explicit positive counterexamples, limit and units. Symbolic and rational checks only, no simulation or fitting. Command .venv/bin/python experiments/R132/check.py. Budget ten minutes plus review. Stop with proof or precise negative result. Log plan commit, source pins, corrections and limits.
