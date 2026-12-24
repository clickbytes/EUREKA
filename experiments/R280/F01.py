"""R280 F01: exact checks of the thermal route."""
import sympy as sp

y, r, c, b, A, B, k, g1, g2, q, u, T = sp.symbols("y r c b A B k g1 g2 q u T", positive=True)
# second derivative identity behind the frequency condition
L = (c*y + b*k)*(1+y)**r
assert sp.simplify(sp.diff(L, y, 2) - r*(1+y)**(r-2)*(c*(r+1)*y + 2*c + (r-1)*b*k)) == 0
# r = 1, c = 0: coefficient comparison
n = sp.symbols("n", positive=True)
eq = sp.Poly(sp.expand(g1*b*k*n*(n+1)/n - g2*(A + B*k*n)), n)
sol = sp.solve(eq.coeffs(), [A, B], dict=True)[0]
assert sp.simplify(sol[B] - g1*b/g2) == 0 and sp.simplify(sol[A] - g1*b*k/g2) == 0
# negative control: r = 2 admits no positive solution
p = sp.Poly(sp.expand((c + b*k*n)*(n+1)**2 - (A + B*k*n)*n**2), n)
assert sp.solve(p.coeffs(), [c, b, A, B], dict=True) == []
# Result 2
uu = sp.solve(sp.Eq(g1*b*u, g2*q*(A + (g1*b/g2)*u)), u)[0]
assert sp.simplify(uu - (g2*A/(g1*b))*q/(1-q)) == 0
# Result 2b: derivatives at s = 0
s, d, al, nu = sp.symbols("s d alpha nu", positive=True)
F = nu**3*(sp.exp(d*s)-1)/al
assert sp.diff(F, s).subs(s, 0) == nu**3*d/al and sp.diff(F, s, 2).subs(s, 0) == nu**3*d**2/al
# countermodels, Result 1 (P1 = 1, Boltzmann ratio n/(n+1))
P2 = n/(n+1)
pl = k*n
assert sp.simplify(b*pl**2 - P2*b*pl*(pl+k)) == 0                        # quadratic rates
w = b*k*n/A                                                             # CSB model: B = 0
assert sp.simplify(b*pl - w*A) == 0 and sp.simplify(w - P2) != 0
delta = sp.symbols("delta", positive=True)
assert sp.simplify(b*pl - P2*((b*k-delta) + b*pl + delta)) == 0          # one-way drain
assert sp.simplify(b*pl - P2*((b*k-delta) + b*pl)) != 0                  # control: no pair balance
x, nu = sp.symbols("x nu", positive=True)
nb_ = 1/(sp.exp(x)-1)
assert sp.simplify(b*k*sp.exp(-x) - (nb_/(nb_+1))*(b*k)) == 0            # Wien, B = 0, A = b k
# fixed gap dropped: ratio e^-x/2, B = 2 b
assert sp.simplify(pl - P2/2*(2*k + 2*pl)) == 0
# Results 2 and 3 with u = nu^2 T (meets UBU, WSC, RJL), x = nu/T
u_ = nu**2*T
q_ = sp.exp(-nu/T)
down_ = sp.Symbol("v", positive=True)
assert sp.simplify(sp.diff(down_*sp.exp(nu**3/down_), down_, 2)) != 0    # RLU model: down rate not affine in u
thermal = nu**3/(sp.exp(nu/T) - 1)
assert sp.simplify(u_ - thermal) != 0                                   # form fails
assert sp.simplify((2*u_/(nu**3+u_))/q_) != 1                           # weights not thermal
drain = 2*u_/q_ - nu**3 - u_
assert sp.simplify(2*u_ - q_*((nu**3+u_) + drain)) == 0
assert all(drain.subs({nu: a_, T: t_}).evalf(30) > 0 for a_ in (sp.Rational(1, 10), 1, 10) for t_ in (sp.Rational(1, 100), 1, 100))
# WSC model keeps RJL and breaks nu^3
rep = nu**4/(sp.exp(nu**2/T) - 1)
assert sp.limit(rep/(nu**2*T), T, sp.oo) == 1
assert sp.simplify(rep - sp.exp(-nu**2/T)*(nu**4 + rep)) == 0
print("PASS F01")
