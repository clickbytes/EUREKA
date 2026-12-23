# R204 · Independent review of the two rate comparisons

## F03 · The moment and the norm

Checked STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, docs/moving-calorimeter.md lines 24–43, and SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322, docs/dispersion-control.md lines 5–13, against [P022](../../papers/P022/paper.tex). The centroid argument assumes a closed, conserved, symmetric stress-energy tensor with timelike total four-momentum and vanishing weighted boundary flux. Differentiating $I=\langle|x-X|^2\rangle_e$ kills the term involving $\dot X$ because the first centred moment vanishes. Energy continuity gives $\dot I=2c^2G/E$. With $E=\gamma_V Mc^2$, the endpoint term is $+\gamma_V\Delta\dot I/(2c^2)$ in seconds. No division by a radius is needed. A signed energy density can give negative $I$, and a zero radius may be a cusp even when $I$ is differentiable. For two ideal equal packets crossing at constant opposite velocities $s,-s$, $I=s^2t^2$ while $R=|st|$.

For $R>0$ the two terms in the spread deficit follow by projecting $u-V$ onto $x-X$ in the energy-weighted inner product. The projection coefficient is $\dot R/R$. The nonnegative weight and causal flux, including zero flux where $e=0$, matter here. At $s=2c/5$ the moving packets away from the crossing have zero projection residual and a local deficit $21c^2/25$ while the centroid is stationary. This cannot determine an internal phase.

For the additional norm set $k=1-b$ and $R_b=b+kg$. With $f''>0$ its derivative forces $f'=kzR_b$, so the positive rest branch gives $R_b=(1+k^2z^2)^{-1/2}$. Then $g=(R_b-b)/k$ has limiting value $-b/k$ for $0\le b<1$. The nonnegative-share hypothesis is essential. For example $b=-1$ outside the model gives positive $g$ everywhere. At $b=1$ the postulate forces $f'=0$.

## F04 · Carrier calibration

Checked time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1, proofs/D1-065.md item 4 and proofs/D1-068.md item 5, against [P024](../../papers/P024/paper.tex). The continuum substitution assigns energy units to $pc,U_0,x,M$. At fixed $p,U_0,b$, the response is $H_x=b+(1-b)M/E$, where $E$ denotes the root term. Holding $z=pc/U$ instead serves a different purpose, namely comparing $H/U$ at different $U$. For $U_0>0$ the resulting $q=U_0/U$ varies. Its derivative in the ratio is $b(M/E-1)$, strictly negative for positive share and nonzero momentum. At rest the ratio is one for all shares. If one set $U_0=0$ outside the stated domain, $q$ would stay zero and the fixed-baseline test would fail.

An exact control uses $b=1/2$, $(U_0,x,pc)=(3,2,3)$ J. Thus $M=4$ J, $E=5$ J, $U=5$ J, $H=6$ J. The bare norm residual is $(3/5)^2+(9/10)^2-1=17/100$, while the calibrated rate is $4/5$ and restores the unit norm. At the same $z=3/5$ take $(U_0,x,pc)=(3,7,6)$ J. Then $H/U=(7+\sqrt{313})/20>6/5$. Scaling the baseline with the other energies would instead preserve the ratio. Calibration by division through $1-b$ is unavailable at $b=1$. At rest the rate is independent of $b$. An observed first-order phase response does not itself specify a finite heating protocol.

**Conditional pass after clarification.** Both revised sheets now specify the required parameter ranges. The [F03 argument](F03.md) correctly distinguishes equality of two squared norms at an isolated negative response from global agreement. In [F04](F04.md), the derivative lower bound must apply to the forward signal over the entire segment to each proposed transfer. Strictly increasing slope gives strict slack for nonzero transfers, even at a corner attaining the relaxed singular-vector bound. This addresses the earlier ambiguity in [R71](../R71/network.md). Both exact scripts passed on replay.

~~~sh
.venv/bin/python -B experiments/R204/F03.py
.venv/bin/python -B experiments/R204/F04.py
~~~
