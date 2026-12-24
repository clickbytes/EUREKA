"""F01: speed limit from conservation, and one countermodel per premise."""
import sympy as sp

v, P, M, E, c, m, D, mu, p, k = sp.symbols("v P M E c m Delta mu p k", positive=True)
V, Q = sp.symbols("V Q", real=True)
# recoil: energy and momentum of body + fluid give E = V P - P^2/2M
W = sp.symbols("W", real=True)
eqE = sp.Rational(1, 2)*M*V**2 - sp.Rational(1, 2)*M*W**2 - E
assert sp.simplify(eqE.subs(W, V - Q/M) - (V*Q - Q**2/(2*M) - E)) == 0
# convex body: K(p)-K(p-Q) <= K'(p) Q, shown exactly for Galilean and relativistic bodies
assert sp.simplify(V*Q - (M*V**2/2 - (M*V - Q)**2/(2*M)) - Q**2/(2*M)) == 0
a, b = sp.symbols("a b", real=True)   # rapidity-like momenta, K = M cosh(asinh(p/M))
gap = sp.cosh(b) - sp.cosh(a) - sp.tanh(a)*(sp.sinh(b) - sp.sinh(a))
assert sp.simplify((gap - (sp.cosh(b - a) - 1)/sp.cosh(a)).rewrite(sp.exp)) == 0

# minima of eps/p
bog = sp.sqrt((c*p)**2 + (p**2/(2*m))**2)/p
assert sp.limit(bog, p, 0) == c and sp.simplify(bog**2 - c**2 - p**2/(4*m**2)) == 0
free = p**2/(2*m)/p
assert sp.limit(free, p, 0) == 0                       # ideal gas
f = (D + p**2/(2*m))/p
p0 = sp.sqrt(2*m*D)
assert sp.simplify(sp.diff(f, p).subs(p, p0)) == 0 and sp.simplify(f.subs(p, p0) - sp.sqrt(2*D/m)) == 0
g = ((p**2/(2*m) - mu)**2 + D**2)/p**2
p1 = sp.sqrt(2*m*sp.sqrt(mu**2 + D**2))
assert sp.simplify(sp.diff(g, p).subs(p, p1)) == 0
assert sp.simplify(g.subs(p, p1) - (sp.sqrt(mu**2 + D**2) - mu)/m) == 0

# countermodel CVX: band body K = J(1-cos p) at band top has V = 0 and can still emit E = c|P|
J = sp.symbols("J", positive=True)
K = lambda x: J*(1 - sp.cos(x))
assert sp.diff(K(p), p).subs(p, sp.pi) == 0
Js = sp.solve(K(sp.pi) - K(sp.pi - sp.pi/2) - c*sp.pi/2, J)
assert Js == [c*sp.pi/2]

# countermodel TZE: a phonon of momentum -k reflects from a heavy body at any 0<V<c
kp = k*(c + v)/(c - v)
assert sp.simplify(c*(kp - k) - v*(kp + k)) == 0
assert sp.simplify((kp + k) - 2*c*k/(c - v)) == 0      # momentum given to the fluid is not zero
# countermodel CON: a third party takes momentum G, phonon c|p| appears at any V
G = sp.solve(v*(p + sp.Symbol("G")) - c*p, sp.Symbol("G"))[0]
assert sp.simplify(v*(p + G) - c*p) == 0
# countermodel NSE: body releases stored energy S
S = c*P - v*P
assert sp.simplify(v*P + S - c*P) == 0

# boost covariance: H = rho(q^2/2 - q^4/4) + rho^2/2, q = d_x theta. Momentum and mass conserved
q, rho, dr, dq = sp.symbols("q rho dr dq", real=True)
g = lambda s: s**2/2 - s**4/4 + s**6/16              # g >= 0: the energy is bounded below
assert sp.expand(g(q) - q**2*((q**2 - 2)**2 + 4)/16) == 0
H = (rho + dr)*g(q + dq) + (rho + dr)**2/2
quad = sp.Poly(sp.expand(H), dr, dq)
vel = q - q**3 + sp.Rational(3, 8)*q**5                                          # mass current / density
assert sp.expand(sp.diff(H, q).subs({dr: 0, dq: 0}) - rho*vel) == 0
assert quad.coeff_monomial(dr**2) == sp.Rational(1, 2)
assert sp.expand(quad.coeff_monomial(dr*dq) - vel) == 0
curv = 1 - 3*q**2 + sp.Rational(15, 8)*q**4
assert sp.expand(quad.coeff_monomial(dq**2) - rho*curv/2) == 0
# rho = 1: rest sound speed 1; flowing state has omega = vel k +- sqrt(curv)|k|
assert curv.subs(q, 0) == 1 and g(0) == 0
q0 = sp.Rational(3, 5)
assert curv.subs(q, q0) > 0 and (vel**2 - curv).subs(q, q0) > 0 and 0 < vel.subs(q, q0) < 1
# a non-convex band body with J < v* never emits: |K(p) - K(p-Q)| <= J|Q|
s1, s2 = sp.symbols("s1 s2", real=True)
assert sp.simplify((sp.cos(s2) - sp.cos(s1) - 2*sp.sin((s1 + s2)/2)*sp.sin((s1 - s2)/2)).rewrite(sp.exp)) == 0

# composite excitations: two excitations each with eps >= u|p|, total momentum |p1+p2| <= |p1|+|p2|
p1x, p1y, p2x, p2y = sp.symbols("a1 a2 b1 b2", real=True)
n1, n2 = sp.sqrt(p1x**2 + p1y**2), sp.sqrt(p2x**2 + p2y**2)
lhs = (n1 + n2)**2 - ((p1x + p2x)**2 + (p1y + p2y)**2)
assert sp.expand(lhs - 2*(n1*n2 - p1x*p2x - p1y*p2y)) == 0
assert sp.expand(n1**2*n2**2 - (p1x*p2x + p1y*p2y)**2 - (p1x*p2y - p1y*p2x)**2) == 0
# whole fluid moving rigidly: E/P = u/2 -> 0, so the excitation set must be named
u, N = sp.symbols("u N", positive=True)
assert (N*m*u**2/2)/(N*m*u) == u/2
# large vortex rings: E/p -> 0
R, a0, rho, kap = sp.symbols("R a rho kappa", positive=True)
ratio = (rho*kap**2*R/2*(sp.log(8*R/a0) - sp.Rational(7, 4)))/(rho*kap*sp.pi*R**2)
assert sp.limit(ratio, R, sp.oo) == 0
print("PASS F01")
