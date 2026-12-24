"""R233/F04 exact checks: action against invariant structures."""
import sympy as sp

# obstructed law, state (x, y, vx, vy)
M = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, -1], [0, -1, 0, 0]])
x, y, a, b = z = sp.symbols('x y a b')
X, U, Y, W = x - b, a + y, y, b
J = sp.Matrix([X, U, Y, W]).jacobian(z)
S = sp.Matrix([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
Om = J.T*S*J
assert Om.det() != 0 and M.T*Om + Om*M == sp.zeros(4)
P = Om.inv()
assert abs(P[0, 1]) == 1            # {x,y} does not vanish
Hm = (U**2 + Y**2 + W**2)/2
zdot = M*sp.Matrix(z)
assert sp.expand(sum(Hm.diff(s)*zdot[i] for i, s in enumerate(z))) == 0
assert sp.expand(J*zdot - sp.Matrix([U, 0, W, -Y])) == sp.zeros(4, 1)

# no invariant constant form with {x,y}=0, i.e. Omega vanishing on velocity pairs
e = sp.symbols('e1:7')
K = sp.Matrix([[0, e[0], e[1], e[2]], [-e[0], 0, e[3], e[4]],
               [-e[1], -e[3], 0, 0], [-e[2], -e[4], 0, 0]])
sol = sp.solve(list(M.T*K + K*M), e, dict=True)[0]
assert sp.simplify(K.subs(sol).det()) == 0

# volume preserved, no symplectic form at the equilibrium
V = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-2, 0, 3, 0], [0, -5, 0, -3]])
assert V.trace() == 0
lam = sp.symbols('l')
cp = V.charpoly(lam).as_expr()
assert sp.expand(cp - cp.subs(lam, -lam)) != 0 and cp.subs(lam, 1) == 0 and cp.subs(lam, -1) != 0
W6 = sp.Matrix([[0, e[0], e[1], e[2]], [-e[0], 0, e[3], e[4]],
                [-e[1], -e[3], 0, e[5]], [-e[2], -e[4], -e[5], 0]])
sol = sp.solve(list(V.T*W6 + W6*V), e, dict=True)[0]
assert sp.simplify(W6.subs(sol).det()) == 0
t = sp.symbols('t')
q = sp.Function('q')(t)
for s, k in [(-3, 2), (3, 5)]:
    L = sp.exp(s*t)*(q.diff(t)**2/2 - k*q**2/2)
    E = L.diff(q.diff(t)).diff(t) - L.diff(q)
    assert sp.simplify(E*sp.exp(-s*t) - (q.diff(t, 2) + s*q.diff(t) + k*q)) == 0

# FR03 harmonic clock: singular Hessian in (P,J)
Pm, Jc, w0, Kc = sp.symbols('P J w0 K', positive=True)
H = sp.sqrt(w0**2*Jc**2 + Pm**2/Kc)
assert sp.simplify(sp.hessian(H, (Pm, Jc)).det()) == 0
print('PASS R233/F04')
