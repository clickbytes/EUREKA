"""R234/F01: exact checks for time evolution."""
import sympy as sp

t, s, g, b, x = sp.symbols("t s g b x", real=True)
# Hermitian generator gives a unitary group obeying i dpsi/dt = G psi
G = sp.Matrix([[1, 1 - sp.I], [1 + sp.I, 2]])
U = (-sp.I * G * t).exp()
assert sp.simplify(U * U.subs(t, -t) - sp.eye(2)) == sp.zeros(2)
assert sp.simplify(sp.I * U.diff(t) - G * U) == sp.zeros(2)
assert max(abs(e) for e in (U.H * U - sp.eye(2)).subs(t, sp.Rational(7, 3)).evalf(30)) < 1e-25
# one conserved density is not norm preservation
V = sp.diag(1, sp.exp(-t))
assert (V * sp.Matrix([1, 0])).norm() == 1
assert sp.simplify((V * sp.Matrix([0, 1])).norm().subs(t, 1) - 1) != 0

# nonlinear norm-preserving group (two-site form)
def flow(tau, psi):
    return [z * sp.exp(sp.I * b * tau * sp.log(z * sp.conjugate(z))) for z in psi]

psi = [sp.Rational(3, 5), sp.Rational(4, 5) * sp.I]
for z, w in zip(psi, flow(t, psi)):
    assert sp.simplify(w * sp.conjugate(w) - z * sp.conjugate(z)) == 0
for a, c in zip(flow(t, flow(s, psi)), flow(t + s, psi)):
    assert sp.simplify(sp.expand_complex(a - c)) == 0
# negative control: not linear
lhs = flow(1, [2 * z for z in psi])[0]
rhs = 2 * flow(1, psi)[0]
assert abs((lhs - rhs).subs(b, 1).evalf()) > 0.1

# right shift: deficiency indices (1,0) on the half line
assert sp.simplify(-sp.I * sp.diff(sp.exp(-x), x) - sp.I * sp.exp(-x)) == 0
assert sp.simplify(-sp.I * sp.diff(sp.exp(x), x) + sp.I * sp.exp(x)) == 0
assert sp.integrate(sp.exp(-2 * x), (x, 0, sp.oo)) == sp.Rational(1, 2)
assert sp.integrate(sp.exp(2 * x), (x, 0, sp.oo)) == sp.oo
print("PASS F01")
