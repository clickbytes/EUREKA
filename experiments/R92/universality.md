# R92/T01–T02 · Common finite rates and homogeneous dispersions

## T01 · Functional equation and kinematic bound

Let \(H(p,U)\) be differentiable for \(U>0\). Suppose for each fixed p
every positive finite interval has the same energy secant \(R(p)\):
\[
H(p,U+d)-H(p,U)=R(p)d\qquad(U,d>0).
\]
For any \(U_2>U_1>0\), set \(d=U_2-U_1\). Then
\(H(p,U_2)-R(p)U_2=H(p,U_1)-R(p)U_1\), so
\(H(p,U)=R(p)U+C(p)\). This is an affine identity, not merely a local
Taylor approximation.

The velocity is \(v=\partial_pH=R'(p)U+C'(p)\). If \(|v|\leq c\) for
all \(U>0\) at fixed p, the coefficient of unbounded U must vanish:
\(R'(p)=0\). Thus a universal common rate is constant in p. With the
rest normalization \(H(0,U)=U\), one has \(R(0)=1\), hence \(R=1\)
throughout a connected p-domain. This result uses a bound for unbounded
positive U. On a bounded U interval, nonconstant \(R(p)\) is compatible
with bounded velocity if \(R'U+C'\) remains within the speed bound.

One gap is insufficient: \(H=RU+C+\epsilon\sin(2\pi U/d)\) has the same
secant \(R\) over every interval of that one calibrated length while its
local derivative varies. Two incommensurate positive gaps on the full real
U line force a continuous remainder to have two incommensurate periods;
their integer translates are dense, so continuity makes the remainder
constant. On the positive half-line, that density argument needs an
extension of the remainder to all real U (or another boundary/regularity
condition); it cannot be applied silently.

## T02 · Fixed momentum versus matched speed

For homogeneous \(H(p,U)=U f(z)\), \(z=pc/U\), direct differentiation gives
\[
R=\partial_UH=f-zf',\qquad v=\partial_pH=cf'.
\]
If the fixed-p rate R is independent of U over a continuous domain, then
\(dR/dz=-zf''(z)=0\). For \(z\ne0\), \(f''=0\); smooth continuation
through rest gives affine f, \(f=a+bz\). A standard even rest dispersion
has \(b=f'(0)=0\). With \(H(0,U)=U\), \(a=1\), so the only such
everywhere-common fixed-p rate is \(f=1\), \(R=1\), \(v=0\). This is a
kinematic obstruction under the stated homogeneity, smoothness and
normalization, not a claim that physical systems satisfy all of them.

At matched coordinate speed, invert \(f'(z)=\beta=v/c\) and measure the
plane phase rate \(H-pv=U[f-zf']\). The normalized matched-speed rate is
therefore \(f(z)-z f'(z)\), exactly the fixed-p partial derivative at
the same state. At fixed momentum a finite gap generally changes z.
[R208/F05](../R208/F05.md) corrects the earlier claim of unequal local values. For the root dispersion \(f=\sqrt{1+z^2}\),
\(\beta=z/\sqrt{1+z^2}\), and
\[
R_{root}(\beta)=\sqrt{1-\beta^2}.
\]
For \(f=1+\ln\cosh z\), \(\beta=\tanh z\), so
\[
R_{logcosh}(\beta)=1-\tfrac12\ln(1-\beta^2)-\beta\operatorname{atanh}\beta.
\]
Both have domain \(|\beta|<1\), equal rest rate one, and are even in
speed. Their low-speed expansions are
\(R_{root}=1-\beta^2/2-\beta^4/8+O(\beta^6)\) and
\(R_{logcosh}=1-\beta^2/2-\beta^4/12+O(\beta^6)\). The fourth-order
difference is \(\beta^4/24+O(\beta^6)\). This matched-speed distinction
is conditional on the plane-wave phase model; it does not follow from a
fixed-momentum energy secant alone.

## Verification

`universality_check.py` verifies the functional-equation consequence,
velocity bound obstruction, homogeneous derivatives, both matched-speed
inverses and exact rates, plus their low-speed series. It checks finite
bounded-domain and one-gap periodic controls, rest and speed-domain limits,
and a 50-digit numerical comparison at representative speeds. No empirical
rate anomaly is asserted.
