"""F02: the speed condition is neither sufficient nor necessary for persistent flow."""
import sympy as sp

U, e1, P, v, vF, vD, x = sp.symbols("U e1 P v v_F v_D x", positive=True)
# ring, condensate with winding 1; excitation that removes one unit of winding
def E(k):
    ek = e1*k**2
    return 2*e1*k + sp.sqrt(ek*(ek + 2*U))
assert sp.simplify(E(-1).subs(U, 3*e1/2)) == 0
assert E(-1).subs({U: 2*e1, e1: 1}) > 0 and E(-1).subs({U: e1, e1: 1}) < 0
assert sp.simplify(E(-1).subs(U, 0)) == -e1           # ideal gas: unstable
assert sp.simplify(E(-2).subs({U: 1, e1: 1})) > 0      # higher k is safe
assert sp.expand((4*e1)*(4*e1 + 2*U) - (4*e1)**2) == 8*e1*U
# these are mode frequencies: real for every U >= 0, so no dynamical instability
k = sp.symbols("k", integer=True, nonzero=True)
A, D = e1*((1 + k)**2 - 1) + U, e1*((1 - k)**2 - 1) + U
lam = sp.symbols("lam")
disc = sp.discriminant(sp.Matrix([[A, U], [-U, -D]]).charpoly(lam).as_expr(), lam)
assert sp.expand(disc - 4*e1*k**2*(e1*k**2 + 2*U)) == 0
# the criterion with the ring's own rest spectrum: v*^2 = c^2 + (hbar/2mR)^2 gives U > 3 e1/2
hbar, m, R = sp.symbols("hbar m R", positive=True)
ek1 = hbar**2/(2*m*R**2)
Epk = sp.sqrt(ek1*(ek1 + 2*U))/(hbar/R)
assert sp.simplify(Epk**2 - U/m - (hbar/(2*m*R))**2) == 0
assert sp.solve((hbar/(m*R))**2 - U/m - (hbar/(2*m*R))**2, U) == [3*ek1/2]
# a static wall potential cos(2x) couples the degenerate windings +1 and -1
x = sp.symbols("x", real=True)
assert sp.integrate(sp.expand((sp.exp(sp.I*x)*sp.cos(2*x)*sp.exp(sp.I*x)).rewrite(sp.cos)), (x, 0, 2*sp.pi))/(2*sp.pi) == sp.Rational(1, 2)
# below the threshold a resonance can exist without a sink: 2 E(-1) + E(-2) = 0 at U = 105/128, e1 = 1
res = {U: sp.Rational(105, 128), e1: 1}
assert E(-1).subs(res) == -sp.Rational(3, 8) and E(-2).subs(res) == sp.Rational(3, 4)
# two-mode path f: energy f e1 + U f(1-f) over |psi|^2 -> a node must be crossed
f = sp.symbols("f", positive=True)
th = sp.symbols("theta", real=True)
psi = sp.sqrt(1 - f) + sp.sqrt(f)*sp.exp(sp.I*th)
assert sp.simplify(psi.subs({f: sp.Rational(1, 2), th: sp.pi})) == 0
avg4 = sp.integrate(sp.expand((1 + 2*sp.sqrt(f*(1 - f))*sp.cos(th))**2), (th, 0, 2*sp.pi))/(2*sp.pi)
assert sp.simplify(avg4 - 1 - 2*f*(1 - f)) == 0

# nodal fermions: filled ellipse vF^2 kx^2 + vD^2 ky^2 < (P v)^2
area = sp.pi*(P*v/vF)*(P*v/vD)
back = P*area                                           # momentum carried back ~ v^2
assert sp.degree(back, v) == 2
n, C = sp.symbols("n C", positive=True)
cur = n*v - C*v**2
assert cur.subs({n: 1, C: 1, v: sp.Rational(1, 2)}) > 0 and sp.limit(cur/v, v, 0) == n
# negative control: a Bose mode with eps - p v < 0 has no lowest energy
occ = sp.symbols("occ", positive=True)
assert sp.limit(occ*(-1), occ, sp.oo) == -sp.oo
assert min(j*(-1) for j in (0, 1)) == -1               # one Fermi mode is bounded
# normal system: a filled band has no superfluid response, E(phi) = sum_k -2 cos((2 pi k + phi)/N) = 0
phi = sp.symbols("phi", real=True)
for N in (2, 3, 4, 7):
    tot = sum(sp.exp(sp.I*(2*sp.pi*j + phi)/N) for j in range(N))
    assert abs(sp.N(tot.subs(phi, sp.Rational(7, 10)), 40)) < 1e-30
assert sp.simplify(-2*sp.cos(phi/2) - 2*sp.cos((2*sp.pi + phi)/2)) == 0
# negative control: a partly filled band does respond
assert sp.diff(-2*sp.cos(phi/5), phi, 2).subs(phi, 0) != 0
print("PASS F02")
