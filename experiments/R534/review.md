# R534 / P187 independent review

Reviewed `/tmp/eureka-p187/P187/paper.tex` first, then the repository copy, final-equations sheet, registry, check output and rendered six-page PDF. The source and repository `paper.tex` files have matching SHA-256; the final-equations files also match. All six PDF pages were inspected; layout and final sheet render cleanly. Replayed `.venv/bin/python -B experiments/R534/check.py`; all formula and child checks passed.

## Verdict

**One mandatory citation correction.** On page 1, the claim that different source-transfer operators or incompatible time averages can spoil the subtraction cites reference [1], but [1] omits R522 and R523, the studies that derive those two caveats. Add R522 and R523 to [1] or narrow the sentence to the cited evidence. No equation correction was found.

## Equation and scope checks

- F01 follows from ηᵢ=2dᵢ g·(h+fᵢg) after dividing each signed reading by its own nonzero dᵢ and subtracting at one matched state with f₁≠f₂. The force, clock, and shared-charge premises are stated, and the paper warns that upper limits cannot replace signed values.
- F02 correctly distinguishes the nonconstant C² branch with a≠0 from the constant branch and the a=0 cases. The interval premise is explicit. On the nonzero-gradient set u″=a/2; continuity and the contradiction at a plateau boundary justify extension over the whole connected interval.
- F03 matches R526’s global finite-dimensional Euclidean classification with an orthogonal projector of arbitrary rank. The normal-ray proof’s support halfspaces contain Z and exclude each generating exterior point; the affine-hull tangential-curvature contradiction is correctly summarized. The annular counterexample is explicitly local and does not challenge the global theorem.
- F04’s smooth near-plateau has residual at most 2ε². The third-difference weights annihilate every quadratic, and the limiting hinge-square gives 1/4 with absolute weight sum 8, yielding the stated lower bound 1/32−ε²/2 for every quadratic. The separate smooth oscillatory example correctly warns against differentiating a value-error bound.
- F05 is algebraically consistent: D= u′ẋ, P=(u′)² and Pᵤ=2u″ give B=u″ẋ²−u′Wₓ and hence Wᵤ=−B/P+D²Pᵤ/(2P²). Its P>0, one-branch, known-H, source-free and canonical assumptions are material and stated; it does not infer a potential zero.

The registry IDs/statuses match the displayed equations. The R534 checker’s mixed rank-one projector, negative-slope/vertex, opposite test-sign and cubic-potential controls pass, as do the listed child checks. The manuscript makes no detection or priority claim. Its [2]–[4] literature descriptions are scoped consistently with R528; the reference correction above is the only mandatory item found.
