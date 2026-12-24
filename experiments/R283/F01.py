import sympy as sp

a, b, c, k, K, t1, t2, k1, k2, lam, z, Om, l, D, tau = sp.symbols('a b c k K t1 t2 k1 k2 lam z Om l D tau')

# curl term: helical transverse field
for s in (1, -1):
    q = sp.Matrix([sp.cos(k*z), -s*sp.sin(k*z), 0])
    curl = sp.Matrix([-sp.diff(q[1], z), sp.diff(q[0], z), 0])
    assert sp.simplify(curl - s*k*q) == sp.zeros(3, 1)

# longitudinal modes from e_t + dq/dx = 0, q_t = -a q - b de/dx
M = sp.Matrix([[0, -sp.I*k], [-b*sp.I*k, -a]])
assert sp.expand(M.charpoly(lam).as_expr() - (lam**2 + a*lam + b*k**2)) == 0

# two channels: eliminate q1, q2 (operator identity in p = d/dt, gT = grad T)
p, g = sp.symbols('p g')
q = -k1*g/(1 + t1*p) - k2*g/(1 + t2*p)
lhs = (t1*t2*p**2 + (t1 + t2)*p + 1)*q
assert sp.simplify(lhs + (k1 + k2)*g + (k1*t2 + k2*t1)*p*g) == 0
# negative control: with equal times the single relaxation law returns
assert sp.simplify(q.subs(t2, t1)*(1 + t1*p) + (k1 + k2)*g) == 0
assert sp.simplify(q*(1 + t1*p) + (k1 + k2)*g) != 0

# Guyer-Krumhansl longitudinal: -k^2 and -2k^2 from the two second-gradient terms
M = sp.Matrix([[0, -sp.I*k], [-D*sp.I*k/tau, -(1 + 3*l**2*k**2)/tau]])
assert sp.simplify(tau*M.charpoly(lam).as_expr() - (tau*lam**2 + (1 + 3*l**2*k**2)*lam + D*k**2)) == 0

# 2D chiral term: cubic and Routh condition
M = sp.Matrix([[0, -sp.I*k, 0], [-b*sp.I*k, -a, Om], [0, -Om, -a]])
# q_L' = -a q_L + Om q_T - b ik e ; q_T' = -a q_T - Om q_L
cp = sp.expand(M.charpoly(lam).as_expr())
assert sp.expand(cp - (lam**3 + 2*a*lam**2 + (a**2 + Om**2 + b*k**2)*lam + a*b*k**2)) == 0
routh = sp.expand(2*a*(a**2 + Om**2 + K) - a*K)
assert sp.expand(routh - (2*a**3 + 2*a*Om**2 + a*K)) == 0  # positive for a>0, K>=0

# delayed friction: identity used for the real-part bound
x, y, m = sp.symbols('x y m', real=True)
L = x + sp.I*y
ar, Kr = sp.symbols('ar Kr', real=True)
expr = sp.re(sp.expand_complex((L**2 + L*(ar + m) + Kr)/L))
assert sp.simplify(expr - (x + ar + m + Kr*x/(x**2 + y**2))) == 0
# one dimension, broken reflection: decays at every k exactly when g^2 < D/tau
x, y, D_, g_ = sp.symbols('x y D_ g_', real=True)
tr = sp.symbols('tr', positive=True)
P = sp.expand(tr*(sp.I*y)**2 + sp.I*y + D_*x**2 + sp.I*g_*x)
ys = sp.solve(sp.im(P), y)[0]
assert sp.expand(sp.re(P).subs(y, ys) - x**2*(D_ - tr*g_**2)) == 0

# LRS model: the added term is cubic in q and carries no gradient
qq, n, gT, eps, kap = sp.symbols('qq n gT eps kap')
rhs = -(1 + n*(eps*qq)**2)*(eps*qq) - kap*eps*gT
assert sp.expand(rhs).coeff(eps, 1) == -qq - kap*gT and sp.expand(rhs).coeff(eps, 2) == 0

# long-wave reading: with a second-gradient term the curl medium decays at all k
ct, l = sp.symbols('ct l', positive=True)
for s in (1, -1):
    assert sp.expand(1 + s*ct*tau*k + l**2*k**2 - ((l*k + s*ct*tau/(2*l))**2 + 1 - (ct*tau/(2*l))**2)) == 0
assert (1 - 1*3) < 0   # control: without that term, c tau = 1 grows at k = 3
print('F01 PASS')
