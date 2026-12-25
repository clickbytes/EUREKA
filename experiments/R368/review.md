# R368 · Independent calibration challenge

2026-12-25 UTC, 02:39. Reviewed [plan](PLAN.md), [notes](NOTES.md) and [controls](check.py) for a continuous strictly increasing traversal, positive duration on each nonempty gap, and additive concatenation. Absolute laboratory elapsed time is outside the observation map.

The interior order-only witness uses two separate automorphisms. On [1/4,3/4], fix the exterior endpoints 0,1 and map the interior pair to (1/4,1/2) or (1/2,3/4), interpolating linearly on the three subintervals. Each map has positive slopes. Equality of both half readings to the original gives a contradiction for any strictly positive additive assignment. An invariant rule only up to a common scale gives the same contradiction when the finite positive total is used for normalization.

The transported density example uses f′(1/2)=1, even though its accumulated fraction at half travel is 3/8. This checks that local slope equality can coexist with different cumulative counts when one installs a new uniform encoder in the changed coordinate. As an independent finite control choose marks 0, 1/2, 1. The perturbation x²(x−1/2)²(x−1)² has value 9/4096 at 1/4. Its derivative has magnitude at most 6 on [0,1] by termwise bounds. Multiplication by 1/12 keeps the perturbed slope positive and preserves all marked slopes and values.

[STO's changes of description](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) preserve the relations of the records. Physically changing an encoder alters those relations. The [stronger structure rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule) and O2 do not enter this order-only argument. A chosen uniform pitch or a dynamical speed law adds information.
