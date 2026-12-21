# R84 T03 — Proca trace and zero-mass comparison

## Conventions and derivation

In flat four-dimensional spacetime with signature $(-,+,+,+)$ and natural units, take
\[
\mathcal L=-\frac14F_{\mu\nu}F^{\mu\nu}-\frac12m^2A_\mu A^\mu,
\qquad F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu.
\]
Hilbert variation gives
\[
T_{\mu\nu}=F_{\mu\alpha}F_\nu{}^\alpha-\frac14g_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}
+m^2\left(A_\mu A_\nu-\frac12g_{\mu\nu}A_\alpha A^\alpha\right).
\]
In four dimensions the Maxwell terms have zero trace. The mass term yields
\[
T^\mu{}_\mu=m^2(A^2-2A^2)=-m^2A_\mu A^\mu.
\]
This is not sign definite for a general on-shell Proca superposition: $A_\mu$ is a sum of spacelike polarization vectors orthogonal to different timelike momenta, and the sum need not be spacelike. For one explicit smooth periodic solution, let $\omega^2=k^2+m^2$, $\beta=k/\omega$, and
\[
A^\mu= a(\beta,1,0,0)\cos(\omega t-kx)
+a(\beta,-1,0,0)\cos(\omega t+kx).
\]
Each polarization obeys $p_\mu\epsilon^\mu=0$ and the Proca equation, so their sum does too. At $(t,x)=(0,0)$ the sum has $A^2=-4a^2\beta^2<0$, hence $T=+4m^2a^2\beta^2$. At $(t,x)=(\pi/(2\omega),\pi/(2k))$, the two phases are $0$ and $\pi$; the sum is $(0,2a,0,0)$, so $A^2=4a^2$ and $T=-4m^2a^2$. Thus the local trace changes sign in a single on-shell record. This witness uses $k,m,a>0$.

For $m=0$, the trace reduces to that of Maxwell theory and is identically zero in four dimensions. The Maxwell gauge symmetry returns at zero mass; the Proca longitudinal mode and this particular two-mode sign witness do not have a smooth fixed-amplitude $m\to0$ interpretation as a massive longitudinal degree of freedom. This statement concerns the local classical stress tensor on the stated flat domain, not a quantum anomaly or a localized-system mass.

## Verification

`proca_check.py` verifies the metric trace algebra, both polarization transversality conditions, the massive wave dispersion relation, and the two exact local sign values. It also checks the Maxwell trace coefficient at $m=0$ in four dimensions. The resulting result is conditional classical field theory; no source or empirical claim is added.
