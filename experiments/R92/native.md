# R92/T04 · Native matched-speed common-rate obstruction

## Native finite-gap rate

Use the native walk's positive central branch $\omega(k,\theta)=\arccos(\cos k\cos\theta)$, with $0<\theta<\pi/2$, $|k|<\pi/2$. Lattice angles, group speed $v$ (sites per step), phase and rate are dimensionless. For fixed $|v|<\cos\theta$, the R91 inversion gives $\sin k=v\tan\theta/\sqrt{1-v^2}$. The Legendre phase along the matched-speed path is $\varphi=\omega-vk$. Since $\omega_k=v$, $\partial_\theta\varphi=\omega_\theta=D(\theta,v)$ where
\[
D(\theta,v)=\sqrt{1-v^2\sec^2\theta}.
\]
For a finite positive coin interval $I=[\theta_1,\theta_2]$, $\theta_1<\theta_2$, the native rate is the phase secant
\[
\bar D_I(v)=\frac1{\theta_2-\theta_1}\int_{\theta_1}^{\theta_2}D(\theta,v)\,d\theta.
\]
It is real on the entire interval when $|v|<\cos\theta_2$. With fixed affine share $b\in[0,1]$ and positive total gap allocation $\theta_2-\theta_1=(1-b)d>0$, the predicted rate is $R_I=b+(1-b)\bar D_I$.

## Strict ordering and common-rate obstruction

For $0<|v|<\cos\theta_2$, direct differentiation gives
\[
\partial_\theta D(\theta,v)=-\frac{v^2\sec^2\theta\tan\theta}{D(\theta,v)}<0.
\]
If two admissible nonoverlapping intervals satisfy $\theta_1<\theta_2\le\theta_3<\theta_4$, then every interior value of $D$ on $[\theta_1,\theta_2]$ exceeds every interior value on $[\theta_3,\theta_4]$. Integrating and dividing by each positive interval length proves $\bar D_{12}>\bar D_{34}$. Hence with one fixed $b<1$, $R_{12}>R_{34}$: rates cannot be common across all positive coin intervals at a nonzero matched speed. The only exceptions in this specified model are $v=0$, where $D=1$ and every rate is one, or $b=1$, where the response formula also gives one; the latter corresponds to zero coin-angle allocation for a finite total gap under the stated share map. A non-overlapping interval reaching the speed boundary is excluded, not assigned a zero endpoint rate.

This is a class-specific obstruction, not a universal clock theorem. The continuum homogeneous/relativistic reference rate $R_{cont}=b+(1-b)\sqrt{1-v^2}$ depends on speed but not on the finite coin interval. For any admissible $\theta>0$ and $v\ne0$, $D(\theta,v)^2=1-v^2-v^2\tan^2\theta<1-v^2$. Therefore every admissible native finite-gap rate lies below the continuum reference at the same nonzero speed when $b<1$.

## Low-speed, gap and rest controls

At fixed interval strictly inside $(0,\pi/2)$, expansion at $v=0$ gives
\[
\bar D_I(v)=1-\frac{v^2}{2}\,\frac{\tan\theta_2-\tan\theta_1}{\Delta\theta}
-\frac{v^4}{8}\,\frac{(\tan\theta_2-\tan\theta_1)+(\tan^3\theta_2-\tan^3\theta_1)/3}{\Delta\theta}+O(v^6),
\quad \Delta\theta=\theta_2-\theta_1.
\]
Thus $R_I=1-(1-b)(1-\bar D_I)$ has the same expansion scaled by $(1-b)$. As $\Delta\theta\to0$, $\bar D_I\to D(\theta_1,v)$ when the interval remains in the admissible interior. At $v\to0$, $\bar D_I\to1$. At fixed $v\ne0$, taking the upper interval edge to $\arccos|v|$ from below leaves the open lattice zone and sends the endpoint derivative to zero; only intervals strictly inside the domain are used in the secant theorem.

## Verification

`native_check.py` checks the inversion and derivative identity exactly, then compares direct native phase secants with independent 50-digit quadrature. It verifies nonoverlapping-interval ordering for two nonzero speeds, fixed-share propagation, rest, $b=1$, small-gap convergence, low-speed expansion and near-boundary admissibility. It reports absolute and normalized quadrature residuals. Command: `python experiments/R92/native_check.py`.

Correction record: an initial draft treated endpoint equality $|v|=\cos\theta$ as admissible. It is not: it places $|k|=\pi/2$ at the excluded central-zone edge. The domain has been made strict throughout. Pins: native dispersion source revisions and source statuses are those recorded in `docs/pins.json`; compare P026/F01/F03 at the EUREKA baseline and R91/T04.
