"""R332: exact scaling checks. hbar = c = 1; Einstein frame, G = 1/M^2 fixed; x is a slow parameter of the masses."""
import sympy as sp

x, G, J, N, n1, n2, ne, k = sp.symbols("x G J N n1 n2 n_e k", positive=True)
a, a1, a2, ac, eta, f, p, q = sp.symbols("a a1 a2 a_c eta f p q")
m1, m2, me = n1*sp.exp(a1*x), n2*sp.exp(a2*x), ne*sp.exp(ac*x)
dlx = lambda e: sp.simplify(sp.diff(sp.log(e), x))
same = {a1: a, a2: a, ac: a}

# F02: Kepler action E = -G^2 (m1 m2)^2 mr / (2 J^2), J = J_r + L.
Js = sp.Symbol("Js", positive=True)
mr = m1*m2/(m1+m2)
E = -G**2*(m1*m2)**2*mr/(2*Js**2)
P = 2*sp.pi/sp.diff(E, Js).subs(Js, J)
assert sp.simplify(P - 2*sp.pi*J**3*(m1+m2)/(G**2*m1**3*m2**3)) == 0
w1 = m1/(m1+m2)
assert sp.simplify(dlx(P*me) - (ac + (w1-3)*a1 + (1-w1-3)*a2)) == 0
assert sp.simplify(dlx(P*me).subs(same) + 4*a) == 0
# Jordan form: atomic-unit G_J = G m^2, Pdot/P = -2 Gdot/G; radius goes as 1/G_J.
assert sp.simplify(dlx(P*me).subs(same) + 2*dlx(G*me**2).subs(same)) == 0
r = J**2/(G*m1*m2*mr)
assert sp.simplify((dlx(r*me) + dlx(G*me**2)).subs(same)) == 0
# Cancelling pair: equal body exponents, a_c = 5a.
assert sp.simplify((ac + (w1-3)*a1 + (-2-w1)*a2).subs(a1, a2).subs(ac, 5*a2)) == 0
# S2 form of the same: m_e ~ v, body mass exponent f p + (1-f) q.
sol = sp.solve(sp.Eq(p, 5*(f*p + (1-f)*q)), q)[0]
assert sp.simplify(sol - p*(1-5*f)/(5*(1-f))) == 0
assert sp.simplify((p-sol)) != 0                       # v/Lambda still moves
# All pairs of one species cancel only for a = 0.
assert sp.solve(sp.Eq(a, 5*a), a) == [0]
# atom-hole (a_c = 0) together with atom-orbit (a_c = 5a)
assert sp.solve([ac, ac - 5*a], [ac, a], dict=True) == [{ac: 0, a: 0}]
# total momentum: a moving mass share adds dw1/dt P.r unless a1 = a2
assert sp.simplify(sp.diff(w1, x) - (a1 - a2)*w1*(1 - w1)) == 0

# F03: hole mass fixed, ringing k G M.
M = sp.Symbol("Mh", positive=True)
assert dlx(k*G*M*me) == ac
assert sp.simplify(dlx(2*sp.pi*J**3*(M+m2)/(G**2*M**3*m2**3)*me) - (ac - (3 - m2/(M+m2))*a2)) == 0
# horizon flux of a drifting scalar: dM/dv = A * phidot^2/(4 pi G) = 4 G M^2 phidot^2
pd = sp.Symbol("phidot")
assert sp.simplify(16*sp.pi*(G*M)**2*pd**2/(4*sp.pi*G) - 4*G*M**2*pd**2) == 0

# F04: I = M_P^5 m^-6 i(z), z = N (m/M_P)^3.
MP = sp.Symbol("M_P", positive=True)
m = sp.exp(a*x)
z = N*(m/MP)**3
for e_, target in ((sp.Rational(1, 3), -4*a), (1, -2*a), (sp.Rational(5, 3), 0)):
    Ie = MP**5/m**6*z**e_
    assert sp.simplify(dlx(Ie*m) - target) == 0
# the two limits from mechanics: degenerate gravity-bound and constant density
R1 = MP**2/(m**3*N**sp.Rational(1, 3))
assert sp.simplify(dlx(N*m*R1**2*m) + 4*a) == 0
R2 = N**sp.Rational(1, 3)/m
assert dlx(N*m*R2**2*m) == 0
# Goldman scaling quoted by Uzan: 2 dlnI/dlnG = -5 + 3 dlnI/dlnN
g = sp.Symbol("g", positive=True)
Ig = g**sp.Rational(-5, 2)*(N*g**sp.Rational(3, 2))**eta
assert sp.simplify(2*g*sp.diff(sp.log(Ig), g) - (-5 + 3*eta)) == 0

# negative control: the matter orbit does not keep atomic time when all masses move together
assert sp.simplify(dlx(P*me).subs(same)) != 0
print("PASS R332")
