# R579 · Joint-premise challenge for the five-gate comparison

Scope at 2bfead8, [protocol](PLAN.md) against c4812d9. I independently checked the join among R569–570 and R574–578 from their notes and controls. I contributed R578's original aperture derivation and rechecked the timing scales here. See [the separate R578 audit](../R578/review.md) for a second reviewer of that component. This review covers the underlying arguments before P188 typesetting. Input transfer conventions are conditional on [R546](../R546/NOTES.md) and STO 27f8d868ed16cc121bd908dd641cb5859611d6a4.

## BX1 · Count acquisition maps once

With nuisance $p=b+c v$ and positive sum S in calibrated units, the intersection consists of the arithmetic exposures of $p+S$, the arithmetic exposures of $p+\ln(1+S)$, and $\ln\langle e^p(1+S)\rangle$ on translated copies of a common normalized shape. These keep one law across each hypothesis pair. The first is a log-quadratic variable, the other two assume a positive fractional-square driver. The calibration in the last exponent must be unit in the stated normalized variable. Dividing a log of an averaged powered ratio by a signed gain does not undo the power inside the average. Averaging $e^{p+S}$ before a log is also outside the three-law interpolation argument. The five-point order proof has wider transfer scope than the joint statement.

An arithmetic comparison uses the gate moments for the interpolation columns and centroids for the affine witness. The translated nonlinear comparison uses translation parameters and fixed-shape moments tilted by the slope. A common shift of all translation parameters changes the affine zero only. The actual covered times must be strictly ordered on one positive proper-time interval with a shared origin. Distinct advertised dates alone are insufficient.

## BX2 · Different upper frequencies in the worked example

The R570 illustration uses $3\omega$ for its simple phase check. The R513 upper frequency W is larger. For a common prior **use W in R569**. Direct substitution of the decimal conventions of R576 and $\omega t_c=1200\pi$ gives

- $\omega_- t_c\simeq3431.38$, $Wt_c\simeq23555.96$, $\omega_-<\omega<\lambda\omega<W$.
- At $L=20$ yr the hull extends to $20.5$ yr on each side. Its phase charge $41W+\ln[(t_c+20.5)/(t_c-20.5)]$ is below $10^{-4}$ with time in years. The minimum phase exceeds 3431. The dimensionless half-width $20.5W<0.005$ also fits R574.
- $n=\mathcal N/W^2\simeq1.28676\times10^{-11}$ and $n/m_0^2=\mathcal N/\omega_-^2\simeq6.06402\times10^{-10}$. Include the last smallness check for **both** fractional laws. The R576 illustrative code checks the upper cap alone.

The strength identity follows by setting $a_1=2A(\omega/W)^2$ and $a_2=2A b(\lambda\omega/W)^2$. Thus the constructed pair and the four-row budget refer to the same units. The disk radius times the allowance gives $(47/50)(9/8)=1.0575>1.05$. With a free line the first pair can be matched exactly because the tilted derivative is a difference of weighted means on strictly separated supports. At matched slope the residual after contrast matching is affine with two zero entries. Varying the four-row subset can change the fitted rival. Exact reproduction of an ideal subset implies compatibility with a noisy report when the rival allowance contains its observed perturbation. The physical density interpretation requires a supplied normalization and gain.

## BX3 · Strict separation and error accounting

The R576 equal-cap witness uses a separate epoch/band example. At any fixed four gates its pair lies beyond $(0.003,0.9998)$ in both normalized coordinates and every one-field trial is below $0.001$ in X or $0.99978$ in Y. For row coefficients $d_{ri}$ of the dimensionless contrast, absolute per-side boxes $e_i^P,e_i^Q$ consume at most $\sum_i|d_{ri}|(e_i^P+e_i^Q)/n$ in coordinate r. Simultaneous bounds below $0.002$ and $0.00002$ suffice. With independent symmetric boxes these individual support radii are attained by the signs of the coefficients. Simultaneous attainment in both coordinates is unnecessary. The true geometric gap may be larger. Coefficients can diverge near gate collisions, so these constants are not row noise fractions. Dark strength has no normalized pair. The shared cap must be an upper bound allowing every strength down to zero, distinct from a prescribed positive equality.

## BX4 · A measured threshold

Writing $r_i=\sigma_i(Y_i-a-s t_i)-e_i$, the equal-outer-sign triple with interior interpolation weight p has $[(1-p)r_i+r_j+p r_k]/2$ independent of both affine parameters. At a maximizer of the lower envelope, active slopes must have zero in their convex hull or a strict improvement is possible. The first three gradients straddle zero, ensuring a finite maximizer. A minimal balancing support needs three rows by distinct times and at most three by affine dependence in two dimensions. Moment balance puts the lone opposite sign strictly between the equal signs. Hence the least of 012, 014, 034, 123, 234 is sharp. Repeat at reversed orientation with the corresponding error supports. This computes one line working against every perturbation. A zero margin loses the strict proof. A failed test provides no one-field fit. On reported rows charge only rival error and relevant comparator uncertainty. In a forecast charge the generating error as well.

## BX5 · Comparator consistency and time units

For a uniform interval the line moment is $\sinh(sh/\kappa)/(sh/\kappa)$. Doubling h multiplies it by $\cosh(sh/\kappa)$, equal to $5/4$ at absolute argument $\ln 2$. With alternating widths this forces both signs relative to a centroid line shifted by the midpoint of the two offsets. A dark rival reproduces the levels under the true gate map. The five-triple shortcut therefore requires a valid affine line image. Trial-slope-dependent timing costs require the selected slope or a joint fit. They cannot generally be precharged as a slope-independent box.

Recomputing $|s|=2A b/t_c$ and $E=A d^4/100$ at zero baseline drift and unit gain gives $|s|\simeq6.49032111\times10^{-21}$ per year. The comparator-only translation budget in seconds is $31557600\,t_cd^4/(200b)$, yielding $8.8109500120\times10^{-8}$ and $2.2556032030\times10^{-5}$ for 10 and 40 proper years. The fractional tangent has its additional divisor $1+A(b-Cd^4)$. An unrestricted unknown baseline changes both slopes. The table prices a chosen comparator within valid supports and cannot establish an instrument-independent synchronization threshold.

I replayed `.venv/bin/python -B experiments/Rn/check.py` for n in 569, 570, 574, 575, 576, 577, 578 from the repository root. All seven exited 0. No external data or simulations entered this review. The common-regime bounds in BX2 and the caveats on acquisition order and errors are conditions on the synthesis. Acceptance of the matter clock, normalization and N12 interpretation remains with the author.
