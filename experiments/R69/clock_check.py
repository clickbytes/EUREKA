"""Exact controls for R69/T04 integrated clock-share transformations."""
import sympy as sp

r, b, T, tau, c = sp.symbols("r b T tau c", real=True)
a, d, blo, bhi = sp.symbols("a d blo bhi", real=True)
# Integrated local rate and inversion.
assert sp.simplify((b*T+(1-b)*tau)/T - (b+(1-b)*tau/T)) == 0
assert sp.simplify(((r+(1-r)*b)-b)/(1-b)-r) == 0
assert sp.simplify((r+(1-r)*((c-r)/(1-r)))-c) == 0
# Known share interval readout inversion, b<1.
lo = (a-b)/(1-b)
hi = (d-b)/(1-b)
assert sp.simplify((lo+(1-lo)*b)-a) == 0
assert sp.simplify((hi+(1-hi)*b)-d) == 0
# Unknown shares fill exactly [r,1].
assert sp.simplify((r+(1-r)*0)-r) == 0
assert sp.simplify((r+(1-r)*1)-1) == 0
# Rest and special shares.
assert sp.simplify((b*T+(1-b)*T)-T) == 0
assert sp.simplify((0*T+(1-0)*tau)-tau) == 0
assert sp.simplify((1*T+(1-1)*tau)-T) == 0
# Low-speed expansion of proper-time ratio.
eps = sp.symbols("eps", real=True)
assert sp.series(sp.sqrt(1-eps**2), eps, 0, 5).removeO() == 1-eps**2/2-eps**4/8
# Exact illustrative unknown-share range: r in [3/5,4/5], readouts 9/10, 7/10.
Rlo, Rhi = sp.Rational(3,5), sp.Rational(4,5)
readouts = [sp.Rational(9,10),sp.Rational(7,10)]
sharp_hi = min([Rhi]+readouts)
assert sharp_hi == sp.Rational(7,10)
for rv in [Rlo, sp.Rational(13,20), sharp_hi]:
    shares=[(ci-rv)/(1-rv) for ci in readouts]
    assert all(0 <= bi <= 1 for bi in shares)
    assert all(sp.simplify(rv+(1-rv)*bi-ci)==0 for bi,ci in zip(shares,readouts))
# Known b=1 requires c=1 but contains no information about r.
assert sp.simplify(1+(1-1)*r-1) == 0
assert sp.simplify((1+(1-1)*Rlo)-(1+(1-1)*Rhi)) == 0
print("PASS R69/T04 integrated shares, inversions, interval and degeneracy controls")
