"""Sharp scan exponents. Exact moments, direct finite sums, analytic constants."""
from fractions import Fraction as F
import sympy as sp

u = sp.symbols("u", positive=True)
gamma = 1/sp.sqrt(1-u**2)
assert sp.simplify(sp.diff(gamma,u,3)-3*u*(3+2*u*u)/(1-u*u)**sp.Rational(7,2)) == 0
h = lambda x: sp.sqrt(1-sp.Rational(x)**2)
def integrate(law, f):
    return sum(w*f(x) for x,w in law)


def moments(law):
    return tuple(integrate(law,lambda u: u**k) for k in (0,1,2))


def residual(m, q):
    assert m*m < q < m
    w = m*m/q
    return [(F(0),1-w),(q/m,w)]


def mix(law, other, a):
    return [(x,a*w) for x,w in law]+[(x,(1-a)*w) for x,w in other]


def pair(d):
    return [[(1-j*d, F(w,4)) for j,w in arm]
            for arm in ([(1,1),(3,3)], [(2,3),(4,1)])]


def scan(law, t):
    return integrate(law,lambda u:(u-t)*abs(u-t))


m,q = F(1,2),F(1,3)
g0 = integrate(residual(m,q),lambda x:1/h(x))
assert sp.simplify(g0-(1+3*(3/sp.sqrt(5)-1)/4)) == 0 and 1 < g0 < 2
print("minimum mean gamma", float(g0), "budget 1 rejected")
for n in (16,64,256,1024,4096):
    d=F(1,n)
    alpha=F(1,4*int(n**0.5))
    p,r=pair(d)
    assert moments(p)==moments(r)
    _,md,qd=moments(p)
    common=residual((m-alpha*md)/(1-alpha),(q-alpha*qd)/(1-alpha))
    laws=[mix(arm,common,alpha) for arm in (p,r)]
    for law in laws:
        assert moments(law)==(1,m,q) and all(0<=x<1 for x,_ in law)
        assert float(integrate(law,lambda x:1/h(x))) < 2
    delta=alpha*3*d*d/4
    t=1-F(5,2)*d
    assert abs(scan(laws[0],t)-scan(laws[1],t)) == delta
    gap=abs(float(integrate(laws[0],h)-integrate(laws[1],h)))
    assert 0<gap<=2**0.6*float(delta)**0.4
    print("d",d,"delta",delta,"gap/delta^(2/5)",gap/float(delta)**0.4)

# Fixed cap. Mix toward one endpoint law without changing its moments.
p,r=pair(F(1,8))
v=F(7,8)
assert max(x for x,w in p+r)==v
slope=None
for a in (F(1),F(1,2),F(1,100)):
    other=mix(p,r,a)
    assert moments(other)==moments(r)
    delta=3*a/256
    assert abs(scan(other,F(11,16))-scan(r,F(11,16)))==delta
    ratio=abs(float(integrate(other,h)-integrate(r,h)))/float(delta)
    assert 0<ratio<float((h(v)**-3-1)/4)
    if slope is not None:
        assert abs(ratio-slope)<1e-10
    slope=ratio
print("PASS capped linear witness, slope",slope)
