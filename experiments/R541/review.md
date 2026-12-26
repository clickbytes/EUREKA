# Independent review · R541

## Mandatory

No mathematical correction found in the AL1–AL5 threshold under the stated nondegenerate regime. The residual map annihilates the three-dimensional alternative space and sends the true cosine/sine coefficients to `D(X,Y)`, with `D=2(c-d)diag(c-1,s)`. It is invertible exactly when `c≠d`, `c≠1`, and `s≠0`, as required by the plan's `|c|,|d|<1`, `c≠d` assumptions.

The factor of two in `ε*=V/(2ρ)` is correct for **two** hypotheses with independent per-reading closed error cubes of radius `ε`: their difference ranges over `2ε[-1,1]^5`. Since the transformed cube is convex, symmetric, and contains zero, its farthest inverse-image radius `ρ` gives the sharp all-phase condition; at equality a radius-`V` point on a segment from zero to a farthest point yields intersecting error sets. This is different from testing one fixed noiseless true record against only one noisy alternative.

I independently checked the positive-cosine minimax factor. For `0≤c,d<1`, `|s|=sqrt(1-c²)≥1-c`, so the even inverse multiplier dominates. For any error vector in the unit cube, write paired half-sums/differences; the outer pair contributes at most `1` to `|E|+|O|`, the inner pair at most `2(1+d)`, and the center at most `1+2d`. Thus `|E|+|O|≤4(1+d)` and `ρ≤2(1+d)/(|c-d|(1-c))`. The corner `(1,−1,1,−1,1)` gives `E=4(1+d), O=0`, attaining equality. Substitution yields exactly the boxed threshold. The proof is scoped to the paragraph's `0≤c,d<1`; the separate negative-cosine control does not establish that same closed form for all signs.

Units and scale are consistent: `V`, `ε`, `c`, `d`, and the threshold are dimensionless; `N=2ω²U` has yr⁻² units and the ten-year table uses `ω` in yr⁻¹. The small-spacing ratio and `T⁴` point-reading scaling follow from `1-c≈2ω²T²` and `|c-d|/(1+d)≈|ω²−ν²|T²`. Gate-zero, cadence-zero, constant/alternating reduced competitors, and equal-cosine aliases are correctly kept outside the invertible formula and referred to range/subspace tests.

## Optional

- Keep `0≤c,d<1` visibly attached to the boxed simplified formula; AL3's exact `V/(2ρ)` result is the general statement, while AL4's closed form is restricted.
- The 32-corner checker plus convexity in `d` verifies the relevant positive-domain cube maximum; it does not by itself prove the whole general minimax argument, which is supplied in the notes. The numerical output is conditional on the illustrative R511 normalization and does not provide achievable clock precision.
- The alternative is a full 3D affine harmonic subspace only when its gate transfer is nonzero and its amplitude is freely adjustable. The notes state both conditions; retain them when quoting the threshold.
