# R93/T03 · Origin curvature calibrates the rate share

## Curvature identity

Assume the conditional homogeneous Hamiltonian $H=Uf(z)$, $z=pc/U$, with $U>0$, even strictly convex $f$, $f(0)=1$, $f'(0)=0$, and Newton calibration $f''(0)=1$. Set $\beta=v/c=f'(z)$ and define the matched-speed phase curve $g(\beta)=f(z)-z\beta$. Strict convexity makes $f'$ invertible on its image. Where $f''(z)>0$, including the calibrated origin, Legendre differentiation gives
\[
g'(\beta)=-z,\qquad g''(\beta)=-\frac{dz}{d\beta}=-\frac1{f''(z)}.
\]
The first derivative still holds at a zero of $f''$ by [R209/F01](../R209/F01.md). In particular $g(0)=1$, $g'(0)=0$, and $g''(0)=-1$ under the calibrated origin condition. This curvature uses the dimensionless speed $\beta$ and dimensionless energy ratio $z=pc/U$; it is not a curvature with respect to a dimensional momentum axis.

Suppose the measured rate law has a common affine share,
\[
R(\beta)=b+(1-b)g(\beta),\qquad 0\le b\le1.
\]
Then $R(0)=1$ for every share and $R''(0)=-(1-b)$. If an independent kinematic/dispersion calibration establishes $f''(0)=1$ and the derivative coordinate $\beta=v/c$, the share is identified by the exact origin formula
\[
b=1+R''(0).
\]
The sensitivity is one in these normalized units: an error $\delta R''(0)$ gives $\delta b=\delta R''(0)$. Without a known momentum/energy scale, a curvature measured against an uncalibrated horizontal coordinate $q=s\beta$ instead obeys $R_{qq}(0)=-(1-b)/s^2$; $b$ and scale $s$ are confounded. Newton calibration of $f''$ and calibration of the speed-to-$z$ map are therefore substantive inputs.

## Finite-record ambiguity and its removal

Rest alone has no share information because $R(0)=1$. The endpoint $b=1$ also gives $R(\beta)=1$ for all speeds and hides the dispersion completely. A finite number of nonzero samples does not measure origin curvature. An exact pair makes the ambiguity explicit. Let
\[
g_1(\beta)=\sqrt{1-\beta^2},\quad b_1=\tfrac14,\qquad
g_2(\beta)=\tfrac32\sqrt{1-\beta^2}-\tfrac12,\quad b_2=\tfrac12.
\]
Then $b_1+(1-b_1)g_1=b_2+(1-b_2)g_2$ identically for all $|\beta|<1$, not only on a finite sensor grid. Yet $g_1''(0)=-1$ and $g_2''(0)=-3/2$. Their Legendre dual dispersions are respectively
\[
f_1(z)=\sqrt{1+z^2},\qquad f_2(z)=\sqrt{z^2+\tfrac94}-\tfrac12.
\]
Both are even, strictly convex and have $f_i(0)=1$, $f_i'(0)=0$, and $|f_i'|<1$, but $f_2''(0)=2/3$. They are admissible only when the Newton curvature calibration is relaxed. For example, at $\beta=0,0.2,0.5,0.8$, both sensor records are exactly $R=1/4+(3/4)\sqrt{1-\beta^2}$ while the assigned shares differ. An independent origin curvature measurement restores $g''(0)=-1$ and rejects the second assignment, fixing $b=1/4$ in this pair.

The R91 lattice supplies a separately calibrated speed/gap relation and a finite-gap native phase integral. It is not evidence that an arbitrary physical clock follows $R=b+(1-b)g$; this calculation is conditional on the diagonal matched-speed phase law and the affine-share ansatz. P026's native inverse likewise requires its stated lattice dispersion calibration. Without an independently fixed dispersion or momentum scale, rate samples alone cannot distinguish the share from a reshaped dispersion.

## Verification

`calibration_check.py` verifies the Legendre curvature, exact ambiguity pair and both dual dispersions symbolically. It checks finite sensor equality, origin/rest and $b=1$ degeneracies, and demonstrates the scale-curvature confound numerically at 50 digits. Command: `python experiments/R93/calibration_check.py`.

Correction record: an initial attempt inferred $b$ from the rest rate itself. Since every normalized dispersion has $g(0)=1$, rest gives $R(0)=1$ for all $b$ and carries no share information. The claim is withdrawn; the identifying datum is calibrated second derivative at the origin.
