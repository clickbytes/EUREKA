# Session 12 · Reciprocal energy responses

[Proof](../experiments/R157/proof.md) · [Review](../experiments/R157/REVIEW.md) · [Next five](../docs/NEXT-FIVE.md)

Exact reciprocity at fixed momentum and fixed velocity, on the homogeneous convex SEED branch, selects the root family. Removing homogeneity leaves an integration function in the velocity Legendre representation. One explicit countermodel has precisely the standard heating responses but rest inertia (U+J)/c². Center-of-energy transport excludes this example when its assumptions hold. The time-matters coupling supplies another independent test. Reciprocal responses allow both b=0 and b=1, with different incremental inertia.

~~~mermaid
graph TD
 SEED["SEED homogeneous energy"] --> R157A["Reciprocal response and residual integral"]
 STO["STO heating protocols"] --> R157A
 R157A --> R157B["Remove homogeneity"]
 R157B --> J["Independent inertia offset J"]
 Maxwell["Maxwell and material stress"] --> C["Center transport"]
 C --> J
 TM["time-matters generator"] --> B["Pure coupling degeneracy"]
 J --> M["Measure momentum and inertia"]
 B --> M
 M --> N["Reconstruct integration function"]
~~~

Five planned arms and two connected extensions. Analytical notes, pending physical realizability and external novelty assessment. This batch deliberately changes research priorities from small calibration improvements to the origin and observability of the energy law. The older board remains archived.
