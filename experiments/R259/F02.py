"""R259/F02: which changes of fluxes and forces keep the equality."""
from sympy import Matrix, symbols, simplify, solve, zeros, cos, sin, integrate, diff

l = Matrix(2, 2, symbols('a b b d'))
M = Matrix(2, 2, symbols('m0:4'))
Lp = M * l * M.T
assert (Lp - Lp.T).expand() == zeros(2)

# J' = R J + W X, X' = Q X with the same J.X for all J, X.
Q = Matrix([[2, 1], [1, 1]])
w = symbols('w')
W = Q.T.inv() * Matrix([[0, w], [-w, 0]])        # Q^T W antisymmetric
Rm = Q.T.inv()
J = Matrix(symbols('j1 j2')); X = Matrix(symbols('x1 x2'))
assert simplify(((Rm * J + W * X).T * Q * X - J.T * X)[0]) == 0
Lnew = (Rm * l + W) * Q.inv()
asym = simplify(Lnew - Lnew.T)
assert asym != zeros(2) and solve(asym, w) == {w: 0}

# Keeping every symmetric L symmetric: N L = L N^T for all symmetric L forces N = c.
n_ = symbols('n0:4'); Nm = Matrix(2, 2, n_)
eqs = []
for base_ in (Matrix([[1, 0], [0, 0]]), Matrix([[0, 1], [1, 0]]), Matrix([[0, 0], [0, 1]])):
    eqs += list(Nm * base_ - base_ * Nm.T)
assert solve(eqs, n_, dict=True) == [{n_[0]: n_[3], n_[1]: 0, n_[2]: 0}]

# Thermoelectric: (U, N) to (heat, N).
mu, T, e, dT, dmu = symbols('mu T e dT dmu')
LUU, LUN, LNN = symbols('LUU LUN LNN')
L = Matrix([[LUU, LUN], [LUN, LNN]])
A = Matrix([[1, -mu], [0, 1]])
Xc = Matrix([-dT / T**2, -dmu / T + mu * dT / T**2])   # (X_U, X_N)
Xq = A.T.inv() * Xc
assert simplify(Xq - Matrix([-dT / T**2, -dmu / T])) == zeros(2, 1)
Lq = (A * L * A.T).expand()
assert Lq[0, 1] == Lq[1, 0]
seeb = Lq[1, 0] / (e * T * Lq[1, 1])
pelt = Lq[0, 1] / (e * Lq[1, 1])
assert simplify(pelt - T * seeb) == 0
assert simplify(LUN / (e * LNN) - T * seeb - mu / e) == 0     # energy current: wrong heat
Jq = Lq * Xq
JU = Matrix([Jq[0] + mu * Jq[1], Jq[1]])
mixed = JU.jacobian(Matrix([dT, dmu])) * Matrix([[-T**2, 0], [0, -T]])
assert simplify(mixed[0, 1] - mixed[1, 0]) != 0  # energy current with heat forces

# Divergence-free heat current c z x grad T: no entropy production, no balance change.
x, y, c = symbols('x y c')
from sympy import Function
Tf = Function('T')(x, y)
jx, jy = -c * diff(Tf, y), c * diff(Tf, x)
assert simplify(diff(jx, x) + diff(jy, y)) == 0
assert simplify(jx * diff(1 / Tf, x) + jy * diff(1 / Tf, y)) == 0

# Second law: only the symmetric part enters; instantaneous L(t) can be negative.
a, b, cc, d, x1, x2 = symbols('a b cc d x1 x2')
G = Matrix([[a, b], [cc, d]]); v = Matrix([x1, x2])
assert (v.T * G * v - v.T * ((G + G.T) / 2) * v)[0].expand() == 0
t = symbols('t')
Lt = -diff(cos(t), t)                            # oscillator, C = cos t, k = 1
assert Lt.subs(t, 3 * 3.14159265 / 2) < 0 < Lt.subs(t, 1)
assert simplify(integrate(Lt, (t, 0, x1)) - (1 - cos(x1))) == 0
print("ok F02")
