# R528 independent review

2026-12-26. Reviewed `NOTES.md` against the cited local source copies under `/tmp/eureka-r528/` and compared its statements with [R526](../R526/NOTES.md). No source repository was edited and no mathematical check was required for this literature comparison.

## Verdict

The main scope distinctions hold. R526 proves a global Euclidean classification from the exact squared-gradient identity under a global $C^2$ premise. The cited works are related geometry, but none of the cited statements by itself is the same theorem with the same hypotheses. R528 appropriately leaves priority and physical validation unresolved.

## Source checks

- **Wang (1987), p. 640.** The OCR states Theorem A for a connected, complete, smooth Riemannian manifold and a smooth transnormal function, and Theorem B says transnormal functions on $S^n$ and $E^n$ are isoparametric. The note correctly reports the tube/focal-set setting and says it checked the theorem statement, not the proof of B (which Wang locates in Part II). This is a broader smooth geometric framework, not the $C^2$ Euclidean classification proved in R526.
- **Caffarelli–Crandall, Lemma 2.2 / Eq. 2.18.** The local ray identity assumes a differentiable solution of $|Dv|=1$ on an open set and that the entire characteristic segment under consideration stays in that set. Applying it to $r=2\sqrt{au+b}/|a|$ is valid only on the open positive region and only until the ray reaches its zero set. The global Theorem 4.9 also assumes the paper's norm conditions (4.27)–(4.28) and a closed exceptional set $S$ of zero one-dimensional Hausdorff measure; the Euclidean norm satisfies its norm conditions. The source's stated affine-or-single-cone consequence is for $n\ge2$ under those almost-global hypotheses. R528's warning that a positive-dimensional affine zero set is excluded is correct.
- **Brustad, pp. 321–323.** The theorem around Eq. (1.2) is for an open connected $\Omega\subseteq\mathbb R^n$, $n\ge2$, $u\in C^2(\Omega)$, and both $|\nabla u|=f(u)$ with $f>0$ and $\Delta u=g(u)$. The text explicitly says this excludes examples such as $u(x)=|x|^2$ on a domain containing the origin. The local crop of printed p. 322 confirms that exclusion. R528 is right that this is a regular-level result with an extra Laplacian premise, not a direct proof of R526's global equation.

## Correspondence with R526

For $a\ne0$, R526 normalizes $w=4(au+b)/a^2\ge0$, obtains $|\nabla\sqrt w|=1$ off $Z=\{w=0\}$, then proves globally that $Z$ is nonempty, closed, convex, and affine. Thus $w$ is squared distance to an affine subspace and $u=(a/4)|P(x-p)|^2-b/a$. The zero set belongs to the domain and satisfies the original squared-gradient identity; it is only the transformed eikonal equation that excludes it. R528's phrase “missing level” is understandable, but could say “singular level of the distance transform” to avoid suggesting that R526 deletes points from its original domain.

The comparison to Caffarelli–Crandall is exact at rank $n$, where $Z$ is a point and the transformed distance is a cone. If $0<\operatorname{rank}P<n$, $Z$ has positive dimension and does not have zero $\mathcal H^1$ measure, so Theorem 4.9 does not cover that branch. For rank zero the solution is constant and the unit-eikonal transform is not applicable. Wang's regular-level tube/isoparametric picture is compatible with the parallel hyperplanes, spheres, and generalized cylinders in R526 after smoothing/regularity is in place. Brustad can be applied to each connected regular component *after* the R526 conclusion supplies $\Delta u=ak/2$; using that Laplacian as an unproved premise would be circular.

The annulus example in R525 removes global completeness, and the half-space example in R526 removes continuous second derivatives. Neither is a counterexample to R526's stated theorem.

## Suggested precision edits

No mandatory correction. For exact theorem scope, change “zero length” in the Caffarelli–Crandall row to “zero one-dimensional Hausdorff measure, \(\mathcal H^1(S)=0\), with \(S\) closed and \(n\ge2\),” and identify the affine zero set as the singular set of \(\sqrt w\), not a removed level of \(u\). These clarifications make the coverage boundary for the lower-rank projection cases explicit.
