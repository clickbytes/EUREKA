"""Exact shape identities and design arithmetic. No simulated acquisitions."""
from math import exp, expm1, log, log1p, sinh, tanh
from pathlib import Path
import sympy as sy

s, q, u, t, B = sy.symbols("s q u t B", positive=True)
f = s * sy.exp(-q / s)
fp = f.diff(s)
g = fp * fp.diff(s)
F = -q**2 * (q**2 + 4*q*s + 6*s**2) / (2*s**4 * (q+s)**2)


def schwarz(y):
    d = y.diff(s)
    r = sy.factor(d.diff(s) / d)
    return sy.factor(r.diff(s) - r**2 / 2)


assert sy.simplify(schwarz(f) - F) == 0
assert sy.simplify(schwarz(sy.exp(B*f)) - F + (B*fp)**2 / 2) == 0
P = 24 + 36*t + 36*t**2 + 19*t**3 + 4*t**4
kernel = u*sy.exp(2*q/s)/(q**2*s*(s+q)) * (P/(1+t)**4).subs(t, u/s)
assert sy.simplify(F.diff(s, q).subs(q, u) / g - kernel) == 0
assert sy.factor(1 + 2*t - 4*t/(1+t) - (1-t+2*t*t)/(1+t)) == 0
assert sy.discriminant(1-t+2*t**2, t) < 0
assert F.diff(s).subs({q: 1, s: 2}) == sy.Rational(5, 24)
assert F.subs({q: 2, s: 1}) == -4
ratio = sy.factor((s**2*F.diff(s)/g).subs(q, t*s))
assert sy.simplify(ratio.diff(t) - 2*(t*t+3*t+4)*(2*t*t+4*t-1)
                   * sy.exp(2*t)/(1+t)**5) == 0
assert sy.simplify(ratio.subs(t, sy.Rational(1, 2))/4 - 10*sy.E/9) == 0
print("P188 exponential Schwarzian, mixed kernel and positive slope bound PASS")

a, b, c, d, e = sy.symbols("a b c d e")
steps = sy.symbols("d0:4", positive=True)
points = dict(zip([a, b, c, d, e], [sum(steps[:i]) for i in range(5)]))
T = sy.log((d-a)*(c-b)*(e-c)/((e-b)*(d-c)*(c-a)))
for i, v in enumerate(points):
    assert sy.factor((-1)**i*T.diff(v).subs(points)).is_positive
M = sinh(.9)/.9
gap = .2*.5*.01*1e-8*3*exp(-2)
for k in (4, 3):
    L = (5/36)*.2**3/(6*M**k)
    rho = -expm1(-L/12)/2 if k == 4 else tanh(L/4)/2
    cost = rho * gap/(1+2*rho)
    assert cost > (1.85e-17 if k == 4 else 6.3338e-17)
    print("D5-04 power, lower bound, relative budget, absolute budget", k, L, rho, cost)


def proton(width, fraction):
    p1, p2, p3 = 1.9025-width, 1+width, .54875-width
    o = fraction * p2
    return log((p1-o)/(p2-o))/log((p1-o)/(p3-o))


h1 = (2*exp(-.5)-exp(-1))/(3*exp(-1/3)-exp(-1))
lo, hi = proton(.01, .1117), proton(-.01, .0833)
assert proton(.015, .1117) < h1 < lo < .5 < hi
print("D6-01 H1, low and high, adverse low", h1, lo, hi, proton(.015, .1117))
radius = 6371000
eps = .005/(radius+.005)
floor = radius*1.09e-16*eps**2 * exp(1-1/(1-eps))/(2*(1+eps)**3)
assert 2.673e-29 < floor/8 < 2.674e-29
print("D2-02 rounded anomaly, printed error, hypothetical price",
      12.4/10.9-1, 2.6/10.9, floor/8)
slope = 2*(-63752/21419-11438/22961)


def profile(x):
    return x*exp(-1/x)


w = -log1p(-.01)
j0 = log(.202/.198) + .025 + 2*w
jq = log((profile(1.999)-profile(1.801))/(profile(1.201)-profile(.999))) - .025 - 2*w
assert -6.95 < slope < -6.94 and j0 < .065102 < .08 < .094976 < jq
print("D5-03 optical slope, observed J upper inverse, lower finite", slope, j0, jq)
for name in ("P188", "D6-01", "D5-04", "D2-02", "D5-03"):
    note = Path(__file__).with_name(name + ".md").read_text()
    assert all(f"L{i}" in note for i in range(11)), name
print("PASS R598 five dossiers. No experimental or owner decision.")
