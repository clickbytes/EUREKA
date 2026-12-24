"""R276 reviewer checks. Independent of the author's code; reads no register."""
import sympy as sp

R = sp.Rational

# 1. Slow frames: affine general position is not enough; the d+2 points must not be cospherical.
def rows(pts):
    return sp.Matrix([[1] + [-x for x in p] + [R(sum(x*x for x in p), 2)] for p in pts])
circle = [(1, 0), (0, 1), (-1, 0), (R(3, 5), R(4, 5))]
assert rows(circle).rank() == 3
assert rows(circle[:3] + [(0, 0)]).rank() == 4

# Constant masses need not be assumed in a time derivative: all three coefficients vanish.
V, dE, dP, dM = sp.symbols('V dE dP dM')
poly = sp.Poly(dE - V*dP + V**2*dM/2, V)
assert sp.solve(poly.coeffs(), [dE, dP, dM], dict=True) == [{dE: 0, dP: 0, dM: 0}]

# 2. Derivatives of order 2n-1 of |v-V|^(2n) summed over bodies see only sum(v_i).
for d in (2, 3):
    x = sp.symbols(f'x0:{d}')
    for n in (1, 2, 3):
        f = sum(a*a for a in x)**n
        forms = []
        for i in range(d):
            D = sp.diff(f, x[i])
            for _ in range(n-1):
                D = sum(sp.diff(D, a, 2) for a in x)
            forms.append([sp.expand(D).coeff(a) for a in x])
            assert sp.expand(D - sum(c*a for c, a in zip(forms[-1], x))) == 0
        assert sp.Matrix(forms).rank() == d
# 1 - cos v on a line: two bodies, all frames.
W = sp.symbols('W')
ins, outs = [0, sp.pi], [sp.pi/2, -sp.pi/2]
assert sp.simplify(sum(1-sp.cos(v-W) for v in outs) - sum(1-sp.cos(v-W) for v in ins)) == 0
assert sum(outs) != sum(ins)

# 3. gamma^2 collision in three dimensions, boost in an arbitrary direction.
a1, a2, a3, b = sp.symbols('a1 a2 a3 b')   # b = boost velocity, a = its unit direction
def u(y):  # four-velocity for motion along x
    return sp.Matrix([(y+1)/(2*sp.sqrt(y)), (y-1)/(2*sp.sqrt(y)), 0, 0])
I, O = [2, 8, 8], [3, 3, 12]
T = lambda ys: sum((u(y)*u(y).T for y in ys), sp.zeros(4))
assert sp.simplify(T(O) - T(I)) == sp.zeros(4)
seen = lambda y: (u(y)[0] - b*a1*u(y)[1])**2          # times gamma_b^2
assert sp.simplify(sum(map(seen, O)) - sum(map(seen, I))) == 0
P = lambda ys: sum((u(y)[1] for y in ys))
assert sp.simplify(P(O) - P(I)) != 0
assert sp.simplify(sum(u(y)[0] for y in O) - sum(u(y)[0] for y in I)) != 0

# 4. Two bodies of the gamma^2 kind cannot deflect: w = rotation of (u1,u2).
g, c, s = sp.symbols('g c s')
norm = c**2 + s**2 + 2*c*s*g
assert sp.expand(norm.subs(c, sp.sqrt(1-s**2)) - 1 - 2*s*sp.sqrt(1-s**2)*g) == 0
# Leading boost term: min over directions is 2*gamma^N, so equal outgoing speed is forced.
t = sp.symbols('t')
for N in range(2, 7):
    h = sp.Poly(sp.expand((1-t)**N + (1+t)**N), t)
    assert h.eval(0) == 2
    assert all(m[0] % 2 == 0 and k > 0 for m, k in h.terms())

# 5. Known-form countermodels at finite speed limit (c = 1).
q, gv = sp.symbols('q gv')
field = gv*(0 - b*(2*q))                  # stored four-vector (0, 2q) seen by the frame
before = gv*(sp.sqrt(1+q**2) - b*q) + gv
after = gv*(sp.sqrt(1+q**2) + b*q) + gv
assert sp.expand(after + field - before) == 0
assert sp.expand(after - before) != 0
# Kind X (gamma) head-on with deflection conserves (E,p); kind Y (gamma^2) does not.
w = R(3, 5); gw = R(5, 4)
def four(vx, vy):
    return sp.Matrix([gw, gw*vx, gw*vy])
xin, xout = [four(w, 0), four(-w, 0)], [four(0, w), four(0, -w)]
assert sum(xin, sp.zeros(3, 1)) == sum(xout, sp.zeros(3, 1))
assert sum((z*z.T for z in xin), sp.zeros(3)) != sum((z*z.T for z in xout), sp.zeros(3))

# 6. Local balance: a density of gamma^2 bodies is a rank-3 object. Energy in all frames
# holds in the contact collision above while the usual momentum changes: a model with real
# motion that lacks LTN (stronger than the particle-count model).
assert sp.simplify(T(O) - T(I)) == sp.zeros(4) and sp.simplify(P(O) - P(I)) != 0

# 7. Stored energy seen differently by frames.
tt, m, k = sp.symbols('tt m k')
X = sp.Function('X')(tt); v = X.diff(tt)
E = m*(v-W)**2/2 + k*X**2/2 + W*m*v
assert sp.simplify(E.diff(tt).subs(X.diff(tt, 2), -k*X/m)) == 0
# Second round (2026-12-24).
# 8. Unequal speeds are refused: |v| = 3/5 in along x, |w| = 4/5 out along y, leading boost identity.
gv_, gw_ = R(5, 4), R(5, 3)
def side(gam, speed, x, N):
    return gam**N*((1-speed*x)**N + (1+speed*x)**N)
for N in range(1, 7):
    at_y = side(gv_, R(3, 5), 0, N) - side(gw_, R(4, 5), 1, N)   # n = y: orthogonal to v
    at_x = side(gv_, R(3, 5), 1, N) - side(gw_, R(4, 5), 0, N)   # n = x: orthogonal to w
    assert not (at_y == 0 and at_x == 0)
    # equal speeds, deflected: N = 1 passes, N >= 2 fails at n = v
    diff = side(gv_, R(3, 5), 1, N) - side(gv_, R(3, 5), 0, N)
    assert (diff == 0) == (N == 1)

# 9. NFI: conserved, finite integral, flux at infinity, total not constant.
xx, ti = sp.symbols('xx ti', real=True)
T00, Tx0 = -ti*(1-sp.tanh(xx)**2), sp.tanh(xx)
assert sp.simplify(sp.diff(T00, ti) + sp.diff(Tx0, xx)) == 0
assert sp.limit(sp.tanh(xx), xx, sp.oo) - sp.limit(sp.tanh(xx), xx, -sp.oo) == 2
total = -ti*2
assert sp.diff(total, ti) == -2

# 10. LTN model: the frame energy gamma_o^2 of a body is not linear in the frame vector o.
frames = [R(0), R(3, 5), -R(3, 5)]
def o_of(b):
    k = 1/sp.sqrt(1-b*b)
    return (k, k*b)
body = (R(5, 4), R(3, 4))                                        # (gamma, gamma v)
M_ = sp.Matrix([[o_of(b)[0], o_of(b)[1], (o_of(b)[0]*body[0] - o_of(b)[1]*body[1])**2] for b in frames])
assert sp.simplify(M_.det()) != 0

print('PASS R276 review')
