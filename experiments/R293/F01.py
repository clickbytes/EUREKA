import sympy as sp

# Liouville: a Hamiltonian flow has zero divergence for any H (two degrees of freedom)
x1, x2, k1, k2 = sp.symbols('x1 x2 k1 k2')
H = sp.Function('H')(x1, x2, k1, k2)
div = (sp.diff(sp.diff(H, k1), x1) + sp.diff(sp.diff(H, k2), x2)
       - sp.diff(sp.diff(H, x1), k1) - sp.diff(sp.diff(H, x2), k2))
assert sp.simplify(div) == 0
# negative control: a friction term is not Hamiltonian
g = sp.symbols('g', positive=True)
assert div + sp.diff(-g * k1, k1) != 0

# rays of h^{ab}k_a k_b are homogeneous in k: scaling all of k keeps the path
t, a1, a2, alpha = sp.symbols('t A B alpha', positive=True)
A = sp.Function('A')(x1)
B = sp.Function('B')(x1)
Hc = (-k2**2 / A + k1**2 / B) / 2
for var, mom in ((x1, k1),):
    vel, force = sp.diff(Hc, mom), -sp.diff(Hc, var)
    assert sp.simplify(vel.subs({k1: alpha * k1, k2: alpha * k2}, simultaneous=True) - alpha * vel) == 0
    assert sp.simplify(force.subs({k1: alpha * k1, k2: alpha * k2}, simultaneous=True) - alpha**2 * force) == 0

# thermal weight with a frequency independent action set gives a function of omega/theta
w, th, s = sp.symbols('omega theta s', positive=True)
J = [0, 1, sp.Rational(5, 2), 7]
deg = [1, 2, 1, 3]
def nbar(om, T):
    z = [d * sp.exp(-j * om / T) for j, d in zip(J, deg)]
    return sum(j * zz for j, zz in zip(J, z)) / sum(z)
assert sp.simplify(nbar(w * s, th) - nbar(w, th / s)) == 0
# negative control: actions that depend on frequency
planck = lambda om, T, lam: 1 / (sp.exp(lam(om) * om / T) - 1)
lam = lambda om: 1 + om
v = (planck(2 * w, th, lam) - planck(w, th / 2, lam)).subs({w: 1, th: 1})
assert v.evalf() != 0

# one period of the massive case: thermal in energy only if m = 0 or a = 1
p2, m, a, T0, T1 = sp.symbols('p2 m a T0 T1', positive=True)
cond = sp.expand(a**4 * (p2 + m**2) * T1**2 - T0**2 * (a**2 * p2 + m**2))
d0 = sp.diff(cond, p2)
T1sq = sp.solve(d0, T1)[0]
rest = sp.factor(cond.subs(T1, T1sq))
assert sp.simplify(rest - T0**2 * m**2 * (a**2 - 1)) == 0
# derivative of the energy condition in p^2 gives that equation
lhs = sp.diff(sp.sqrt(a**2 * p2 + m**2) / T0, p2)
rhs = sp.diff(sp.sqrt(p2 + m**2) / T1, p2)
assert sp.simplify(lhs - a**2 / (2 * T0 * sp.sqrt(a**2 * p2 + m**2))) == 0
assert sp.simplify(rhs - 1 / (2 * T1 * sp.sqrt(p2 + m**2))) == 0
# homogeneous energy p^beta keeps the form with T ~ a^-beta
p, beta = sp.symbols('p beta', positive=True)
assert sp.simplify((a * p)**beta / T0 - p**beta / (T0 * a**(-beta))) == 0

# intensity: energy per time, area, solid angle, frequency
c, lam0, n, z = sp.symbols('c lambda0 n z', positive=True)
I = lam0 * w * n * c * (w**2 / c**3) / (2 * sp.pi)**3
assert sp.simplify(I - lam0 * w**3 * n / (8 * sp.pi**3 * c**2)) == 0
x = sp.symbols('x', positive=True)
tot = lambda T: T**4 * sp.Rational(1, 1) * sp.pi**4 / 15   # int w^3/(e^{w/T}-1) dw
assert sp.simplify(tot(T0 / (1 + z)) / tot(T0) - (1 + z)**-4) == 0
# one energy premise: n quanta of energy lambda0*w are action J = n*lambda0 with energy J*w
lam1, nq = sp.symbols('lambda1 nq', positive=True)
assert sp.simplify(nq * (lam1 * w) - (nq * lam1) * w) == 0
sig = sp.symbols('sigma', positive=True)
assert sp.simplify(lam1 * w**(1 + sig) - lam1 * w).subs({w: 2, sig: 1, lam1: 1}) != 0

# E = E0 + p^beta keeps a thermal form with a free chemical potential
E0, mu0, q = sp.symbols('E0 mu0 q', positive=True)
T2 = a**(-beta)
mu1 = E0 - a**(-beta) * (E0 - mu0)
left = E0 + (a * q)**beta - mu0
right = (E0 + q**beta - mu1) / T2
for vals in ({a: 2, beta: 3, q: 5, E0: 7, mu0: 1}, {a: 4, beta: sp.Rational(1, 2), q: 9, E0: 1, mu0: 3}):
    assert sp.simplify((left - right).subs(vals)) == 0
# negative control: without the shift of the chemical potential the form fails
assert sp.simplify((left - (E0 + q**beta - mu0) / T2).subs({a: 2, beta: 3, q: 5, E0: 7, mu0: 1})) != 0

# two layers, temperatures 1 and 2, half seen each: the sum is not thermal
u = sp.symbols('u', positive=True)
mix = (1 / (sp.exp(u) - 1) + 1 / (sp.exp(u / 2) - 1)) / 2
assert sp.limit(mix * u, u, 0) == sp.Rational(3, 2)
assert sp.limit(mix * sp.exp(u / 2), u, sp.oo) == sp.Rational(1, 2)
print('PASS F01')
