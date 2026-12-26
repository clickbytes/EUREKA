# Independent review · R552

**Scope.** Reviewed execution against the plan frozen at `fe588473b2f971c7ce58a85d24097c40fbf66efc`, independently checked the cone and singular-alias reasoning, and replayed `.venv/bin/python -B experiments/R552/check.py`. All five controls passed. No study files were changed.

## Findings

1. **Zero elimination and errors.** `D1=0` removes an exactly common additive offset. With a joint error model `e=c1+Bq`, the remaining condition is `DY−DBq=DC₊(u²,uv,v²)ᵀ` for one allowed `q,u,v`. This preserves residual correlations; independent marginal intervals would not in general be equivalent. The displayed contrast determinant 2 is correct for the particular control matrix.

2. **Single-field cone.** The division-free characterization is correct: `X,W≥0` and `XW=Z²` are necessary and sufficient for `(X,Z,W)=(u²,uv,v²)`. If `X>0`, choose `u=√X`, `v=Z/u`; if `X=0`, the determinant forces `Z=0`, and `u=0,v=√W` covers the second axis, including the origin. No zero-amplitude division is needed.

3. **Rank-deficient matching is a feasibility question, not an automatic consequence of rank loss.** For a fixed response matrix `C`, a two-mode lift `θ₂=(y₂,X₂,Z₂,W₂)` has a single-field-plus-free-zero alias exactly when there is a null displacement `n∈ker(C)` such that `θ₂+n=(y₁,X₁,Z₁,W₁)` lies on the single-field cone in its last three coordinates (the first coordinate remains free). Rank deficiency supplies possible displacements; it does not ensure their intersection with that cone. Conversely, rank deficiency alone does not exclude single fields either. The notes’ feasible-set formulation is the right general test.

4. **AW4 is algebraically correct but not a physical gate witness.** The matrix rows `(1,t,0,t)` have rank two, annihilate `(0,1,0,−1)`, and map `(0,1,0,1)` and `(0,2,0,0)` to `(0,2,4,6)`. The first coefficient triple has determinant 1; the second has determinant zero. However, the supplied physical row form is `(1,F,2G,J)` with `[[F,G],[G,J]]=∫w(f,g)(f,g)ᵀ`, so every row must be a realizable positive-semidefinite moment matrix of the prescribed oscillator functions. The abstract rows have not been shown to satisfy this stronger constraint. In particular, AW4 cannot support a claim about a physically realizable singular gate design. The notes already disclose this limitation; retain it prominently.

5. **Finite gates, static case, and omissions.** Nonnegative normalized gates make each moment matrix positive semidefinite; shared frequency and common field coefficients are required across rows. The static rank-one response is correctly described as having no contrast information. Three readings leave at most two contrasts after an unknown constant. A continuum claim needs the stated admissible gate family, error geometry and uniform separation. R545’s inverse certificate cannot be carried across singularity. No dimensional inconsistency was found: the notes specify `w` as inverse time for integration in physical time, while `F,G,J` and coefficients are dimensionless.

## Required changes

No correction is required to the narrow abstract-algebra claims because the execution explicitly labels AW4 abstract and leaves physical realizability unresolved. Mandatory before any stronger physical conclusion: either construct allowed nonnegative finite gates and one shared frequency realizing the needed response rows, or replace AW4 with a realizable witness; otherwise keep the physical singular-gate question unresolved. Do not infer that every rank-deficient two-mode lift can be matched by a single field plus a free zero. That universal statement is false as a linear-algebra inference; it requires the nullspace/cone intersection proof above for each specified physical response matrix.

**Review disposition:** algebraic controls pass; the principal physical counterexample target remains unestablished. Human scientific acceptance remains open.
