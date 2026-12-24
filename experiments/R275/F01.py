#!/usr/bin/env python
"""R275/F01: from linear evolution to an action. Exact checks."""
from sympy import (symbols, Function, diff, I, simplify, expand, factorial, binomial,
                   sqrt, Rational, exp, im, re, conjugate)
from sympy.calculus.euler import euler_equations

x, p, lam, t = symbols('x p lam t', real=True)

def star(f, g):
    """Weyl (Moyal) product for polynomials in x, p; the series terminates."""
    out = 0
    for n in range(0, 12):
        term = 0
        for k in range(n + 1):
            df = f if (n - k) == 0 else diff(f, x, n - k)
            df = df if k == 0 else diff(df, p, k)
            dg = g if k == 0 else diff(g, x, k)
            dg = dg if (n - k) == 0 else diff(dg, p, n - k)
            term += binomial(n, k) * (-1) ** k * df * dg
        out += (I * lam / 2) ** n / factorial(n) * term
    return expand(out)

def pb(a, H):
    return expand(diff(a, x) * diff(H, p) - diff(a, p) * diff(H, x))

# 1. (i/lam)[H,a] = {a,H} + O(lam^2)
H = p**2 / 2 + x**4 / 4
for a in (x, p, x * p, p**3, x**2 * p**3):
    rest = expand(I / lam * (star(H, a) - star(a, H)) - pb(a, H))
    assert rest.subs(lam, 0) == 0 and diff(rest, lam).subs(lam, 0) == 0
assert expand(I / lam * (star(H, p**3) - star(a := p**3, H)) - pb(p**3, H)) != 0  # control
# exact for quadratic H
Hq = p**2 / 2 + 3 * x**2 / 2 + x * p
assert expand(I / lam * (star(Hq, x**3 * p**2) - star(x**3 * p**2, Hq)) - pb(x**3 * p**2, Hq)) == 0

# 2. ordering changes the symbol only at O(lam)
xx_pp = star(star(x, x), star(p, p))          # x x p p
pxxp = star(star(p, star(x, x)), p)            # p x^2 p
d = expand(xx_pp - pxxp)
assert d != 0 and d.subs(lam, 0) == 0

# 3. the phase-space action has the canonical equations as Euler-Lagrange equations
X, P = Function('X')(t), Function('P')(t)
V = Function('V')
eqs = euler_equations(P * diff(X, t) - (P**2 / 2 + V(X, t)), [X, P], t)
got = {simplify(e.lhs) for e in eqs}
want = [-diff(P, t) - diff(V(X, t), X), diff(X, t) - P]
assert all(any(simplify(g - w) == 0 for g in got) for w in want)

# 4. no lambda is needed: the action in (x,k) with frequency w has rays dx/dt = dw/dk
K = Function('K')(t)
w = Function('w')
e1 = euler_equations(K * diff(X, t) - w(X, K), [K], t)[0].lhs
assert simplify(e1 - (diff(X, t) - diff(w(X, K), K))) == 0

# 5. WKB: leading order of the wave equation is Hamilton-Jacobi
S, A = Function('S')(x, t), Function('A')(x, t)
psi = A * exp(I * S / lam)
res = I * lam * diff(psi, t) - (-lam**2 / 2 * diff(psi, x, 2) + V(x, t) * psi)
res = expand(simplify(res * exp(-I * S / lam)))
assert simplify(res.subs(lam, 0) + A * (diff(S, t) + diff(S, x)**2 / 2 + V(x, t))) == 0
first = diff(res, lam).subs(lam, 0)  # transport equation
assert simplify(first - I * (diff(A, t) + diff(S, x) * diff(A, x) + A * diff(S, x, 2) / 2)) == 0

# 6. configuration-space Lagrangian needs d2H/dp2 != 0
v = symbols('v', real=True)
assert diff(p**2 / 2, p, 2) != 0 and diff(v * p, p, 2) == 0

# 7. amplitude action, two levels: EL of (i/2)(z* zdot - c.c.) - z* N z
a1, a2, b1, b2 = [Function(n)(t) for n in ('a1', 'a2', 'b1', 'b2')]  # z = a + i b
N11, N22, Nr, Ni = symbols('N11 N22 Nr Ni', real=True)
z = [a1 + I * b1, a2 + I * b2]
N = [[N11, Nr + I * Ni], [Nr - I * Ni, N22]]
zc = [a1 - I * b1, a2 - I * b2]
L = sum(I / 2 * (zc[j] * diff(z[j], t) - diff(zc[j], t) * z[j]) for j in range(2))
L -= sum(zc[j] * N[j][k] * z[k] for j in range(2) for k in range(2))
el = euler_equations(expand(L), [a1, b1, a2, b2], t)
lhs = [e.lhs for e in el]
for j in range(2):
    r = expand(I * diff(z[j], t) - sum(N[j][k] * z[k] for k in range(2)))
    combo = expand((lhs[2 * j] + I * lhs[2 * j + 1]) / 2)
    assert simplify(combo + r) == 0 or simplify(combo - r) == 0
# 8. p^2/2 + lam cos(x/lam): sup-norm close, derivatives not; resonance p = +1/2 <-> -1/2
from sympy import cos, sin, pi, Matrix
assert diff(lam * cos(x / lam), x, 2) == -cos(x / lam) / lam
freq = lambda n: lam * ((n + Rational(1, 2)) / lam)**2 / 2
assert simplify(freq(0) - freq(-1)) == 0 and simplify(freq(1) - freq(0) - 1 / lam) == 0
amp = Matrix([cos(t / 2), -I * sin(t / 2)])
Kc = Matrix([[0, Rational(1, 2)], [Rational(1, 2), 0]])
assert simplify(I * amp.diff(t) - Kc * amp) == Matrix([0, 0])
assert (Rational(1, 2) * (cos(t / 2)**2 - sin(t / 2)**2)).subs(t, pi) == -Rational(1, 2)
# detuning at momentum p is (p - 1/2)/lam: only a window of width ~lam is resonant
kk = symbols('kk', real=True)
det = lam * kk**2 / 2 - lam * (kk - 1 / lam)**2 / 2
assert simplify(det.subs(kk, p / lam) - (p - Rational(1, 2)) / lam) == 0
# 9. bound for the means: for linear observables the symbol calculus is exact
Hn = p**4 + x**3 * p**2 + x**4
# for a linear observable (i/lam)[H,x] = dH/dp with no correction, for any polynomial H
assert expand(I / lam * (star(Hn, x) - star(x, Hn)) - diff(Hn, p)) == 0
quad = p**2 / 2 + x * p + x**2
assert expand(I / lam * (star(quad, x) - star(x, quad)) - diff(quad, p)) == 0
gg = x**3 * p**2 + p**3
for wl in (x, p):
    bracket = diff(gg, x) * diff(wl, p) - diff(gg, p) * diff(wl, x)
    assert expand(star(gg, wl) - gg * wl - I * lam / 2 * bracket) == 0
print('PASS F01')
