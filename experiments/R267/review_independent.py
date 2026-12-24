"""Independent exact checks for the R267 review. No import of the author's code."""
import sympy as sp

U, e, T, c = sp.symbols("U e T c", positive=True)
p, a, b, w = sp.symbols("p a b w", positive=True)
q = sp.symbols("q", real=True)
k = sp.symbols("k", integer=True, nonzero=True)

# 1. ring condensate, winding 1: Hessian and Bogoliubov frequencies of modes 1+k, 1-k
A = e*((1 + k)**2 - 1) + U
D = e*((1 - k)**2 - 1) + U
det = sp.expand(A*D - U**2)
assert sp.expand(det - e*k**2*(e*k**2 + 2*U - 4*e)) == 0
det1 = sp.factor(e*(e + 2*U - 4*e))                      # k = 1
assert sp.solve(det1, U) == [3*e/2]
# dynamics: eigenvalues of sigma_z H are real for every U >= 0 (no linear dynamical instability)
M = sp.Matrix([[A, U], [-U, -D]])
lam = sp.symbols("lam")
poly = sp.expand(M.charpoly(lam).as_expr())
disc = sp.factor(sp.discriminant(poly, lam))
assert sp.expand(disc - 4*e*k**2*(e*k**2 + 2*U)) == 0    # positive for U >= 0

# 2. flow countermodel of F01 as written: energy has no lower bound
f = q**2/2 - q**4/4
rho = -f                                                 # admissible (rho >= 0) once q^2 > 2
dens = sp.expand(rho*f + rho**2/2)
assert sp.expand(dens + f**2/2) == 0
assert sp.limit(dens, q, sp.oo) == -sp.oo and rho.subs(q, 2) > 0
# a repair with a bounded energy: add q^6/16
g = q**2/2 - q**4/4 + q**6/16
assert sp.expand(g - q**2*((q**2 - 2)**2 + 4)/16) == 0   # g >= 0, zero only at q = 0
q0 = sp.Rational(3, 5)
v = sp.diff(g, q).subs(q, q0)
g2 = sp.diff(g, q, 2).subs(q, q0)
assert g2 > 0 and v**2 > g2 and 0 < v < 1                # omega of both signs below v* = 1

# 3. a non-convex body that never emits: K = J(1 - cos p) with J < c
x, y = sp.symbols("x y", real=True)
lhs = sp.cos(y) - sp.cos(x)
rhs = 2*sp.sin((x + y)/2)*sp.sin((x - y)/2)              # |rhs| <= |x - y|
assert sp.simplify((lhs - rhs).rewrite(sp.exp)) == 0
assert sp.diff(1 - sp.cos(x), x, 2).subs(x, sp.pi) == -1  # not convex
# the author's band body at p = pi, J = c pi/2, releases exactly c|P| at P = pi/2
K = lambda z: c*sp.pi/2*(1 - sp.cos(z))
assert sp.simplify(K(sp.pi) - K(sp.pi/2) - c*sp.pi/2) == 0

# 4. NZD does not give rho_n = 0 for bosons: eps = p^4 in three dimensions
E = sp.symbols("E", positive=True)
W = sp.integrate(p**2*p**2, (p, 0, E**sp.Rational(1, 4)))  # momentum weight below E
assert sp.limit(W/E, E, 0) == 0                            # NZD holds
eps = p**4
minus_dn = sp.exp(eps/T)/(T*(sp.exp(eps/T) - 1)**2)
integrand = p**2*p**2*minus_dn
assert sp.limit(integrand*p**4, p, 0) == T                 # ~ T/p^4
d = sp.symbols("d", positive=True)
assert sp.limit(sp.integrate(T/p**4, (p, d, 1)), d, 0) == sp.oo
# control: free bosons p^2 converge at the origin
minus_dn2 = sp.exp(p**2/T)/(T*(sp.exp(p**2/T) - 1)**2)
assert sp.limit(p**4*minus_dn2, p, 0) == T

