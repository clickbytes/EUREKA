"""R262 F02: tensor identities in d = 2, 3, 4 and the coefficients."""
import sympy as sp

r = sp.Symbol("r", positive=True)
a = sp.Function("a")(r)
b = sp.Function("b")(r)
c = sp.Function("c")(r)


def test(d, A, B, C, helical=None):
    x = sp.symbols(f"x1:{d + 1}", real=True)
    R = sp.sqrt(sum(t**2 for t in x))
    n = [t/R for t in x]
    D = lambda i, j: int(i == j)
    T = {}
    for i in range(d):
        for j in range(d):
            for k in range(d):
                v = (A.subs(r, R)*n[i]*n[j]*n[k] + B.subs(r, R)*D(i, j)*n[k]
                     + C.subs(r, R)*(D(i, k)*n[j] + D(j, k)*n[i]))
                if helical is not None:
                    v += helical.subs(r, R)*sum(sp.LeviCivita(i + 1, k + 1, l + 1)*n[l]*n[j]
                                                + sp.LeviCivita(j + 1, k + 1, l + 1)*n[l]*n[i] for l in range(d))
                T[i, j, k] = v
    point = {x[0]: r}
    point.update({t: 0 for t in x[1:]})
    ev = lambda e: sp.simplify(e.subs(point).doit())
    div = lambda i, j: ev(sum(sp.diff(T[i, j, k], x[k]) for k in range(d)))
    return div, ev, T


for d in (2, 3, 4):
    # the trace condition A + dB + 2C = 0 and g = A + B + (d+1)C fix B and C from a = A + B + 2C
    B = sp.Function("B")(r)
    C = sp.Function("C")(r)
    Bs = sp.solve(a - B - 2*C + d*B + 2*C, B)[0]
    g_target = (r*a.diff(r) + (d + 1)*a)/2
    Cs = sp.solve(a - Bs - 2*C + Bs + (d + 1)*C - g_target, C)[0]
    div, ev, T = test(d, a - Bs - 2*Cs, Bs, Cs)
    for i in range(d):
        for j in range(d):
            assert div(i, j) == 0, (d, i, j)
    g = ev(sum(T[i, 0, i] for i in range(d)))
    assert sp.simplify(g - g_target) == 0 and sp.simplify(ev(T[0, 0, 0]) - a) == 0
    div_bad, _, _ = test(d, a - Bs - 2*Cs, Bs, 2*Cs)
    assert any(div_bad(i, i) != 0 for i in range(d))        # negative control

# helical term in d = 3: divergence free, invisible in a and g
h = sp.Function("h")(r)
div, ev, T = test(3, 0*r, 0*r, 0*r, helical=h)
assert all(div(i, j) == 0 for i in range(3) for j in range(3))
assert ev(T[0, 0, 0]) == 0 and ev(sum(T[i, 0, i] for i in range(3))) == 0
assert ev(T[1, 0, 2]) != 0 or ev(T[2, 0, 1]) != 0

s, I, eta = sp.symbols("s I eta", positive=True)
S_of = lambda d, DL: sp.simplify(3*sp.integrate(s**d*DL, (s, 0, r))/r**(d + 1))
for d, val in ((2, sp.Rational(3, 2)), (3, sp.Rational(4, 5)), (4, sp.Rational(1, 2))):
    assert S_of(d, -sp.Rational(4, d)*I*s) == -val*I*r
assert S_of(2, 2*I*s) == sp.Rational(3, 2)*I*r                  # inverse cascade
assert S_of(2, sp.integrate(eta*s**2*s, s)/s) == eta*r**3/8     # enstrophy range

# S2 relation gives the viscous term 6 nu S_LL'
L = sp.Function("L")(r)
nu = sp.Symbol("nu")
for d in (2, 3):
    S = 6*nu*L.diff(r)
    DL = (r*S.diff(r) + (d + 1)*S)/3
    assert sp.simplify(DL - 2*nu*(d*L + r*L.diff(r)).diff(r)) == 0

# sphere averages
th = sp.Symbol("theta")
avg3 = lambda f: sp.integrate(f.subs(sp.Symbol("c"), sp.cos(th))*sp.sin(th), (th, 0, sp.pi))/2
cs = sp.Symbol("c")
assert avg3((1 - cs**2)*cs**2) == sp.Rational(2, 15) and -6*sp.Rational(2, 15) == -sp.Rational(4, 5)
assert -12*avg3(cs**4) == -sp.Rational(12, 5) == 3*(-sp.Rational(4, 5))
phi = sp.Symbol("phi")
m4 = sp.integrate(sp.cos(phi)**4, (phi, 0, 2*sp.pi))/(2*sp.pi)
assert m4 == sp.Rational(3, 8) == sp.Rational(3, 2*4)
for d in (3, 4, 5):
    m22 = sp.Rational(1, d*(d + 2))                       # <n1^2 n3^2> on S^{d-1}
    assert -6*2*m22 == -sp.Rational(12, d*(d + 2))
assert -sp.Rational(12, 4*6) != -sp.Rational(4, 5)
# pointwise identity behind the sphere average, for any tensor symmetric in (i, j)
x = sp.symbols("x1:4", real=True)
R = sp.sqrt(sum(t**2 for t in x))
n = [t/R for t in x]
F = {(i, j, k): sp.Function(f"B{min(i, j)}{max(i, j)}{k}")(*x) for i in range(3) for j in range(3) for k in range(3)}
w = [sum(F[i, j, k]*n[i]*n[j] for i in range(3) for j in range(3)) for k in range(3)]
lhs = sum(sp.diff(w[k], x[k]) for k in range(3))
divF = sum(n[i]*n[j]*sp.diff(F[i, j, k], x[k]) for i in range(3) for j in range(3) for k in range(3))
a3 = sum(w[k]*n[k] for k in range(3))
g3 = sum(F[i, j, i]*n[j] for i in range(3) for j in range(3))
point = {x[0]: sp.Rational(1, 3), x[1]: sp.Rational(2, 3), x[2]: sp.Rational(2, 3)}   # R = 1
assert sp.simplify((lhs - divF - 2*(g3 - a3)/R).subs(point)) == 0
for d in (2, 3, 4):
    abar = sp.Function("abar")(r)
    gbar = sp.solve(sp.Eq((r**(d - 1)*abar).diff(r), 2*r**(d - 2)*(sp.Symbol("gb") - abar)), sp.Symbol("gb"))[0]
    Sbar = 6*abar
    assert sp.simplify(4*gbar - (r*Sbar.diff(r) + (d + 1)*Sbar)/3) == 0

# advective coefficient c: u = v/c
cc_, Iv = sp.symbols("c I_v", positive=True)
assert sp.simplify(-sp.Rational(4, 5)*Iv*r/cc_**3 + sp.Rational(4, 5)*(Iv/cc_**2)*r/cc_) == 0
assert (-sp.Rational(4, 5)*Iv/cc_**3 + sp.Rational(4, 5)*Iv/cc_**2).subs(cc_, 2) != 0
print("ok F02")
