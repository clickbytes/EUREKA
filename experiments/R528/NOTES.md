# R528 · Prior geometry of the global law

E-485 · 2026-12-26 · [plan](PLAN.md) · [versions and reproduction](RUN-001.md) · [review](review.md)

**Treat [R526](../R526/NOTES.md) as a derivation in a known geometric setting.** The source comparison supports neither a mathematical priority claim nor an experimental breakthrough. It explains why global regularity and a singular level matter to the proposed clock interpretation.

## Z1 · Which equation?

For a nonconstant smooth function the relation $|\nabla u|^2=a u+b$ is a special transnormal equation. Away from the zeros of $au+b$, the transformation $r=2\sqrt{au+b}/|a|$ gives the eikonal equation $|\nabla r|=1$ when a is nonzero. Even for a smooth u, r can fail to be differentiable at its zero set. The zero-slope branch with positive b directly rescales to the eikonal equation without that singularity. Inputs are [R525](../R525/NOTES.md) at EUREKA 7a23386 and the R526 plan at 272770d.

## Z2–Z3 · Prior results and their assumptions

| Source and location | What applies | What still requires care |
|---|---|---|
| Q.-M. Wang, [Isoparametric functions on Riemannian manifolds I, p. 640](https://gdz.sub.uni-goettingen.de/fulltext/PPN235181684_0277/00000646?_format=xml), Definition 1 and Theorems A–B, [journal record](https://doi.org/10.1007/BF01457863) | The paper places smooth transnormal functions on complete manifolds in the geometry of tubes and focal sets. Theorem B states the Euclidean connection to isoparametric functions. | The text assumes smoothness and treats the extrema as focal sets. It announces the proof of B for another part. We checked the statement here, not that proof. R526 assumes only two continuous derivatives. |
| L. A. Caffarelli and M. G. Crandall, [Distance functions and almost global solutions of eikonal equations](https://web.math.ucsb.edu/~crandall/papers/deik.pdf#page=5), Lemma 2.2, Eq. 2.18 and Theorem 4.9 | The local straight-ray identity applies on the open positive region in the Euclidean case. The global nonsingular case is closely related to the affine branch. | The global distance result cited there requires a closed exceptional set of zero one-dimensional Hausdorff measure and norm assumptions (the affine-or-cone conclusion uses dimension at least two). A positive-dimensional affine zero set generally fails that size restriction. |
| K. K. Brustad, [Segre’s theorem, pp. 321–323](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806251631014547457-1806251631014547457-8ad2558a538aefcfe9ba3855a47e6bb3.pdf#page=2), theorem around Eq. 1.2 | Classifies the regular Euclidean problem with gradient magnitude and Laplacian prescribed by the function. Projection geometry appears explicitly. | The theorem takes a positive gradient magnitude, an additional Laplacian equation and dimension at least two. The singular level is explicitly excluded from this formulation. |

## Z4 · Comparison with the derived family

For $u=(a/4)|P(x-p)|^2-b/a$ with orthogonal P of rank k, the Hessian is $(a/2)P$. The Laplacian is constant $ak/2$. The regular levels are parallel hyperplanes in the rank-one case (two components for a fixed positive distance), spheres at full rank, or products of spheres with the null directions. For positive rank the affine zero set is singular for the distance transform. The original coupling is smooth there. This is compatible with the geometric literature. Using the Laplacian formula as an initial premise would make the comparison circular. R526 instead derives it after showing that the convex zero set has no boundary relative to its affine hull.

The [annulus](../R525/NOTES.md) drops completeness. The half-space example drops continuous second derivatives. Neither contradicts the global argument.

## Z5 · Scope of the search

Three source texts were inspected for these specific claims. The search did not exhaust the geometry literature or establish precedence for the exact regularity statement. The physical transformation from a calibrated clock and two signed source responses remains conditional on independently justified composition, common range, synchronization and an exact law on field space. No source establishes those premises for STO.
