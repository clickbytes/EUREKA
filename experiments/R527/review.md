# R527 independent review

Reviewed the regular-branch estimates and the Y3–Y5 counterexamples, including smoothness, residuals, margins, and the finite-difference lower bound. No other files were changed.

## Verdict

**No mandatory correction found.** The value-stability statement is valid with the stated positive margin; the curvature and near-zero counterexamples are smooth and do not overstate what finite data establish.

## Checks

- On (s=au+b\ge m^2>\delta\), ‖(u'/\sqrt{s})‖ is real and (u') cannot vanish, so its sign is fixed on a connected interval. If (q=u'/\sqrt{s}), then |q-σ| is maximized by the negative residual endpoint and is at most (R=1-\sqrt{1-\delta/m^2}= (\delta/m^2)/(1+\sqrt{1-\delta/m^2})). Integrating ((\sqrt{s})'=a q/2) gives the stated bound on |\sqrt{s}-v_*|. Bounding |\sqrt{s}+v_*| by (2v_0+|a|L+|a|RL/2) gives the printed quadratic-value bound. For (a=0), (s=b\ge m^2), and direct integration gives (R\sqrt bL). The δ=0 limit is exact.
- Y3 is correctly separated from the margin premise: (u'=0) implies |(au+b)|\le\delta), a value constraint but no coordinate or turning guarantee. For (a=0) it requires |(b)|\le\delta).
- In Y4, (u_n'=2x+n^{-1}\cos(n^2x)>0) on ([1,2]) for (n\ge4). The displayed residual bound is (8/n+1/n^2+4/n^3\to0); for example the entire sequence has (s=4u_n\ge 4(1-1/64)) and residual bound at most (2+1/16+1/16), leaving a fixed positive margin. The curvature (u_n''=2-n\sin(n^2x)) has unbounded deviation on the interval. This is a valid smooth failure of curvature stability.
- In Y5, (h>0), (h'=h/\sqrt{x^2+\varepsilon^2}\in(0,1)), and (h(h-x)=\varepsilon^2/4). Thus (w_\varepsilon=h^2) is smooth, increasing, and (0\le4w_\varepsilon-(w_\varepsilon')^2=\varepsilon^2h'(1+h')\le2\varepsilon^2). The uniform distance to (w_0=(\max(0,x))^2) is at most (\varepsilon^2/2). The weights ((-1,3,-3,1)) on ((-1,-1/2,0,1/2)) annihilate every quadratic and return (1/4) on (w_0); their absolute sum is (8). Therefore every quadratic (p) obeys ‖(w_\varepsilon-p)‖∞\ge1/32-\varepsilon^2/2). This is a fixed gap for small ε despite the vanishing residual.

`.venv/bin/python -B experiments/R527/check.py` passed all controls. Its algebraic check covers the identities and limiting finite difference; the uniform estimates above are verified directly from the formulas.
