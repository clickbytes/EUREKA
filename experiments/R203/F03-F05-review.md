# R203 · Independent review of the two motion targets

## F03 · Conditional pass

[The speed-moment proof](F03.md) uses lab-time averaging of nonnegative speed, so the first moment determines path length. Strict concavity gives the chord and tangent bounds with the reported equality laws. For the second moment, the error signs of the Hermite quadratics are determined by $h'''<0$ off zero. The double lower contact and simple right contact yield a lower polynomial, and the simple left contact and double upper contact yield an upper polynomial. The two example histories have the same $2/5,1/5$ moments. Their clock difference is positive because $4+4\sqrt6>3\sqrt{21}$, equivalently $32\sqrt6>77$ after squaring, and $6144>5929$.

The continuous construction preserves normalization as well as both moments and the clock reading. The four dwell corrections tend to zero with ramp duration since the four-column evaluation matrix is fixed and invertible. This requires a strict interior reading and no slope constraint. For the separate coordinate-acceleration problem, any band between quantile values needs its width divided by the Lipschitz bound in normalized lab time. The mass of the open band is at most the quantile-rank difference even if endpoints have atoms. The sorted speed therefore obeys the required slope bound. The common tangent subtraction compares profiles on the same side of the crossing and in the stated direction.

## F05 · Conditional pass for the motion arm

[The rest-to-rest proof](F05.md) and [P019 revised sheet](../../papers/P019/final-equations.tex) correctly require absolute continuity of proper velocity in lab time. Integrating a derivative bound alone would miss the Cantor example. The [STO duration control](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/duration.py#L32-L40) uses lab time. The derivative of $c\sinh(\omega t)$ is $c\omega\cosh(\omega t)$, confirming the distinction from constant proper acceleration without changing the trace calculation.

Given peak $p>0$, any path must spend the equivalent of two full-slope traversals of $[0,p]$ by the primitive argument. The remaining distance and residual time must obey $0\le D-A(p)\le v(p)(T-2p/a)$. These inequalities give exactly $W\le p\le P$. A pulse spends $(D-A(p))/v(p)$ at its peak and $(L(p)-D)/v(p)$ at rest, both nonnegative. It saturates the residual chord bound. The derivative of the resulting proper time is $-r'(p)(D-A(p))$, strictly negative in the interior. The endpoint $p=W$ gives zero remaining rest and attains the clipped maximum. At $p=P$ the pulse attains the minimum. The zero-distance branch avoids division by zero. At maximum distance the upper envelope is forced even when its peak occurs at one instant. The pressure arm is outside this review.

Both commands passed at 1513c97 with the R203 working files.

~~~sh
.venv/bin/python -B experiments/R203/F03.py
.venv/bin/python -B experiments/R203/F05.py
~~~
