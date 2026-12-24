"""R256 F03: rotation and prestress."""
from sympy import Matrix, symbols, eye, zeros, diff, cos, sin, sqrt, simplify

d = symbols("d")
h = Matrix(2, 2, symbols("h0:4"))
I = eye(2)
s1, s2, s3, lam, mu, th = symbols("s1 s2 s3 lam mu th")
S0 = Matrix([[s1, s3], [s3, s2]])
F = I + d * h
E = (F.T * F - I) / 2
S = S0 + lam * E.trace() * I + 2 * mu * E
P = F * S
sig = P * F.T / F.det()
eps = (h + h.T) / 2
C_eps = lam * eps.trace() * I + 2 * mu * eps
def first(M):
    return M.applyfunc(lambda q: simplify(diff(q, d).subs(d, 0)))
assert (first(P) - (h * S0 + C_eps)).expand() == zeros(2)
assert (first(sig) - (C_eps + h * S0 + S0 * h.T - eps.trace() * S0)).expand() == zeros(2)
assert (sig - sig.T).applyfunc(simplify) == zeros(2)

# rotation dependence: omega S0 vanishes only for S0 = 0; commutator only for S0 isotropic
w = symbols("w")
om = Matrix([[0, -w], [w, 0]])
from sympy import solve
assert solve(list(om * S0 / w), [s1, s2, s3], dict=True) == [{s1: 0, s2: 0, s3: 0}]
assert solve(list((om * S0 - S0 * om) / w), [s1, s2, s3], dict=True) == [{s1: s2, s3: 0}]

# string from two springs stretched to half length a
y, k, L, a = symbols("y k L a", positive=True)
W = k * (sqrt(a**2 + y**2) - L) ** 2
assert simplify(diff(W, y, 2).subs(y, 0) - 2 * k * (a - L) / a) == 0

# ISO countermodel: W = mu |H|^2/2
H = Matrix(2, 2, symbols("g0:4"))
P1 = mu * H
A = P1 * (I + H).T - (I + H) * P1.T
assert A.expand() != zeros(2)

# Cosserat: derivative in H has antisymmetric part
al, phi = symbols("alpha phi")
e = (H + H.T) / 2
theta = (H[1, 0] - H[0, 1]) / 2
Wc = mu * sum(q**2 for q in e) + lam / 2 * e.trace() ** 2 + al * (theta - phi) ** 2  # plus gamma |grad phi|^2/2, independent of H
Pc = Matrix(2, 2, lambda i, j: diff(Wc, H[i, j]))
assert simplify(Pc[1, 0] - Pc[0, 1] - 2 * al * (theta - phi)) == 0
# invariance under common linear turn
assert simplify(Wc.subs({H[0, 1]: H[0, 1] - w, H[1, 0]: H[1, 0] + w, phi: phi + w}, simultaneous=True) - Wc) == 0

# ENE countermodel: non-symmetric, rotation-free
B = symbols("B")
J = Matrix([[0, -1], [1, 0]])
m_ = 2 * mu * eps + lam * eps.trace() * I + B * eps.trace() * J
assert simplify((m_ - m_.T)[0, 1]) != 0

# large rotation: linear strain nonzero, Green strain zero
Q = Matrix([[cos(th), -sin(th)], [sin(th), cos(th)]])
assert ((Q + Q.T) / 2 - I) == (cos(th) - 1) * I
assert (Q.T * Q - I).applyfunc(simplify) == zeros(2)
# finite-rotation completion of the micro-rotation solid and a static non-symmetric solution
from sympy import series, cosh
def rot(a_):
    return Matrix([[cos(a_), -sin(a_)], [sin(a_), cos(a_)]])
def Wint(F_, ph):
    M = rot(ph).T * F_ - F_.T * rot(ph)
    return al / 8 * sum(m ** 2 for m in M)
q, eta_ = symbols("q eta")
Fg = Matrix(2, 2, symbols("f0:4"))
assert simplify(Wint(rot(q) * Fg, phi + q) - Wint(Fg, phi)) == 0
lin = series(Wint(I + eta_ * H, eta_ * phi), eta_, 0, 3).removeO()
assert simplify(lin - al * eta_ ** 2 * (theta - phi) ** 2) == 0
m_, al_, ga = symbols("m_ al_ ga", positive=True)
X = symbols("X")
ell = sqrt(ga * (2 * m_ + al_) / (4 * al_ * m_))
ph = cosh(X / ell)
th_ = al_ * ph / (2 * m_ + al_)
assert simplify(2 * m_ * th_ + al_ * (th_ - ph)) == 0
assert simplify(2 * al_ * (th_ - ph) + ga * diff(ph, X, 2)) == 0
assert simplify(-2 * al_ * (th_ - ph)) != 0

# gradient model: a symmetric tensor with the same divergence
from sympy import Function
Y, Xc, beta = symbols("Y Xc beta")
ux, uy = Function("ux")(Xc, Y), Function("uy")(Xc, Y)
lap = lambda f: diff(f, Xc, 2) + diff(f, Y, 2)
om_ = (diff(uy, Xc) - diff(ux, Y)) / 2
A = Matrix([[0, beta * lap(om_)], [-beta * lap(om_), 0]])
G = Matrix([[diff(ux, Xc), diff(ux, Y)], [diff(uy, Xc), diff(uy, Y)]])
tau = (-beta * ((G + G.T) / 2 - G.trace() * I)).applyfunc(lap)
dv = lambda s: Matrix([diff(s[0, 0], Xc) + diff(s[0, 1], Y), diff(s[1, 0], Xc) + diff(s[1, 1], Y)])
assert tau == tau.T and (dv(tau) - dv(A)).applyfunc(lambda f: simplify(f.doit())) == zeros(2, 1)

# finite completion of the gradient model: the polar angle shifts by q under F -> QF
QF = rot(q) * Fg
sn, cs = Fg[1, 0] - Fg[0, 1], Fg[0, 0] + Fg[1, 1]
assert simplify(QF[1, 0] - QF[0, 1] - (sn * cos(q) + cs * sin(q))) == 0
assert simplify(QF[0, 0] + QF[1, 1] - (cs * cos(q) - sn * sin(q))) == 0

# wider definition: the fixed-axes stress mu grad u has a symmetric equivalent
mm = symbols("mm")
sym_eq = mm * (G + G.T) - mm * G.trace() * I
assert sym_eq == sym_eq.T and (dv(sym_eq) - dv(mm * G)).applyfunc(lambda f: simplify(f.doit())) == zeros(2, 1)
# the gradient energy has no first derivatives of u: grad theta is a strain gradient
eps_ = (G + G.T) / 2
assert simplify(diff(om_, Xc) - diff(eps_[0, 1], Xc) + diff(eps_[0, 0], Y)) == 0

# second derivatives of u are strain gradients
x3 = symbols("x0:3")
w3 = [Function(f"w{i}")(*x3) for i in range(3)]
Es = lambda i, j: (diff(w3[i], x3[j]) + diff(w3[j], x3[i])) / 2
for i in range(3):
    for j in range(3):
        for n in range(3):
            assert simplify(diff(w3[i], x3[j], x3[n]) - diff(Es(i, j), x3[n]) - diff(Es(i, n), x3[j]) + diff(Es(j, n), x3[i])) == 0
print("F03 ok")
