"""R259/F03: magnetic field: Drude model, isotropic Hall-Nernst, scattering."""
from sympy import Matrix, symbols, simplify, zeros, eye, Rational as R, I, sqrt, exp, expand

g, o, m, kT, t = symbols('gamma omega m kT t', positive=True)
drag = Matrix([[g, -o], [o, g]]) * m
mu = drag.inv()
assert simplify(mu - mu.subs(o, -o).T) == zeros(2)
assert simplify(mu[0, 1] - mu[1, 0]) != 0
F = Matrix(symbols('f1 f2', real=True))
assert simplify((F.T * mu * F)[0] - g * (F.T * F)[0] / (m * (g**2 + o**2))) == 0
# Velocity correlation (kT/m) exp(-t drag/m) and its integral.
from sympy import cos, sin, integrate, oo
Cv = kT / m * exp(-g * t) * Matrix([[cos(o * t), sin(o * t)], [-sin(o * t), cos(o * t)]])
assert simplify(Cv.diff(t) + drag / m * Cv) == zeros(2)
a, b = symbols('a b', positive=True)
ic = integrate(exp(-2 * t) * cos(3 * t), (t, 0, oo)); isn = integrate(exp(-2 * t) * sin(3 * t), (t, 0, oo))
assert (ic, isn) == (R(2, 13), R(3, 13))
D = kT / m * Matrix([[g, o], [-o, g]]) / (g**2 + o**2)
assert simplify(D - kT * mu) == zeros(2)

# Isotropic plane: L^{ab} = s_ab delta + h_ab eps, h odd in B.
eps = Matrix([[0, 1], [-1, 0]])
s = symbols('s0:4'); h = symbols('h0:4')
def big(sgn):
    out = zeros(4)
    for i in range(2):
        for j in range(2):
            out[2*i:2*i+2, 2*j:2*j+2] = s[2*i+j] * eye(2) + sgn * h[2*i+j] * eps
    return out
diffm = big(1) - big(-1).T
from sympy import solve
sol = solve(list(diffm), [s[2], h[2]], dict=True)
assert sol == [{s[2]: s[1], h[2]: h[1]}]         # Nernst-Ettingshausen relation
L = big(1).subs(sol[0])
assert L[0, 3] == h[1] and L[3, 0] == -h[1]      # not symmetric at fixed B

# Scattering. Unitary three-terminal circulator, and its field reverse.
P = Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])    # S_{21}=S_{32}=S_{13}=1
assert P.H * P == eye(3)
def T(S):
    return S.multiply_elementwise(S.conjugate())
assert T(P) == T(P.T).T and T(P) != T(P).T
# Two energies: circulator at E-mu = +1, total reflection at E-mu = -2.
w1, w2 = symbols('w1 w2', positive=True)         # thermal weights
data = [(1, w1, P), (-2, w2, eye(3))]
def Lnm(n, m_, field):
    return sum((w * e**(n + m_) * (eye(3) - T(S if field > 0 else S.T))
                for e, w, S in data), zeros(3))
for n in (0, 1):
    for k in (0, 1):
        assert Lnm(n, k, 1) == Lnm(k, n, -1).T
assert Lnm(0, 1, 1) == Lnm(1, 0, 1)              # same terminals: automatic
assert Lnm(0, 1, 1) != Lnm(1, 0, 1).T            # fixed field: fails
# A generic circulant with reflections, |S_21| != |S_12|.
om = R(-1, 2) + I * sqrt(3) / 2
lam = [1, -1, I]
cj = [expand(sum(lam[k] * om**(-j * k % 3) for k in range(3)) / 3) for j in range(3)]
S = Matrix(3, 3, lambda i, j: cj[(i - j) % 3])
assert (S.H * S - eye(3)).applyfunc(expand) == zeros(3)
t21, t12 = [expand(z * z.conjugate()) for z in (S[1, 0], S[0, 1])]
assert simplify(t21 - t12) != 0
# Two terminals: unitarity alone gives T12 = T21 (any unitary, here complex).
c, sn = R(3, 5), R(4, 5)
U = Matrix([[c, sn * I], [sn * I, c]]) * Matrix([[1, 0], [0, (5 + 12 * I) / 13]]) \
    * Matrix([[R(8, 17), -R(15, 17)], [R(15, 17), R(8, 17)]])
assert (U.H * U - eye(2)).applyfunc(simplify) == zeros(2)
assert simplify(T(U)[0, 1] - T(U)[1, 0]) == 0
print("ok F03")
