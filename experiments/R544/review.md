# Independent review · R544

## Review scope

Re-derived the damped two-component decomposition, its Gram bounds, the matched single-field competitor, the finite-gate inequality, and the zero/small-expansion cases. Checked the exact symbolic controls locally. This is a conditional comparison under the shared constant-coefficient model, not an experimental inference.

## Findings

- **AO1–AO2 decomposition:** With $\gamma=3H/2$ and $\Omega^2=Q-9H^2/4>0$, the stated solution satisfies the damped oscillator equation. Squaring it yields $K=(\|a\|^2+\|b\|^2)/2$, $C=(\|a\|^2-\|b\|^2)/2$, and $S=a\cdot b$ in the displayed $e^{-3Ht}$ harmonic form. In two dimensions, $K^2-(C^2+S^2)=\|a\wedge b\|^2\ge0$, so $0\le\rho\le K$. The equality cases for collinear and orthogonal equal-norm vectors are correct.
- **AO3 competitor and bound:** Choosing phase $\phi$ for $(C,S)$, the single component $\sqrt{2\rho}e^{-3Ht/2}\cos(\Omega t-\phi/2)$ has the same harmonic amplitude and leaves only $(K-\rho)e^{-3Ht}$. Centering the free additive offset between the endpoint values gives exact sup error $(K-\rho)(1-e^{-3HT})/2$ on $[0,T]$ for $H\ge0$. This is the best constant for that matched-harmonic competitor and only an upper bound on the distance to the whole one-field class, as the notes state.
- **AO4 gates and errors:** A nonnegative normalized gate average cannot exceed the sup norm. Pairwise closed error balls of radius $\epsilon$ overlap whenever the model prediction difference is at most $2\epsilon$, so $\epsilon\ge E_{match}/2$ is a valid indistinguishability sufficient condition. It is not a sharp separation threshold over all competitors.
- **AO5 controls and limits:** The independent-mode example has $K=5/2$, $C=3/2$, $S=0$, $\rho=3/2$, and its undamped signal equals $1+(\sqrt3\cos\Omega t)^2$. Thus free offset destroys any separation from that source at $H=0$, even though the two component vectors are independent. For $H>0$ the residual tends to zero with $H$ and with $K-\rho$; the series coefficient $3(K-\rho)HT/2$ is correct.

## Corrections / issues

No mandatory correction found. Keep the distinction between the explicit competitor's sup error and a global minimax distance; the manuscript states this limit clearly. The `\rho=0` case is also correctly treated as an upper-bound construction rather than a claim of optimality.
