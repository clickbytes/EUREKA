# R527 independent review

Reviewed the regular-branch estimates and the Y3–Y5 counterexamples, including smoothness, residuals, margins, and the finite-difference lower bound. No other files were changed.

## Verdict

**No mandatory correction found.** The value-stability statement is valid with the stated positive margin; the curvature and near-zero counterexamples are smooth and do not overstate what finite data establish.

## Checks

- On s=au+b≥m²>δ, u′ cannot vanish, so its sign σ is fixed on a connected interval. If q=u′/√s, then |q−σ| is maximized by the negative residual endpoint and is at most R=1−√(1−δ/m²)=(δ/m²)/(1+√(1−δ/m²)). Integrating (√s)′=a q/2 gives the stated bound on |√s−v*|. Bounding |√s+v*| by 2v₀+|a|L+|a|RL/2 gives the printed quadratic-value bound. For a=0, s=b≥m², and direct integration gives R√bL. The δ=0 limit is exact.
- Y3 is correctly separated from the margin premise: u′=0 implies |au+b|≤δ, a value constraint but no coordinate or turning guarantee. For a=0 it requires |b|≤δ.
- In Y4, uₙ′=2x+n⁻¹cos(n²x)>0 on [1,2] for n≥4. The displayed residual bound is 8/n+1/n²+4/n³→0; for example the entire sequence has s=4uₙ≥4(1−1/64) and residual bound at most 2+1/16+1/16, leaving a fixed positive margin. The curvature uₙ″=2−n sin(n²x) has unbounded deviation on the interval. This is a valid smooth failure of curvature stability.
- In Y5, h>0, h′=h/√(x²+ε²)∈(0,1), and h(h−x)=ε²/4. Thus wε=h² is smooth, increasing, and 0≤4wε−(wε′)²=ε²h′(1+h′)≤2ε². The uniform distance to w₀=(max(0,x))² is at most ε²/2. The weights (−1,3,−3,1) on (−1,−1/2,0,1/2) annihilate every quadratic and return 1/4 on w₀; their absolute sum is 8. Therefore every quadratic p obeys ‖wε−p‖∞≥1/32−ε²/2. This is a fixed gap for small ε despite the vanishing residual.

`.venv/bin/python -B experiments/R527/check.py` passed all controls. Its algebraic check covers the identities and limiting finite difference; the uniform estimates above are verified directly from the formulas.
