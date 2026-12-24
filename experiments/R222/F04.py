"""Exact checks for R222/F04."""
import sympy as sp

K, P, J, A0, w, eta, F, q = sp.symbols('K P J A0 w eta F q', positive=True)
X, t, v = sp.symbols('X t v', real=True)
A = sp.Function('A', positive=True)(J)

def zero(e):
    assert sp.simplify(e) == 0, sp.simplify(e)

# Lagrangian, with sqrt(K) v = u/(1+... ) rationalised: sqrt(K) v = 2n/(1+n^2), |n|<1
n = sp.symbols('n', positive=True)
beta = 2*n/(1 + n**2)
root = (1 - n**2)/(1 + n**2)             # sqrt(1-beta^2)
zero(root**2 - (1 - beta**2))
vv = beta/sp.sqrt(K)
Pv = K*vv*A/root
H = A/root
zero(H**2 - A**2 - Pv**2/K)
zero(Pv*vv - H + A*root)

# fixed-momentum beat identity
a1, a2 = sp.symbols('a1 a2', positive=True)
E1, E2 = sp.sqrt(a1**2 + P**2/K), sp.sqrt(a2**2 + P**2/K)
zero((E2 - E1)*(E2 + E1) - (a2 - a1)*(a1 + a2))

# centre-only coupling: exact velocity-only rate
a = sp.Function('a')(X, t)
V = sp.Function('V')(X, t)
Ht = sp.sqrt(A**2 + (P - a)**2/K) + V
vel = sp.diff(Ht, P)
zero(sp.diff(Ht, J)**2 - sp.diff(A, J)**2*(1 - K*vel**2))

# violating clock 1
AF = A0 + w*J*(1 + eta*F**2)
HF = sp.sqrt(AF**2 + P**2/K) - q*F*X
vel = sp.diff(HF, P)
zero(sp.diff(HF, J)**2 - (w*(1 + eta*F**2))**2*(1 - K*vel**2))
assert sp.diff(w*(1 + eta*F**2), F) != 0

# violating clock 2: null signals between hyperbolic mirrors
x1, l, e0 = sp.symbols('x1 l eta0', positive=True)
x2 = x1 + l
ev = lambda xx, e: (sp.sqrt(K)*xx*sp.sinh(e), xx*sp.cosh(e))
ef = e0 + sp.log(x2/x1)
e1 = ef + sp.log(x2/x1)
u = lambda p: (p[1] - p[0]/sp.sqrt(K)).rewrite(sp.exp)
s = lambda p: (p[1] + p[0]/sp.sqrt(K)).rewrite(sp.exp)
zero(sp.powsimp(sp.expand(u(ev(x1, e0)) - u(ev(x2, ef))), force=True))
zero(sp.powsimp(sp.expand(s(ev(x2, ef)) - s(ev(x1, e1))), force=True))
z = sp.symbols('z', positive=True)
dtau = 2*sp.sqrt(K)*x1*sp.log(1 + l/x1)
factor = (2*l*sp.sqrt(K))/dtau
zero(factor.subs(l, z*x1) - z/sp.log(1 + z))
zero(sp.series(z/sp.log(1 + z), z, 0, 2).removeO() - (1 + z/2))
zero(sp.series(z/((1 + z)*sp.log(1 + z)), z, 0, 2).removeO() - (1 - z/2))
# negative control: the factor is not one for z > 0
assert abs(sp.N((z/sp.log(1 + z)).subs(z, sp.Rational(1, 10))) - 1) > sp.Rational(1, 100)
print('F04 ok')
