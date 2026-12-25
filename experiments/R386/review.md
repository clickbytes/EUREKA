# R386 · Independent table and observable audit

E-341 · 2026-12-25 UTC. The R369 worker read [the note](NOTES.md) and reran `.venv/bin/python -B experiments/R386/check.py` at 02:48:53. Passed. At 02:49:12 the worker completed a separate 42-digit decimal evaluation after checking [Botermann et al., Table I and Eq. 4, page 4](https://arxiv.org/pdf/1409.7951#page=4). The laser and reference frequencies, units and quoted one-standard-deviation uncertainties match the table. The paper includes Gouy phase, angular alignment and beam divergence in both laser budgets. Summing those again on top of the table totals would double-count them.

**Rationalized check.** Call the four frequencies a,b,c,d in note order, with standard errors σᵢ. Here c is a reference frequency. Write D=√(ab/cd) and subtract via (ab−cd)/[cd(1+D)]. Differentiating ab−D²cd=0 gives the independent-error variance

    [b²σₐ²+a²σ_b²+D⁴(d²σ_c²+c²σ_d²)]/(2Dcd)².

Results in units of 10⁻⁹ are 1.47448495653 and 2.30031319591 for the residual and its diagonal first-order standard uncertainty, respectively. These round to the published pair. A common multiplicative frequency scale cancels from D. The listed totals alone do not determine off-diagonal covariance.

**Identifiability.** A reciprocal change by factors r and 1/r in the two transition rates leaves their measured product fixed, with r>0 and r(0)=1 to maintain calibration. For example r=exp(kβ²) changes the normalized ratio by exp(±2kβ²) according to its chosen order. A swapped-transition acquisition at identical velocity removes the propagation factor from the matched same-direction ratio. The cancellation presumes retained channel calibration and velocity selection. A product test of one species cannot establish an isotropic response for all clocks. The R370 detector-scale comparison needs the common-rate hypothesis and the stated signal convention.

**Verdict.** Conditional pass. The independent computation tests arithmetic and the stated uncertainty model. It uses no raw counts and measures no new asymmetry.
