"""Sharp endpoint exponent controls. Coordinates are normalized and dimensionless."""
from fractions import Fraction as F
import sympy as sp

x, r = sp.symbols("x r", positive=True)
h = sp.sqrt(1+r-x*x)
d3 = sp.diff(h, x, 3)
assert sp.simplify(d3+3*(1+r)*x/h**5) == 0
assert sp.simplify(sp.diff(h,x,2).subs(x,0)-sp.diff(h,x,2).subs(x,1)
                   - ((1+r)/r**sp.Rational(3,2)-1/sp.sqrt(1+r))) == 0
print("PASS signed third derivative and L1 identity")

weights = [F(i,4) for i in [1,-3,3,-1]]
limit = (1-3*sp.sqrt(2)+3*sp.sqrt(3)-2)*sp.sqrt(2)/4
assert limit < 0
print("limit contrast / sqrt(d)", float(abs(limit)))


def scan(points, t):
    return sum(w*(u-t)*abs(u-t) for w,u in zip(weights,points))


def supremum(points):
    candidates = sorted([F(0), F(1), *points])
    for a,b in zip(candidates, candidates[1:]):
        signed = [w if u>b or u==b else -w for w,u in zip(weights,points)]
        if sum(signed):
            vertex = sum(w*u for w,u in zip(signed,points))/sum(signed)
            if a < vertex < b:
                candidates.append(vertex)
    return max(abs(scan(points,t)) for t in candidates)


for n in (8,16,64,256,1024):
    d = F(1,n)
    pts = [1-d*j for j in range(1,5)]
    assert all(0<u<1 for u in pts)
    for k in range(3):
        assert sum(w*u**k for w,u in zip(weights,pts)) == 0
    delta = supremum(pts)
    assert delta == 3*d*d/4
    gap = abs(sum(w*sp.sqrt(1-u*u) for w,u in zip(weights,pts)))
    assert 0 < gap <= 1.5*float(delta)**0.25
    # Match the same first two moments at every scale with a shared component.
    alpha = F(1,16)
    for sign in (-1,1):
        m, q = (sum(max(0,sign*w)*u**k for w,u in zip(weights,pts)) for k in (1,2))
        a, b = (F(1,2)-alpha*m)/(1-alpha), (F(1,3)-alpha*q)/(1-alpha)
        assert a*a < b < a
        u,w = b/a,a*a/b
        assert u<1 and 0<w<1
        assert alpha*m+(1-alpha)*w*u == F(1,2)
        assert alpha*q+(1-alpha)*w*u*u == F(1,3)
    print("d", d, "delta", delta, "contrast / sqrt(d)", float(gap/sp.sqrt(d)))
# A zero-variance law is a singleton. Identical atoms cancel everywhere.
assert supremum([F(1,2)]*4) == 0
print("PASS exact extrema, fixed moments and zero-scan control")
