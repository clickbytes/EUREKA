"""Independent exact checks for the review of R222."""
import sympy as sp

th, J, X, P, t, v = sp.symbols('theta J X P t v', real=True)


def pb(f, g):
    return (sp.diff(f, th)*sp.diff(g, J) - sp.diff(f, J)*sp.diff(g, th)
            + sp.diff(f, X)*sp.diff(g, P) - sp.diff(f, P)*sp.diff(g, X))


def zero(e):
    assert sp.simplify(e) == 0, sp.simplify(e)


# 1. Averaging proof of the lemma. G = K X H + g(P,J,theta).
K = sp.symbols('K', nonzero=True)
H = sp.Function('H')(P, J)
g = sp.Function('g')(P, J, th)
G = K*X*H + g
zero(pb(G, P) - K*H)
res = pb(G, H) - P
sol = sp.solve(res, sp.diff(g, th))[0]
C = H**2 - P**2/K
zero(sol + K*sp.diff(C, P)/(2*sp.diff(H, J)))
# The right side has no theta. A periodic g has zero mean derivative, so d_P C = 0.

# 2. Multivalued G: every H(P,J) then has a local boost generator (K=1).
Hm = J*(1 + P**2)
Gm = X*Hm + th*(P - Hm*sp.diff(Hm, P))/sp.diff(Hm, J)
zero(pb(Gm, Hm) - P)
zero(pb(Gm, P) - Hm)
rate = sp.diff(Hm, J)
vel = sp.diff(Hm, P)
s = {P: sp.Rational(1, 2), J: 1}
assert Hm.subs(s)**2 - s[P]**2 > 0                      # timelike branch
assert sp.simplify(rate**2 - (1 - vel**2)).subs(s) != 0  # not the Lorentz factor
# not universal in J at equal velocity: P = v/(2J)
assert sp.diff(rate.subs(P, v/(2*J)), J) != 0

# 3. Spacelike branch: timelike premise P3 is needed (K=1).
a = sp.Function('a', positive=True)(J)
Hs = sp.sqrt(P**2 - a**2)
zero(pb(X*Hs, Hs) - P)
zero(pb(X*Hs, P) - Hs)
zero(sp.diff(Hs, J)**2 - sp.diff(a, J)**2*(sp.diff(Hs, P)**2 - 1))

# 4. Closure and covariance separate. Open in a uniform scalar phi: covariant.
phi = sp.symbols('phi')
A = sp.Function('A', positive=True)(J, phi)
Ho = sp.sqrt(A**2 + P**2)
zero(pb(X*Ho, Ho) - P)
zero(pb(X*Ho, P) - Ho)
zero(sp.diff(Ho, J)**2 - sp.diff(A, J)**2*(1 - sp.diff(Ho, P)**2))
# Closed law with a preferred-frame term: (H,P) not covariant.
b = sp.Rational(1, 3)
E = sp.sqrt((1 - b)**2*J**2 + P**2)
Hc = b*J + E
assert sp.simplify(pb(X*E, P) - Hc) != 0

# 5. A constant energy offset violates P2 as written; it satisfies an affine P2.
B0 = sp.symbols('B0', nonzero=True)
a2 = sp.Function('A', positive=True)(J)
E2 = sp.sqrt(a2**2 + P**2)
H5 = B0 + E2
G5 = X*E2
zero(pb(G5, H5) - P)
zero(pb(G5, P) - (H5 - B0))
assert sp.simplify(pb(G5, P) - H5) != 0

# 6. Galilean M(J): finite boost of the angle and of the rate.
M = sp.Function('M', positive=True)(J)
U = sp.Function('U')(J)
H0 = U + P**2/(2*M)
G0 = M*X - P*t
zero(pb(G0, H0) - P)
zero(pb(G0, P) - M)
assert sp.simplify(pb(th, M)) != 0          # M does not commute with the angle
zero(pb(th, G0) - sp.diff(M, J)*X)

# 7. Converse: Legendre identity on a non-square-root example.
w = sp.symbols('w', real=True)
kap = sp.symbols('kappa', positive=True)
m0, u = sp.symbols('m0 u', positive=True)
L = -u*(1 - kap*w**2/2) + m0*w**2/2
p = sp.diff(L, w)
wP = sp.solve(sp.Eq(P, p), w)[0]
Hx = sp.simplify(P*wP - L.subs(w, wP))
zero(sp.diff(Hx, u) - (1 - kap*wP**2/2))

# 8. Supported light clock, rear and front, from proper times.
x1, ell, k = sp.symbols('x1 ell k', positive=True)
z = ell/x1
rear = 2*ell*sp.sqrt(k)/(2*sp.sqrt(k)*x1*sp.log((x1 + ell)/x1))
front = 2*ell*sp.sqrt(k)/(2*sp.sqrt(k)*(x1 + ell)*sp.log((x1 + ell)/x1))
zz = sp.symbols('z', positive=True)
zero(rear.subs(ell, zz*x1) - zz/sp.log(1 + zz))
zero(sp.expand_log(front.subs(ell, zz*x1) - zz/((1 + zz)*sp.log(1 + zz)), force=True))

print('PASS R222 review: independent exact checks')
