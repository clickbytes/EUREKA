# A11 · Spectral shape and the time of emission

## F01 · What one doublet removes

Take ordered, positive laboratory reference wavelengths $L_i$, an emitted pattern $\lambda_i$, and an observed coordinate $y_i=a+gZ\lambda_i$ in one length unit. The common propagation stretch $Z>0$ and gain $g>0$ are dimensionless. Assume common emission event, correct line identification, common shift and stable calibration across this small interval. Set $B=gZ$. ASAP I-0009 uses the relative spacing
$$
q_y=\frac{y_2-y_1}{y_2+y_1}
=\frac{\lambda_2-\lambda_1}{\lambda_2+\lambda_1+2a/B}.
$$
With zero offset it equals the emitted value. For positive wavelengths and a distinct pair, equality to that value forces zero offset. A shared origin error is not removed by a common-scale cancellation.

## F02 · No doublet shape survives an arbitrary affine calibration

For any positive ordered candidate pair and positive ordered record choose $B=(y_2-y_1)/(\lambda_2-\lambda_1)>0$ and $a=y_1-B\lambda_1$. Thus every such pair fits when both calibration constants are free. The same record (4,6) comes from (2,3) with gain product 2 and zero offset or (1,3) with gain product 1 and offset 3. Their intrinsic relative spacings are 1/5 and 1/2.

## F03 · The first invariant

For an ordered array of at least three distinct lines the entire affine-invariant shape is
$$
I_j=(y_j-y_1)/(y_2-y_1)=(\lambda_j-\lambda_1)/(\lambda_2-\lambda_1),\quad j\ge3.
$$
Necessity follows by cancellation. Sufficiency follows because the unique affine map matching the first two points matches every other point by this equation. A repeated first pair cannot define the denominator. Relabel using distinct endpoints if possible. With three lines the ratio tests a supplied pattern, not the physical origin of any mismatch. An independently known emitted wavelength for the third line alone still leaves a free slope. Two known emitted values calibrate the affine map. Arbitrary line-dependent corrections invalidate the test.

## F04 · Even a complete template leaves a product

If $\lambda_i=u L_i$ with a common material scale $u>0$, all slopes determine only $gZu$. Even with known g the change $(Z,u)\mapsto(tZ,u/t)$ leaves every line unchanged. One separately calibrated u or Z breaks this ambiguity if g is known. A cosmological time assignment needs an independently specified propagation model. A shape invariant alone supplies neither a redshift nor a lookback time.

## F05 · A light-cone record is not a present state

Assume independently known emission value $u_e>0$ and elapsed time $\Delta>0$ in seconds in a specified evolution coordinate. With no rate restriction every positive present value fits by a linear interpolation. Under $|\dot u|\le K$ with K in inverse seconds the **exact** interval is
$$
[u_e-K\Delta,u_e+K\Delta]\cap(0,\infty).
$$
Integration gives the bound and the line segment to each allowed endpoint attains it. Zero is excluded, even when it is a limiting value. A zero interval of elapsed time or a zero rate cap fixes the value. This conditional continuation requires extra data beyond the spectrum and makes no assumption that a material scale actually changes.
