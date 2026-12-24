"""R236/F01 orbits: exact checks."""
from sympy import (Rational, besselk, cosh, diff, exp, limit, log, oo,
                   pi, simplify, sinh, sqrt, symbols, tanh, expand, N)

r, L, C, x, u, mu, b = symbols("r L C x u mu b", positive=True)


def V(D):
    U = C*log(r) if D == 2 else -C/((D-2)*r**(D-2))
    return L**2/(2*r**2) + U


# circle: L^2 = C r^(4-D), V'' = (4-D) C / r^D
for D in range(2, 10):
    v = V(D)
    L2 = C*r**(4-D)
    assert simplify(diff(v, r).subs(L, sqrt(L2))) == 0
    assert simplify(diff(v, r, 2).subs(L, sqrt(L2)) - (4-D)*C/r**D) == 0
stable = [D for D in range(2, 10) if 4-D > 0]
escape = [D for D in range(2, 10) if (V(D).subs(L, 1).subs(C, 1)).limit(r, oo) == 0]
assert stable == [2, 3] and escape == list(range(3, 10))
assert set(stable) & set(escape) == {3}
# apsidal angle pi/sqrt(4-D): irrational in D=2
assert (pi/sqrt(4-2)/pi).is_rational is False and (pi/sqrt(4-3)/pi).is_rational

# H^2: every circle stable, U -> 0
v = L**2/(2*sinh(r)**2) + C*log(tanh(r/2))
L2 = C*sinh(r)**2/cosh(r)
d1 = diff(v, r).subs(L, sqrt(L2))
d2 = diff(v, r, 2).subs(L, sqrt(L2))
claim = C*(cosh(r)**2+1)/(cosh(r)*sinh(r)**2)
assert simplify(d1.rewrite(exp)) == 0
assert simplify((d2-claim).rewrite(exp)) == 0
assert limit(log(tanh(r/2)), r, oo) == 0

# Yukawa: 3 + r f'/f = 4-D - x K_nu/K_{nu+1}
for D in range(2, 8):
    nu = Rational(D-2, 2)
    f = x**(-nu)*besselk(nu+1, x)
    expr = 3 + x*diff(f, x)/f - (4-D - x*besselk(nu, x)/besselk(nu+1, x))
    for at in (Rational(1, 3), 2, 7):
        assert abs(N(expr.subs(x, at), 40)) < 1e-30
f3 = (1+x)*exp(-x)/x**2
assert simplify(3 + x*diff(f3, x)/f3 - (1+x-x**2)/(1+x)) == 0
golden = (1+sqrt(5))/2
assert simplify(1+golden-golden**2) == 0
# D=2: stable for small x, unstable for large x
g2 = lambda a: 2 - a*besselk(0, a)/besselk(1, a)
assert N(g2(Rational(1, 100))) > 0 and N(g2(10)) < 0

# ball interior in any D: oscillator, V'' = 4k
k, q = symbols("k q", positive=True)
v = q**2/(2*r**2) + k*r**2/2
assert simplify(diff(v, r, 2).subs(q, sqrt(k)*r**2) - 4*k) == 0

# D=4 core
A = symbols("A", positive=True)  # A = C - L^2
v = -A/(2*r**2) + b/r**4
r0 = sqrt(4*b/A)
assert simplify(diff(v, r).subs(r, r0)) == 0
assert simplify(v.subs(r, r0) + A**2/(16*b)) == 0
assert simplify(diff(v, r, 2).subs(r, r0)).is_positive

# nonlinear flux |g|^(1/2) g in D=4 gives r^-2
g = r**-2
assert simplify(diff(r**3*g**Rational(3, 2), r)) == 0

# Tangherlini exterior
for D in range(3, 9):
    V2 = (1-mu*u**(D-2))*(1+L**2*u**2)
    br = 2*L**2 - (D-2)*mu*u**(D-4) - D*mu*L**2*u**(D-2)
    assert expand(diff(V2, u) - u*br) == 0
    if D >= 4:
        assert diff(br, u).subs({u: 1, mu: 1, L: 1}) < 0
        assert all(t.as_coeff_Mul()[0] < 0 for t in expand(diff(br, u)).as_ordered_terms())
# negative control: in D=3 the bracket is not monotone
br3 = 2*L**2 - mu/u - 3*mu*L**2*u
assert diff(br3, u).subs({mu: 1, L: 1, u: Rational(1, 2)}) > 0

# special relativity, D>=4: u[1/W - a u^(D-4)]
m, a = symbols("m a", positive=True)
for D in range(3, 8):
    W = sqrt(m**2+u**2)
    E = W - a*u**(D-2)
    assert simplify(diff(E, u) - u*(1/W - a*(D-2)*u**(D-4))) == 0
print("PASS R236 F01")
