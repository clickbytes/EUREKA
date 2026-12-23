# R209 · Independent review of E-033

**Conditional pass.** Reviewed [F01](F01.md) and reran **.venv/bin/python -B experiments/R209/F01.py** successfully. The [exact log](F01-replay.txt) agrees.

* Evaluating each minimizing affine function at the other speed squeezes the rate secant between the two negative momenta. Continuity of the inverse slope suffices. At the constructed zero of $f''$, a finite derivative of its inverse would contradict the chain rule. Recovering a twice differentiable dispersion with calibrated curvature at rest also requires the corresponding rate curvature there.
* On a common speed set, adding a uniform error to all affine objectives adds that error to their supremum. This does not extend coverage. For the square root at $z=2$, $\beta=4/5$ gives $8/5+3/5=11/5$, strictly below $\sqrt5$. With the proposed perturbation the signed rate error tends uniformly to zero while the maximum slope discrepancy approaches one in the supremum sense.
* The affine share is obtained from the second derivative only with separate calibration of $f''(0)$. Both proposed uncalibrated pairs give $1/4+3g_R/4$. The even smooth bumps can be supported off rest and off both endpoints, preserving the local curvature and endpoint slope data.
* The derivative-free rejection uses a conservative tail bound. At $31/50$ the stated rational upper estimate for the logcosh momentum is below $73/100$. Widening by $1/1000$ still misses the root lower endpoint $3/4$ even after its own error allowance. Passing a secant test alone is insufficient.

These checks concern the stated mathematical response and calibration. They do not establish an operational lattice clock.
