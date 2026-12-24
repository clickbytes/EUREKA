"""F02: adiabatic formula, curvature, two-band integers."""
from sympy import exp, symbols, sin, cos, sqrt, Matrix, simplify, diff, pi, Rational, eye, I, series, trigsimp, solve

sx = Matrix([[0, 1], [1, 0]]); sy = Matrix([[0, -I], [I, 0]]); sz = Matrix([[1, 0], [0, -1]])
th, ph, D, W, hb = symbols('theta phi Delta Omega hbar', positive=True)
n = Matrix([sin(th)*cos(ph), sin(th)*sin(ph), cos(th)])
P = (eye(2) - n[0]*sx - n[1]*sy - n[2]*sz)/2
F = simplify(I*(P*(P.diff(th)*P.diff(ph) - P.diff(ph)*P.diff(th))).trace())
assert simplify(F - sin(th)/2) == 0
# exact rotating field: <dH/dtheta> = dE/dtheta - hbar F Omega + O(Omega^2)
ax, az = D/2*sin(th), D/2*cos(th) - hb*W/2
val = -(D/2)*(ax*cos(th) - az*sin(th))/sqrt(ax**2 + az**2)
lin = simplify(diff(val, W).subs(W, 0))
assert simplify(lin + hb*F) == 0
assert simplify(lin - hb*F) != 0                       # negative control on the sign
# two-band model
kx, ky, m = symbols('kx ky m', real=True)
d = Matrix([sin(kx), sin(ky), m + cos(kx) + cos(ky)])
J = Matrix([[diff(d[i], k) for k in (kx, ky)] for i in (0, 1)]).det()
assert simplify(J - cos(kx)*cos(ky)) == 0
pts = [(0, 0), (pi, 0), (0, pi), (pi, pi)]


def c1(mv, pole=1):
    tot = 0
    for a, b in pts:
        d3 = d[2].subs({kx: a, ky: b, m: mv})
        assert d3 != 0
        if d3*pole > 0:
            tot += pole*J.subs({kx: a, ky: b})
    return tot


for mv, want in [(-3, 0), (-1, 1), (1, -1), (3, 0)]:
    assert c1(mv) == want == c1(mv, -1)                # both poles give the same degree
    assert -c1(mv) == {-3: 0, -1: -1, 1: 1, 3: 0}[mv]  # sigma in q^2/h
# transition function of the two sections
d1, d2, d3, r = symbols('d1 d2 d3 r')
u = Matrix([-(d1 - I*d2), d3 + r]); up = Matrix([d3 - r, d1 + I*d2])
diffv = (up - u*(d1 + I*d2)/(d3 + r))*(d3 + r)
assert [simplify(e.expand().subs(r**2, d1**2 + d2**2 + d3**2)) for e in diffv] == [0, 0]
# curvature at the four symmetric points, m = 1
nn = d/sqrt(d.dot(d))
Fk = nn.dot(nn.diff(kx).cross(nn.diff(ky)))/2
vals = [simplify(Fk.subs(m, 1).subs({kx: a, ky: b})) for a, b in pts]
assert vals == [Rational(1, 18), Rational(-1, 2), Rational(-1, 2), Rational(-1, 2)]
# 1x1 torus: sigma(0) in q^2/h is -2 pi F(0), not the average +1
s0 = -2*pi*vals[0]
assert s0 == -pi/9 and s0 != 1
# projector form of the response, three bands, two of them filled (hbar = kdot = 1)
H0 = Matrix.diag(-2, -1, 3)
Hx = Matrix([[1, 2, 1 + I], [2, 0, 3*I], [1 - I, -3*I, 2]])
Hy = Matrix([[0, I, 2], [-I, 1, 1 - 2*I], [2, 1 + 2*I, -1]])
Pf = Matrix.diag(1, 1, 0)


def dP(Hd):
    out = Matrix.zeros(3)
    for a in range(3):
        for b in range(3):
            if Pf[a, a] != Pf[b, b]:
                out[a, b] = Hd[a, b]/(H0[a, a] - H0[b, b] if a < 2 else H0[b, b] - H0[a, a])
    return out


Px_, Py_ = dP(Hx), dP(Hy)
assert Px_ == Px_.H and H0*Px_ - Px_*H0 + Hx*Pf - Pf*Hx == Matrix.zeros(3)
drho = Matrix(3, 3, lambda a, b: 0 if Pf[a, a] == Pf[b, b]
              else I*Py_[a, b]/(H0[a, a] - H0[b, b]))
assert H0*drho - drho*H0 == I*Py_
Fm = I*(Pf*(Px_*Py_ - Py_*Px_)).trace()
assert simplify((Hx*drho).trace() + Fm) == 0 and simplify(Fm) != 0
# thermal Landau level at mu = hbar omega
w = symbols('w', positive=True)
f = lambda z: 1/(exp(z) + 1)
assert simplify(f(-w/2) + f(w/2) - 1) == 0
print('F02 PASS')
