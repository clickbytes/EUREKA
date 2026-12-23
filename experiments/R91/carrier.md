# R91/T01–T02 · Finite gap secant and moving-carrier phase

## Model, units and source status

Use the frozen response model in SI units: \(x,d,U_0,M,H\) are energies,
\(p\) is momentum, \(M(x)=U_0+(1-b)x>0\), and
\[
H(p,x)=bx+\sqrt{(pc)^2+M(x)^2},\qquad 0\leq b\leq1.
\]
Here \(d>0\) is a finite transition energy gap, not an infinitesimal
derivative. The square-root branch is positive. This conditional energy law
is compared with P024/F03 and native time-matters D1-065; it does not supply
an emission/transfer law or an empirical clock model.

## T01 · Exact secant and midpoint expansion at fixed momentum

Let \(M_1=M(x)\), \(M_2=M(x+d)=M_1+(1-b)d\), and
\(E_i=\sqrt{(pc)^2+M_i^2}\). Rationalizing the radical difference gives
the exact finite rate
\[
\frac{H(p,x+d)-H(p,x)}d
=b+(1-b)\frac{M_1+M_2}{E_1+E_2}.
\]
It is the average of \(\partial_x H=b+(1-b)M/E\) across the gap, and is
bounded by the two endpoint derivatives because \(M/E\) is increasing in
positive M. The group velocity is \(v_g=\partial_pH=pc^2/E\). For b<1 and p>0,
increasing x increases M and strictly lowers \(v_g\); for b<1 and p<0 it increases
the signed velocity toward zero, while the speed magnitude decreases. At
p=0 both endpoint velocities vanish. At b=1 the velocities coincide at every p, as clarified in [R208/F04](../R208/F04.md).

For midpoint \(x_m=x+d/2\), \(M_m=M(x_m)\),
\(E_m=\sqrt{(pc)^2+M_m^2}\), the symmetric Taylor secant is
\[
\frac{\Delta H}{d}=b+(1-b)\frac{M_m}{E_m}
-\frac{(1-b)^3d^2M_m(pc)^2}{8E_m^5}+O(d^4).
\]
Indeed for \(f(M)=\sqrt{(pc)^2+M^2}\), \(f'''(M)=-3M(pc)^2/E^5\),
and the centered secant correction is \((1-b)^3d^2f'''/24\). The
remainder expansion is local for positive midpoint mass and gap small
relative to the energy scale. At b=1 the secant is exactly one; at p=0
the square-root difference is exactly \((1-b)d\), so again the secant is
one. At b=0 it is the relativistic square-root secant. As \(|p|c\) grows
with fixed masses, both endpoint derivatives and the secant tend toward b.
As d tends to zero the secant tends to the midpoint derivative.

## T02 · Matched-speed plane-wave phase

For each internal state with rest-energy parameter \(M_i\), prescribe the
same nonzero speed \(v\), \(|v|<c\), with
\(p_i=\gamma M_i v/c^2\), \(\gamma=(1-v^2/c^2)^{-1/2}\). The plane phase
along the carrier path \(x_{path}=vt\) is
\[
\varphi_i(t)=\hbar^{-1}(H_i t-p_i x_{path}),\quad
H_i=bx_i+\gamma M_i,\quad
\dot\varphi_i=\hbar^{-1}\left(bx_i+M_i/\gamma\right).
\]
For endpoints separated by \(d\), \(\Delta M=(1-b)d\), so the internal
phase-rate difference in energy units, divided by d, is
\[
\frac{(H_2-p_2v)-(H_1-p_1v)}d=b+\frac{1-b}{\gamma}.
\]
For b=0 this is \(1/\gamma\), the proper-time rate ratio; at rest it is
one, and b=1 it is also one at every speed. Full phase cycles divide the
angular phase by \(2\pi\); equivalently use \(h=2\pi\hbar\).

The two states have different momenta,
\(\Delta p=\gamma(1-b)d v/c^2\). A preparation that places them on the
same-speed branches must exchange this momentum with a support, field or
apparatus. This plane-wave comparison assumes that preparation and does not
derive its energy budget from the phase. It is not the fixed-momentum
secant above: each computes a different comparison. For b=1, \(M\) is
independent of x, so the two branches have the same momentum at matched
speed. Their phase-rate gap is the explicit \(d\) term, giving normalized
rate one.

## Verification

`carrier_check.py` verifies the exact secant, midpoint coefficient,
endpoint bounds and group-velocity signs symbolically. It checks the
matched-speed phase and momentum formulas, b=0/b=1/rest controls, cycles
conversion, and evaluates the phase difference both from \(H_i-p_iv\) and
from the proper-time expression at 50-digit precision. No upstream formula
or native walk dispersion is promoted to an empirical result.

Correction record: an initial symbolic check treated \(\gamma\) and \(v\)
as independent symbols, so it could not reduce \(\gamma(1-v^2/c^2)\) to
\(1/\gamma\). The check now substitutes \(\gamma=(1-v^2/c^2)^{-1/2}\)
and explicitly verifies \(\gamma^2(1-v^2/c^2)=1\). This is a symbolic
domain correction, not a change to the phase result.
