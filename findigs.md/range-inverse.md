# E-028 · Range estimation with mass and gain nuisance

For y(r)=(A exp(−mu r)+B)/r+b, multiplying by r produces exponential plus affine. With equally spaced radii, adjacent second differences give a ratio exp(−mu h), canceling both nuisance terms. Four arbitrary distinct radii also give uniqueness for positive mu and nonzero amplitude, via Rolle's theorem. Three radii suffice if the offset is known and removed. Any exact inverse is conditional on the specified response and preparation.

For pressure modulation from P040, A scales as mu² near zero, adding two powers of suppression to difference signals. Known-offset and unknown-offset difference amplitudes scale as mu³ and mu⁴, respectively, and fixed detector error eventually prevents range inversion. A calibrated force/clock derivative combination cancels the 1/r nuisance but unknown relative gain restores an ambiguity. [P041](../papers/P041/paper.pdf) · [Evidence and correction log](../experiments/R88/RUN-001.md).

Reproduce with .venv/bin/python experiments/R88/check.py.
