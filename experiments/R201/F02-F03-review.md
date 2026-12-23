# R201 · Independent review of F02 and F03

**Decision.** Both implications pass under their stated conditions. This review covers the two audit notes, their exact controls and the corresponding source claims. No inference of experimental validity follows.

## E-069 · Momentum projections

Compared [F02](F02.md) with [R133](../R133/proof.md), [P086 revision 2](../../papers/P086/paper.pdf) §04 and its final sheet, the [F04 registry domain](../../papers/P086/registry.json) and [session 06](../../FINDINGS/session-06.md). The revision 1 paper at 0803cdae already specified suitable directions. The original summary allowed the mistaken interpretation that any six suffice.

For a fixed stationary subsystem with zero rest energy flux, rescaling the longitudinal reading by the known nonzero boost gives the quadratic form of the matrix $E_0 I+\Sigma$. Adding the transverse reading divided by $\beta$ to this longitudinal vector gives the action of that same matrix on the boost direction. This recovers the stated rank conditions and explains why even perfect full momentum data leave an isotropic ambiguity without an energy constraint. Under the shift in F02 the boosted energy changes by $\gamma d(1-\beta^2)=d/\gamma$. Constraints such as a known trace relation can alter the conclusion. The arbitrary matrix example is a test of the map.

## E-092 · Three normalized readings

Compared [F03](F03.md) with the [corrected R152 proof](../R152/proof.md), its [earlier objection](../R152/REVIEW.md) and [session 10](../../FINDINGS/session-10.md). The slope is continuous through either contact. For strictly ordered positive scales and positive momentum magnitude, equal clipped slopes require the lower scale to have reached its tangent. With unequal contacts there is at most one such magnitude. Three distinct ordered magnitudes giving equal beats require two separate stationary points, so the common-contact conclusion follows. The derivative also forces the first reading onto or beyond the larger switch. Stable nonzero affine gain on normalized beats preserves equality. The offset must be common after normalization. Neither repeated magnitudes nor uncorrected dwell times provide the test. This leaves the all-root ambiguity for other data intact.

## Independent replay

All four commands passed with assertions enabled. [Recorded output](F02-F03.txt) agrees. The checks exercise selected exact witnesses. General necessity uses the rank and derivative arguments above.

~~~sh
.venv/bin/python experiments/R133/check.py
.venv/bin/python experiments/R201/F02.py
.venv/bin/python experiments/R152/check.py
.venv/bin/python experiments/R201/F03.py
~~~
