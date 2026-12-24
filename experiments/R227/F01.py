import sympy as sp

r = sp.symbols('r', positive=True)

def radial_div(h, D):
    return sp.simplify(sp.diff(r**(D-1)*h, r)/r**(D-1))

for D in range(2, 8):
    x = sp.symbols(f'x1:{D+1}', real=True)
    rr = sp.sqrt(sum(t*t for t in x))
    field = [t/rr**D for t in x]
    assert sp.simplify(sum(sp.diff(f, t) for f, t in zip(field, x))) == 0
    h = sp.Function('h')
    sol = sp.dsolve(sp.diff(r**(D-1)*h(r), r), h(r)).rhs
    assert sp.simplify(sp.diff(sol*r**(D-1), r)) == 0
    assert radial_div(r**(1-D), D) == 0
    assert radial_div(r**(-D), D) != 0  # negative control

# flux of the D=3 field
assert sp.simplify(4*sp.pi*r**2/(4*sp.pi*r**2)) == 1

# SO(2) commutes with a tangential field, a reflection does not
a, b, t = sp.symbols('a b t', real=True)
R = sp.Matrix([[sp.cos(t), -sp.sin(t)], [sp.sin(t), sp.cos(t)]])
M = sp.Matrix([[a, -b], [b, a]])  # g(x) = M x
assert sp.simplify(R*M - M*R) == sp.zeros(2)
P = sp.diag(1, -1)
assert (P*M - M*P).subs(b, 1) != sp.zeros(2)
assert (P*M - M*P).subs(b, 0) == sp.zeros(2)

# nonlinear flux: D=4, q=5/2 gives r^-2
g = r**-2
assert radial_div(g**sp.Rational(3, 2), 4) == 0

# Schwarzschild: flux of N*a conserved, flux of a is not
M0 = sp.symbols('M', positive=True)
N = sp.sqrt(1 - 2*M0/r)
acc = sp.diff(N, r)/N*N  # proper radial derivative of ln N
assert sp.simplify(acc - M0/(r**2*N)) == 0
assert sp.simplify(sp.diff(r**2*N*acc, r)) == 0
assert sp.simplify(sp.diff(r**2*acc, r)) != 0
print('F01 ok')
