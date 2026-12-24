"""F01: conservation, the virial identity, and an exact fast-source witness."""
import sympy as sp
t, x, y, z = sp.symbols("t x y z", real=True)
X = [x, y, z]
f = [[None]*3 for _ in range(3)]
for i in range(3):
    for j in range(i, 3):
        f[i][j] = f[j][i] = sp.Function(f"f{i}{j}")(t, x, y, z)
# superpotential source, c = 1
T00 = sum(sp.diff(f[i][j], X[i], X[j]) for i in range(3) for j in range(3))
T0 = [-sum(sp.diff(f[i][j], t, X[j]) for j in range(3)) for i in range(3)]
T = [[sp.diff(f[i][j], t, 2) for j in range(3)] for i in range(3)]
assert sp.simplify(sp.diff(T00, t) + sum(sp.diff(T0[k], X[k]) for k in range(3))) == 0
for i in range(3):
    assert sp.simplify(sp.diff(T0[i], t) + sum(sp.diff(T[i][k], X[k]) for k in range(3))) == 0
# negative control: the density alone is not conserved
assert sp.simplify(sp.diff(T00, t)) != 0

# compact profile b = (1-r^2)^4 in the unit ball: exact moments
r2 = x*x + y*y + z*z
b = (1 - r2)**4
u = sp.Symbol("u")
def ball(poly):
    """Integral of a polynomial over the unit ball."""
    total = sp.S(0)
    for p, c in sp.Poly(sp.expand(poly), x, y, z).terms():
        if any(a % 2 for a in p):
            continue
        num = sp.prod([sp.factorial2(a-1) if a else 1 for a in p])
        deg = sum(p)
        total += c*4*sp.pi*num/sp.factorial2(deg+1)/(deg+3)
    return total
M = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"M{min(i,j)}{max(i,j)}"))
def quad(prof):
    rho = sum(M[i, j]*sp.diff(prof, X[i], X[j]) for i in range(3) for j in range(3))
    return sp.Matrix(3, 3, lambda i, j: ball(rho*X[i]*X[j])), ball(prof)
I, S = quad(b)
assert (I - 2*M*S).expand() == sp.zeros(3) and S > 0     # I_ij = 2 int f_ij
I, S = quad(z*b)
assert I == sp.zeros(3) and S == 0          # no mass quadrupole, no int T_ij
assert ball(z*z*b) > 0                      # ftilde = -i k_z int z^2 b + O(k^3)
# the density of the witness carries the factor (1-r^2)^2, so a dust can cover it
for i in range(3):
    for j in range(3):
        assert sp.rem(sp.Poly(sp.diff(z*b, X[i], X[j]), x, y, z), sp.Poly((1 - r2)**2, x, y, z)).is_zero
# TT part of M = xy-shear is non-zero for a direction with n_z != 0
n = sp.Matrix([0, sp.Rational(3, 5), sp.Rational(4, 5)])
P = sp.eye(3) - n*n.T
A = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
TT = P*A*P - P*(P*A).trace()/2
assert TT != sp.zeros(3) and n[2] != 0
print("PASS F01")
