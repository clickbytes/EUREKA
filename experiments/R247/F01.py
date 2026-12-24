"""R247/F01: exact checks of the stationary route."""
from sympy import Function, Matrix, Rational as R, diff, exp, log, symbols, simplify, cos

x, y, kT = symbols("x y kT", positive=True)

def current(M, D, V, r):
    F = -Matrix([diff(V, x), diff(V, y)])
    return M * F * r - D * Matrix([diff(r, x), diff(r, y)])

def div(J):
    return simplify(diff(J[0], x) + diff(J[1], y))

V = x**2 + x * y + y**2 + x**4 / 4
r = exp(-V / kT)
# D = kT sym(M): stationary for any antisymmetric part, current circulates
a, b, c, h = symbols("a b c h", positive=True)
Ms = Matrix([[a, b], [b, c]])
M = Ms + Matrix([[0, h], [-h, 0]])
J = current(M, kT * Ms, V, r)
assert div(J) == 0 and simplify(J) != Matrix([0, 0])
# negative control: D != kT sym(M) is not stationary
assert div(current(M, 2 * kT * Ms, V, r)) != 0
# Fourier step: k.S.k vanishes on a null set only, unless sym(S)=0
k1, k2 = symbols("k1 k2")
Sm = Matrix([[1, 0], [0, -1]])
assert (Matrix([k1, k2]).T * Sm * Matrix([k1, k2]))[0].expand() != 0
# Boltzmann at another temperature: D = 2 kT M, zero current, density at 2T
assert simplify(current(Ms, 2 * kT * Ms, V, exp(-V / (2 * kT)))) == Matrix([0, 0])
# without normalizability: r = exp(x+y), S = diag(1,-1), one potential is not enough
rr = exp(x + y)
J = current(Matrix.eye(2), Matrix([[R(1, 2), 0], [0, R(3, 2)]]), -(x + y), rr)   # kT=1, S = M - D
assert div(J) == 0 and simplify(J) != Matrix([0, 0])
# torus version: periodic normalizable, but V depends on x+y only
g = 2 + cos(x + y)
J = current(Matrix.eye(2), Matrix([[R(1, 2), 0], [0, R(3, 2)]]), -log(g), g)
assert div(J) == 0 and simplify(J) != Matrix([0, 0])

# position dependence: Ito form with M = D/kT + D'/F (V = x^2/2, F = -x)
D = 1 + exp(-x**2)
F = -x
Mx = D / kT + 2 * exp(-x**2)
assert simplify(diff(D, x) / F - 2 * exp(-x**2)) == 0
rB = exp(-x**2 / (2 * kT))
assert simplify(rB * Mx * F - diff(D * rB, x) - rB * (Mx - D / kT) * F + rB * diff(D, x)) == 0
assert simplify(rB * (D / kT + diff(D, x) / F) * F - diff(D * rB, x)) == 0
assert simplify(D / kT + diff(D, x) / F - Mx) == 0 and simplify(Mx - D / kT) != 0

# position-dependent symmetric mobility in 2D: stationary Gaussian with current, kT M != D
G = exp(-(x**2 + y**2) / 2)
X, JX = Matrix([x, y]), Matrix([-y, x])
Sx = exp(-(x**2 + y**2)) * (JX * X.T + X * JX.T)     # kT M - D with kT = 1
J = current(Matrix.eye(2) + Sx, Matrix.eye(2), (x**2 + y**2) / 2, G)
assert div(J) == 0 and simplify(J) != Matrix([0, 0]) and Sx == Sx.T

# zero current does not fix the transverse part with one potential
Tx = exp(-(x**2 + y**2)) * JX * JX.T
J = current(Matrix.eye(2) + Tx, Matrix.eye(2), (x**2 + y**2) / 2, G)
assert simplify(J) == Matrix([0, 0]) and simplify(Tx) != Matrix.zeros(2, 2)
# the stationary state of countermodel 5 is special to its own potential
V2 = x**2 + y**2 / 2
assert div(current(Matrix.eye(2) + Sx, Matrix.eye(2), V2, exp(-V2))) != 0

# linearity of the drift: zero current with constant D forces u(F) = D F / kT
D0, F0 = symbols("D0 F0")
u = Function("u")
rlin = exp(F0 * x / kT)
assert simplify((u(F0) * rlin - D0 * diff(rlin, x)) / rlin - (u(F0) - D0 * F0 / kT)) == 0
# one kink potential leaves a cubic drift free
a0 = symbols("a0", positive=True)
cubic = lambda f: (D0 / kT) * f + f * (f**2 - a0**2)
assert simplify(cubic(a0) - D0 * a0 / kT) == 0 and simplify(cubic(-a0) + D0 * a0 / kT) == 0
assert simplify(cubic(2 * a0) - D0 * 2 * a0 / kT) != 0
print("PASS F01")
