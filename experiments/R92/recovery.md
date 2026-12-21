# R92/T03 · Approximate affine recovery and hidden oscillations

## Affine-band bounds from a derivative-rate spread

Let \(R(p,U)=\partial_UH(p,U)\) and fix \(p\) on a bounded energy
interval \([U_a,U_b]\) of length \(L\). If the actual derivative rate is
known to lie in \([r_-,r_+]\), set \(S=r_+-r_-\) and
\(r_m=(r_++r_-)/2\). At the energy midpoint \(U_m\), the integral
identity gives
\[
H(p,U)-H(p,U_m)-r_m(U-U_m)
 =\int_{U_m}^U[R(p,s)-r_m]ds,
\]
so the absolute deviation from the midpoint affine reference is at most
\(SL/4\): \(|R-r_m|\le S/2\) and \(|U-U_m|\le L/2\).

The endpoint secant slope
\(r_s=[H(p,U_b)-H(p,U_a)]/L\) is the interval average of (R), hence
also lies in \([r_-,r_+]\). The chord error has the sharper standard bound
\[
\left|H(p,U)-H(p,U_a)-r_s(U-U_a)\right|
\le S\frac{(U-U_a)(U_b-U)}{L}\le\frac{SL}{4}.
\]
The first inequality follows by writing \(R-r_s\) as a zero-mean
function whose range has width at most (S). The error vanishes at the
measured endpoints. A local bound \(|H_{UU}|\le K\), if independently
assumed, implies \(S\le KL\) and the familiar chord error bound
\(KL^2/8\). No pointwise curvature bound follows from a finite set of
secants alone. Convexity only fixes the sign of the curvature; without a
magnitude bound it also supplies no quantitative curvature estimate.

## Exact sampled data with hidden derivative and curvature

For equally spaced sampled energies \(U_j=U_0+jh\), define the smooth
family
\[
H(p,U)=U+\epsilon\tanh(p/P)\sin\!\left(\frac{2\pi(U-U_0)}h\right).
\]
At every sample \(H(p,U_j)=U_j\), so all sampled values and grid-aligned
secants equal the affine record exactly. Yet
\[
R=1+\epsilon\tanh(p/P)\frac{2\pi}{h}\cos\!\left(\frac{2\pi(U-U_0)}h\right),
\quad
v=H_p=\frac{\epsilon}{P}\operatorname{sech}^2(p/P)
       \sin\!\left(\frac{2\pi(U-U_0)}h\right).
\]
If \(2\pi\epsilon/h<1\), (R>0) for all (p,U); the velocity is
globally bounded by \(\epsilon/P\) (and choose \(\epsilon/P\le c\) in
physical units). Also \(H(0,U)=U\), preserving the zero-momentum
normalization. Away from the grid, both derivative rate and curvature
\(H_{UU}= -\epsilon\tanh(p/P)(2\pi/h)^2\sin(2\pi(U-U_0)/h)\)
can differ from the affine record.

Curvature can be made unbounded while maintaining fixed observed samples,
positive bounded rates, and bounded velocities. For integer frequency
\(n\), choose \(h_n=1/n\) and \(\epsilon_n=1/(4\pi n)\). Then
\(R\in[1/2,3/2]\), \(|v|\le1/(4\pi nP)\), and all integer-energy
samples remain exactly affine, but at fixed nonzero (p) the curvature
amplitude is \(\pi n|\tanh(p/P)|\), unbounded as (n\to\infty\). This is
nonidentifiability, not measurement uncertainty: even noiseless finite
samples cannot distinguish the functions without extra regularity or
sampling assumptions.

## Exact and numerical control

The check uses \(U\in[10,14]\), \(U_j=10,11,12,13,14\),
\(h=1,\epsilon=0.05,P=1,p=0.5\). It verifies all sample values exactly,
the derivative and velocity identities, positive minimum rate, and the
global velocity bound. A 60-digit quadrature of the rate residual from
midpoint (U=12) to (U=12.25) equals the closed-form energy deviation
to below (10^{-50}); it is below the general \(SL/4\) bound. The
high-frequency family is checked symbolically for positive derivative
rate, bounded velocity, exact samples, and linearly growing curvature.

Command: `.venv/bin/python experiments/R92/recovery_check.py`.
Successful output:

```text
sampled values U=10,11,12,13,14 match the affine H=U exactly
p=0.5, eps=0.05, h=1: derivative spread= 0.290356773269169169 rate minimum= 0.854821613365415416 global |v| bound= 0.05
midpoint residual by 60-digit quadrature= 0.0231058578630004879 closed form= 0.0231058578630004879 affine bound= 0.290356773269169169
hidden frequency n: rate in [1/2,3/2], |v|<=1/(4*pi*n),
curvature amplitude pi*n is unbounded while all integer samples stay affine
PASS affine integral bounds, finite-sample hidden oscillation, positive rate and bounded velocity
```
