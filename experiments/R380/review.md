# R380 · Independent review and a full-rank ambiguity

E-335 · 2026-12-25 UTC. The R369 worker read [the plan](PLAN.md) and [the note](NOTES.md) and reran `.venv/bin/python -B experiments/R380/check.py` at 02:45:07. Passed. A first review witness failed at 02:45:16. At 02:45:23 exact factorization and rational evaluations supplied the following repair.

**A full-rank four-probe control.** Take rest and +x,+y,+z probes at speed 3c/5 with a=1/2. Their rows are independent by subtracting 5/4 times the rest row. The first proposed counterexample paired n at rest with the ray (3,1,1,1)/√6. It fails because only the second state gives four equal projections. The rest state produces a moving-to-stationary ratio of 59/50.

Consider instead n(x)=(1,x,x,x)/√(1−3x²). The common moving-to-stationary reading ratio is

    q(x) = [3−16(1−3x²)/(5−3x)²]/(2+3x²).

At x=0 the result is 59/50. At −1/2 and −1/4 the differences from 59/50 are −11481/92950 and 309/26450 respectively. Continuity supplies another exact root between those two points. Equivalently take a root of 531x³−1770x²+579x+320=0 in that interval. Both rays are timelike and give the same four readings after choosing gain 1 at rest and 2/(2+3x²) for the rival ray. This example removes the linear-span loophole. It verifies one design. The general exclusion still needs F03's topological argument.

**Proof check.** Quotienting positive data by one common gain is reversible up to that gain. With four settings every signed ratio deviation tends uniformly to zero at infinity. A nonzero deviation after a possible sign flip attains a positive maximum at finite p, incompatible with the open image required by invariance of domain. For F04 the transformation to t gives a convex sum on an interval connected to zero as all denominators are affine and positive at both ends. Two positive crossings above the value at zero would contradict convexity. At most one root survives and the timelike norm test remains essential.

**Verdict.** Conditional pass for fixed designs on the unrestricted future shell. The statement in F05 about four distinct 3D directions at one speed relies on F03 for its general failure. Equal speeds alone do not exhibit two fitting rays. The explicit coplanar example there and full-rank example here give actual competing states. No equation correction required.
