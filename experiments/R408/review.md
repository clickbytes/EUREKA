# R408 · Independent check of the order of the limits

E-363 · 2026-12-25 UTC. The R406 worker read [the note](NOTES.md) and ran `.venv/bin/python -B experiments/R408/check.py` at 03:02:59. An independent real-mode differentiation passed at 03:03:15.

**Real-mode check.** At w=sin(kx) along x and matched zero initial field differences, write θ=kt/√3. The difference of the rate variables is −α cos(kx) sin θ/√3, and the difference of the longitudinal gradients is α sin(kx)(1−cos θ). Differentiating gives 3δp_t=∂ₓ(δq−αw) and δq_t=∂ₓδp. Integration of continuity yields δr=α cos(kx)(kt−√3 sin θ), which starts at α cos(kx)(kt)³/18. At θ=π the rate difference vanishes while the gradient reaches 2α times the velocity amplitude. Thus the collapse of one instantaneous channel can coexist with a nonzero density discrepancy.

**Norm and scale.** Integrating δp over time mode by mode also yields a bound independent of elapsed time: the multiplier on the potential difference has magnitude at most 2α/|k|. On the stated torus |k|≥1/L for every nonzero mode and the matched zero mode gives no difference. Hence the bound 2αL‖w_L‖_s holds for this potential. This strengthening does not extend to density. The latter involves one extra derivative and the factor t. A physical density perturbation for fixed α has the additional factor ερ₀. The two limits α_j=1/j and α_j=1/√j are consistent with a residual proportional to α_j² j, under the matched passive convention.

**Verdict.** Conditional pass. A pressureless tracer extension is essential for a fractional-density comparison to zero loading. Neither a uniform perturbative validity interval nor material clock performance is supplied by the linear estimate.
