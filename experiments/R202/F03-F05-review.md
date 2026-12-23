# R202 · Coordinator review of F03 and F05

The coordinator reviewed the two independent worker derivations against R169 and R129. Both controls passed in the configured environment. The two claims are conditional on fixed calibration and the respective mathematical laws.

## F03

For the matched-speed inverse, multiply the signed momentum by c so all terms in the Legendre transformation have energy units. The derivative of the Legendre objective at fixed momentum is K. In the transfer difference at fixed beta the momentum term cancels, leaving rQ+Kj. At beta=0, K=0 and the allowed interval collapses to Q. For q>0 the second state's momentum at any positive beta exceeds the first state's, so the common-q solution has lower beta for state 2. Hence K2−K1<0. Both j endpoints stay allowed, while x=U1 is excluded by positive residual mass. The differential inverse is singular near rest and need not be uniformly conditioned up to the open mass edge. These are separate measurements and cannot substitute for one another.

## F05

The normalized three-setting difference is a probability mass below b² for a positive density proportional to (1+k²t)^(-3/2) on [a²,d²]. For two scales x2>x1>0, the ratio of their unnormalized densities decreases strictly with t, because its logarithmic derivative is −3(x2−x1)/(2(1+x1t)(1+x2t)). The probability of the lower subinterval therefore increases strictly. This independently justifies the monotone inverse. The limiting image is open at k=0 and k→∞. Recover the offset and gain only after checking strict decreasing readings for positive gain. An independent horizontal scale enters only as the product kλ, including at a=0. Speed-only calibration is a separate premise.

Replay from the root with `.venv/bin/python experiments/R202/F03.py` and `.venv/bin/python experiments/R202/F05.py`.
