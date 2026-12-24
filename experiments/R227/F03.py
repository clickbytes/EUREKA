import sympy as sp

r, a, k, q = sp.symbols('r a k q', positive=True)
s = sp.symbols('s')

def shell3(V):
    # D=3 exterior or interior shell mean: (1/(2 a r)) * int d V(d) dd
    F = sp.integrate(sp.expand(V(s)*s), s)
    return lambda lo, hi: (F.subs(s, hi) - F.subs(s, lo))/(2*a*r)

def zero(e):
    return sp.simplify(sp.expand(e.rewrite(sp.exp))) == 0

# strict family
al, B = sp.symbols('alpha B')
mean = shell3(lambda t: al*t**2 + B/t)(r-a, r+a)
assert sp.simplify(mean - (al*r**2 + B/r) - al*a**2) == 0

# Yukawa branch, rescaled
for sign in (1, -1):
    F = lambda t: sp.exp(sign*k*t)/(sign*k)
    mean = (F(r+a) - F(r-a))/(2*a*r)
    lam = sp.sinh(k*a)/(k*a)
    assert zero(mean - lam*sp.exp(sign*k*r)/r)
    assert not zero(mean - sp.exp(sign*k*r)/r)  # negative control: not strict

# oscillatory branch
for fun, anti in ((sp.cos, sp.sin), (sp.sin, lambda x: -sp.cos(x))):
    mean = (anti(q*(r+a)) - anti(q*(r-a)))/(2*a*r*q)
    assert sp.simplify(sp.expand_trig(mean - sp.sin(q*a)/(q*a)*fun(q*r)/r)) == 0

# negative control: 1/r^2 has no shell property
mean = shell3(lambda t: t**-2)(r-a, r+a)
det = sp.Matrix([[sp.Rational(1, v*v), 1, mean.subs({a: 1, r: v})] for v in (2, 3, 4)]).det()
assert abs(sp.N(det, 30)) > sp.Float('1e-6')

# general D: Laplacian and regular series for lambda
for D in range(2, 7):
    L = lambda f, x: sp.diff(f, x, 2) + (D-1)/x*sp.diff(f, x)
    harm = sp.log(r) if D == 2 else r**(2-D)
    assert sp.simplify(L(harm, r)) == 0
    assert sp.simplify(L(r**2/(2*D), r)) == 1
    N = 8
    j = sum((k*a**2/4)**n*sp.gamma(sp.Rational(D, 2))/(sp.factorial(n)*sp.gamma(sp.Rational(D, 2)+n)) for n in range(N))
    res = sp.expand(sp.simplify(L(j, a) - k*j))
    assert all(res.coeff(a, p) == 0 for p in range(0, 2*N-2))
    assert res != 0  # truncation term remains

# interior: D=3
for V, const in ((lambda t: 1/t, True), (lambda t: t**2, False), (lambda t: sp.exp(-t)/t, False)):
    P = sp.integrate(sp.expand(V(s)*s), s)
    inside = (P.subs(s, a+r) - P.subs(s, a-r))/(2*a*r)
    d = sp.simplify(sp.diff(inside, r))
    val = sp.N(d.subs({a: 2, r: 1}))
    assert (d == 0 or abs(val) < 1e-12) == const
print('F03 ok')
