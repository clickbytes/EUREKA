# R515 · Can finite gates erase the clock signal?

E-472 · execution of the frozen plan at `3795163160eb8c06a8b5e36dac06f7ff4a360dc3` · 2026-12-26. Development information includes R511–R513. These are conditional analytical results, with no new measurements, simulations, novelty claim or experimental claim.

## Scope and symbols

Readings are calibrated dimensionless log ratios at one co-located proper-time coordinate. A gate averages the log reading itself. Let its center be t₀, its normalized nonnegative weight be g(s), with compact support and ∫g(s) ds = 1. The harmonic signal is

$$y(t)=y_*+U\cos^2(\omega t+\psi/2),\qquad U\ge0,\quad \omega>0.$$

Here U and y are dimensionless, ω is inverse proper time, and ψ is dimensionless. The constant y_* is unrestricted. The conclusions assume the response and gate are known and errors are bounded deterministically per reported reading. They do not model calibration drift unless it is explicitly introduced below.

## M1 · A finite gate is a complex transfer factor

Define the gate transform $G(2\omega)=\int g(s)e^{2i\omega s}ds$. Directly averaging the identity $\cos^2 q=(1+\Re e^{2iq})/2$ gives

$$\bar y(t_0)=y_*+\frac U2+\frac U2\Re\left[e^{i(2\omega t_0+\psi)}G(2\omega)\right].$$

Thus the oscillatory amplitude is $U|G|$ and its phase shifts by $\arg G$ if $G\ne0$. Since g is a probability density, $|G|\le1$ by the triangle inequality. If G=0, this gate erases this harmonic exactly. For a centered rectangular gate of width δ>0,

$$G=\frac1\delta\int_{-\delta/2}^{\delta/2}e^{2i\omega s}ds=\operatorname{sinc}(\omega\delta),\quad \operatorname{sinc}x=\begin{cases}\sin x/x&x\ne0\\1&x=0.\end{cases}$$

The factor is signed; its sign can be absorbed as a phase shift of π, while detection thresholds depend on its magnitude. Its nulls are $\omega\delta=n\pi$ for nonzero integers n. At zero width the continuous limit is one. For small x, sinc x = 1 − x²/6 + O(x⁴). This is an average of logs. If a physical instrument instead averages a positive raw ratio then takes its logarithm, the transfer law need not be this one.

## M2 · R513 thresholds with finite identical gates

Take four equal rectangular gates of width δ centered at $-3T/2,-T/2,T/2,3T/2$; write $z=\omega T$. Each reported value has the R513 harmonic form with effective amplitude $V=U|\operatorname{sinc}(\omega\delta)|$, and a common phase shift. R513's exact minimax arguments therefore apply after replacing U by V. With three equally spaced readings and an unknown constant on each side, the exact uniform phase-separation threshold is

$$\epsilon<\epsilon_3(\delta)=\frac{V}{4}\sin^2z\min(1,2|\cos z|).$$

With four readings and an independently unknown affine trend on each side, it is

$$\epsilon<\epsilon_4(\delta)=\frac{V}{4}\sin^2z\min(2|\cos z|,|\sin z|).$$

These are strict guarantees: equality permits intersection of the bounded-error hypothesis sets. They use absolute per-reading error ε in dimensionless log units. R513's result does not assume that the trend is common between hypotheses. Both thresholds vanish at U=0, at gate nulls, and at the corresponding sampling aliases (for ε₄, z∈(π/2)ℤ; ε₃ has the same zeros). For δ→0 they recover R513. For fixed T and small ωδ, both equal their instantaneous values times $1-(\omega\delta)^2/6+O((\omega\delta)^4)$; the multiplier is not a change to the independent center spacing T.

## M3 · Nulls and limiting behavior

There are two distinct ways to lose the uniform guarantee: the gate transfer vanishes, or the centers alias the harmonic. Even when neither is zero, the phase-sensitive samples can be small; the formulas state the exact worst-phase floor, not a phase-averaged sensitivity. For small z with fixed U and nonzero gate factor, $\epsilon_3\sim Vz^2/4$ and $\epsilon_4\sim V|z|^3/4$. Under R513's illustrative normalization $2\omega^2U=N$ and fixed N, these become $N T^2|\operatorname{sinc}(\omega\delta)|/8$ and $N\omega T^3|\operatorname{sinc}(\omega\delta)|/8$. The small-z statements require z→0; the gate expansion additionally requires ωδ→0. If δ is fixed while ω→0, both conditions hold. No finite gate can supply a positive lower bound when U itself may be arbitrarily small.

## M4–M5 · Projection removes only a matched nuisance direction

For two simultaneous channels, write the linearized dimensionless readings as $x_j=a_j h_j S+b_j N_j+e_j$, j=1,2. Here S is an underlying harmonic component, $h_j=\operatorname{sinc}(\omega\delta_j)$ is the centered rectangular gate response, aⱼ and bⱼ are known dimensionless channel sensitivities, $N_j$ is the nuisance averaged through channel j, and $|e_j|\le\epsilon_j$. The weighted projection $P=b_2x_1-b_1x_2$ has nuisance term $b_1b_2(N_1-N_2)$. This vanishes iff either coefficient is zero or the nuisance averages agree. When both coefficients vanish the projection itself is zero and one should use the raw signals. In particular, a common constant nuisance cancels even with unequal widths. The signal coefficient is $b_2a_1h_1-b_1a_2h_2$. A nonzero projected signal requires this coefficient to be nonzero. Its bounded readout error is at most $|b_2|\epsilon_1+|b_1|\epsilon_2$. The projection does not help if that signal coefficient vanishes, and cancellation alone is not a detection guarantee.

Unequal gates do not in general see the same average of a time-varying common nuisance. Explicit counterexample: let b₁=b₂=1 and the common nuisance be $n(t)=\kappa t^2$, with both gate centers at zero. Then $N_j=\kappa\delta_j^2/12$, so $P$ retains $\kappa(\delta_1^2-\delta_2^2)/12$ when widths differ. The exact identity follows from averaging t² over each centered rectangle. One remedy is to acquire or retain time-resolved data and apply the same normalized kernel to both channels; then any common integrable nuisance has equal averages. With full continuous streams of gated readings one may additionally convolve each stream with the other kernel. The effective kernels agree by commutativity, at the price of multiplying both harmonic transfers. A few isolated averages do not generally suffice for this operation. A second conditional remedy is to specify a finite nuisance basis, calculate its two gate averages, and project its known response vector, provided that vector is nonzero and not parallel to the signal response. An arbitrary unknown nuisance function cannot generally be removed by one two-channel difference. With fixed widths the quadratic mismatch is a constant bias absorbed by the clock offset. A cubic nuisance gives a time-varying residual proportional to the gate center times the difference of squared widths. The distinction between a common source and equal gate averages is essential.

## Status and source pins

M1–M5 are derived conditional on the gate and response model. M2 imports the exact discrete minimax results of R513, specifically its three-reading offset-only threshold and four-reading offset-plus-independent-trend threshold. R511 supplies the harmonic log signal and illustrative N convention; R512 supplies context on finite readings but is not used as a premise for these threshold proofs. Source files are pinned by the frozen plan to EUREKA `1e060948b66f07f6e305c41966ecb193a7a7cb31`; R513 equations were also present at the execution base commit above. Reproduce with `.venv/bin/python -B experiments/R515/check.py`. The check verifies exact identities; it does not establish instrument performance or physical truth.