# 5. order of limits: free fermions on a ring (units hbar = m = R = 1), levels -n..n
n = sp.symbols("n", integer=True, positive=True)
dE = ((n + 1)**2 - (-n)**2)/sp.Integer(2)
dP = (n + 1) - (-n)
assert sp.simplify(dE/dP - sp.Rational(1, 2)) == 0         # threshold 1/2 = hbar/(2 m R)
N = 7
levels = list(range(-3, 4))
for s in range(-3, 4):                                      # rigid shifts of the sea
    cost = sum((j + s)**2 - j**2 for j in levels)/sp.Integer(2) - sp.Rational(1, 4)*N*s
    assert cost >= 0 and (s == 0 or cost > 0)              # w = 1/4 < 1/2: nothing is dragged

# 6. a density wave lowers the bound with no external potential needed in the formula
th = sp.symbols("th", real=True)
half = sp.Rational(1, 2)
inv = sp.Integer(2)*sp.pi/sp.sqrt(1 - half**2)             # int_0^2pi dth/(1 + cos(th)/2)
num = sp.N(sp.Integral(1/(1 + half*sp.cos(th)), (th, 0, 2*sp.pi)), 30)
assert abs(num - sp.N(inv, 30)) < sp.Rational(1, 10**20)
bound = (2*sp.pi)**2/(2*sp.pi*inv)
assert sp.simplify(bound - sp.sqrt(3)/2) == 0 and bound < 1

# --- second round ---
# 7. ring below threshold: a zero-energy multi-quantum process exists without a sink (e1 = 1)
def Ek(j, u):
    return 2*j + sp.sqrt(j**2*(j**2 + 2*u))
u0 = sp.Rational(105, 128)
assert u0 < sp.Rational(3, 2) and Ek(-1, u0) < 0 and Ek(-2, u0) > 0
assert sp.nsimplify(2*Ek(-1, u0) + Ek(-2, u0)) == 0

# 8. crystal in the declared order (T > 0, w -> 0 first): completing the square for the rotor.
# Z = exp(I W^2/2T) * sum_n exp(-(n - I W)^2/2IT); the sum is flat in W once I T >> 1,
# so <n> = I W up to terms exp(-2 pi^2 I T). I = N m R^2 grows as L^3.
nn, I, W_, TT = sp.symbols("n I W T", positive=True)
assert sp.simplify((nn**2/(2*I) - nn*W_)/TT - (nn - I*W_)**2/(2*I*TT) + I*W_**2/(2*TT)) == 0
# and at T = 0, fixed size, small W, the rotor does not move at all
Iv, Wv = 100, sp.Rational(1, 1000)
assert min(range(-3, 4), key=lambda j: sp.Rational(j**2, 2*Iv) - j*Wv) == 0

# 9. boson bound needs growth of eps at large p: a saturating eps diverges at any T > 0
sat = p**2/(1 + p**2)
assert sp.limit(sat, p, sp.oo) == 1
# -dn/de tends to a positive constant, so the integrand grows as p^4
tail = sp.E**(1/T)/(T*(sp.E**(1/T) - 1)**2)
eps_s = sp.symbols("eps_s", positive=True)
assert sp.exp(eps_s/T).subs(eps_s, sp.limit(sat, p, sp.oo))/(T*(sp.exp(1/T) - 1)**2) == tail
assert tail.subs(T, 1).is_positive

# 10. relativistic example of F03: int dphi/(2 + a cos phi) = 2 pi/sqrt(4 - a^2)
for av in (0, sp.Rational(1, 2), 1):
    val = sp.N(sp.Integral(1/(2 + av*sp.cos(th)), (th, 0, 2*sp.pi)), 30)
    assert abs(val - sp.N(2*sp.pi/sp.sqrt(4 - av**2), 30)) < sp.Rational(1, 10**20)

# 11. repaired model: rest and q = 3/5 are hyperbolic; a window of q is not
g_dd = sp.diff(g, q, 2)
assert g_dd.subs(q, 0) > 0 and g_dd.subs(q, q0) > 0 and g_dd.subs(q, sp.Rational(9, 10)) < 0

print("PASS R267 review")
