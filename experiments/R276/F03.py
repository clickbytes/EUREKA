"""R276/F03 exact checks: stored energy and fields."""
import sympy as sp

t, V, m, k, q, d1 = sp.symbols('t V m k q d1')
x = sp.Function('x')(t)
v = x.diff(t)
U = k*x**2/2
acc = {x.diff(t, 2): -k*x/m}
# fixed potential: energy holds in S, not in frame V
E = m*(v-V)**2/2 + U
r = sp.expand(E.diff(t).subs(acc))
assert sp.simplify(r - V*k*x) == 0 and r != 0
assert sp.simplify(r + V*(m*v).diff(t).subs(acc)) == 0
# store with momentum -mv: conserved in every frame
E2 = E - V*(-m*v)
assert sp.simplify(E2.diff(t).subs(acc)) == 0
assert sp.expand(E2 - (m*v**2/2 + U + m*V**2/2)) == 0
# two kicks
sols = sp.solve([d1 - q*sp.Rational(1, 5), d1 - q*sp.Rational(2, 5)], [d1, q], dict=True)
assert sols == [{d1: 0, q: 0}]
assert sp.solve([d1 - q*sp.Rational(1, 5)], [d1], dict=True)[0][d1] != 0  # one frame is not enough
# local balance rank, d=1..3
for d in range(1, 4):
    w = sp.Rational(3, 5); g = sp.Rational(5, 4)
    rows = [[1] + [0]*d] + [[g] + [-g*w if i == j else 0 for j in range(d)] for i in range(d)]
    M = sp.Matrix(rows)
    assert M.rank() == d+1 and M[:-1, :].rank() == d
    f = sp.Matrix([0, 1] + [0]*(d-1))
    assert (M*f)[0] == 0 and any((M*f))
# cosine kinetic energy: conserved in every frame, velocity sum grows
assert sp.simplify(sp.expand_trig((1-sp.cos(t-V)) + (1-sp.cos(t+sp.pi-V)) - 2)) == 0
assert sp.diff(t + (t+sp.pi), t) == 2
assert sp.simplify(((t-V)**2/2 + (t+sp.pi-V)**2/2).diff(t)) != 0  # negative control
# LTN broken: contact collision of gamma^2 bodies, rank-3 current
u = lambda y: sp.Matrix([(y+1)/(2*sp.sqrt(y)), (y-1)/(2*sp.sqrt(y))])
T = lambda ys: sum((u(y)*u(y).T for y in ys), sp.zeros(2))
assert sp.simplify(T([3, 3, 12]) - T([2, 8, 8])) == sp.zeros(2)
assert sp.simplify(sum((u(y)[1] for y in [3, 3, 12]), 0) - sum((u(y)[1] for y in [2, 8, 8]), 0)) != 0
# NFI broken
x = sp.symbols('x')
T00, T10 = -t*sp.sech(x)**2, sp.tanh(x)
assert sp.simplify(T00.diff(t) + T10.diff(x)) == 0
assert sp.simplify(sp.tanh(x).diff(x) - sp.sech(x)**2) == 0  # antiderivative; integral = 2
assert sp.limit(T10, x, sp.oo) - sp.limit(T10, x, -sp.oo) == 2
# masses need not be constant: the V^2 term gives dM/dt = 0
M, Pm, En = [sp.Function(n)(t) for n in ('M', 'P', 'E')]
poly = sp.Poly((En - V*Pm + V**2*M/2).diff(t), V)
assert set(poly.coeffs()) == {En.diff(t), -Pm.diff(t), M.diff(t)/2}
print('PASS F03')
