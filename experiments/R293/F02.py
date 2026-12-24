import sympy as sp

# Weyl weight of the Maxwell action density
Om = sp.symbols('Omega', positive=True)
for n in (3, 4, 5):
    w = sp.sqrt(Om**(2 * n)) * Om**-2 * Om**-2
    assert sp.simplify(w - Om**(n - 4)) == 0

eta, k = sp.symbols('eta k', positive=True)
C1, C2 = sp.symbols('C1 C2')
A = C1 * sp.exp(-sp.I * k * eta) + C2 * sp.exp(sp.I * k * eta)
assert sp.simplify(sp.diff(A, eta, 2) + k**2 * A) == 0
u = sp.Function('u')
# mode action |A'|^2 + k^2|A|^2 is constant on every solution of A'' + k^2 A = 0
x, y = sp.Function('x')(eta), sp.Function('y')(eta)
E = sp.diff(x, eta)**2 + k**2 * x**2
assert sp.simplify(sp.diff(E, eta).subs(sp.diff(x, eta, 2), -k**2 * x)) == 0

# five dimensions: sudden step of a; A and a A' are continuous
r = sp.symbols('r', positive=True)
al, be = sp.symbols('alpha beta')
a1, a2 = 1, r
in_A, in_dA = 1 / sp.sqrt(2 * k * a1), -sp.I * k / sp.sqrt(2 * k * a1)
eqs = [(al + be) / sp.sqrt(2 * k * a2) - in_A,
       a2 * (-sp.I * k * al + sp.I * k * be) / sp.sqrt(2 * k * a2) - a1 * in_dA]
sol = sp.solve(eqs, [al, be], dict=True)[0]
assert sp.simplify(sol[al]**2 - sol[be]**2 - 1) == 0
assert sp.simplify(sol[be]**2 - (r - 1)**2 / (4 * r)) == 0
assert sol[be].subs(r, 4) != 0 and sp.simplify(sol[be].subs(r, 1)) == 0

# light speed c(t): one factor for all colours
cs, co, kk, T, om = sp.symbols('c_s c_o kk T omega', positive=True)
onez = (cs * kk) / (co * kk)
assert sp.diff(onez, kk) == 0
ks = om / co
assert sp.simplify(cs * ks / T - om / (T / onez)) == 0

# any counting measure gives a function of omega/theta; continuum gives Rayleigh-Jeans
J, th = sp.symbols('J theta', positive=True)
Z = sp.integrate(sp.exp(-J * om / th), (J, 0, sp.oo), conds='none')
xx = sp.symbols('xx', positive=True)
nb = sp.simplify(-sp.diff(sp.log(Z.subs(om, xx * th)), xx))
assert nb == 1 / xx
# offset in the steps: still a function of omega/theta
a, lam = sp.symbols('a lam', positive=True)
n = sp.symbols('n', integer=True, nonnegative=True)
q = sp.exp(-lam * om / th)
mean = lam * a + lam * q / (1 - q)
assert sp.simplify(mean.subs(om, 2 * om) - mean.subs(th, th / 2)) == 0
print('PASS F02')
