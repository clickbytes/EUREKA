"""R294/F01: momentum balance from Maxwell stress, Thomson amplitude, countermodels (exact)."""
import sympy as sp

# stress flux of (uniform E) x (Coulomb field of q) over a sphere of radius r
th, ph, r, q, e0, c, w, M = sp.symbols("theta phi r q epsilon0 c omega M", positive=True)
E = sp.Matrix(sp.symbols("Ex Ey Ez"))
n = sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)])
e = q*n/(4*sp.pi*e0*r**2)
T = e0*(E*e.T + e*E.T - sp.eye(3)*E.dot(e))
integrand = (T*n)*r**2*sp.sin(th)
F = integrand.applyfunc(lambda x: sp.integrate(sp.integrate(sp.expand(x), (ph, 0, 2*sp.pi)), (th, 0, sp.pi)))
assert sp.simplify(F - q*E) == sp.zeros(3, 1)

# dipole d = qX + d_int ; dipole wave: f = (omega^2/(4 pi eps0 c^2)) d/E0 along the polarisation
def f(alpha):  # alpha = d/E0
    return sp.simplify(w**2*alpha/(4*sp.pi*e0*c**2))
rq = q**2/(4*sp.pi*e0*M*c**2)
a, w0 = sp.symbols("a omega0", positive=True)
bounded = a/(1 - w**2/w0**2)
assert sp.limit(f(-q**2/(M*w**2) + bounded), w, 0) == -rq

# IGP: two free charges
q1, q2 = sp.symbols("q1 q2", real=True)
m1, m2 = sp.symbols("m1 m2", positive=True)
free = f(-(q1**2/m1 + q2**2/m2)/w**2)
whole = f(-(q1 + q2)**2/((m1 + m2)*w**2))
gap = sp.factor(free - whole)
assert sp.simplify(gap + (q1*m2 - q2*m1)**2/(m1*m2*(m1 + m2))/(4*sp.pi*e0*c**2)) == 0
assert free.subs({q1: 1, q2: -1}) != 0 and whole.subs({q1: 1, q2: -1}) == 0
# same pair on a spring: the relative mode is bounded, the whole-body value returns
mu = m1*m2/(m1 + m2)
qr = (q1*m2 - q2*m1)/(m1 + m2)
spring = f(-(q1 + q2)**2/((m1 + m2)*w**2) + qr**2/(mu*(w0**2 - w**2)))
assert sp.simplify(sp.limit(spring, w, 0) - whole) == 0

# NOF: held by a support spring -> amplitude vanishes
assert sp.limit(f(q**2/(M*(w0**2 - w**2))), w, 0) == 0
# NWT: momentum balance kept, but P = tau X'' (no constant inertia) -> amplitude diverges
tau, lam, p, I0, mm = sp.symbols("tau lambda p I m", positive=True)
X = q/((-sp.I*w)*tau*(-w**2))                       # per unit E
assert sp.simplify((-sp.I*w)*(tau*(-w**2)*X) - q) == 0
assert sp.limit(sp.Abs(f(q*X)), w, 0, "+") == sp.oo
# M X'' = lambda q E -> wrong coefficient: breaks CON (Maxwell momentum) or MXS (lambda times it)
assert f(-lam*q**2/(M*w**2)) == -lam*rq and (-lam*rq).subs(lam, 2) != -rq
# IGP, electric: charged body with a free permanent dipole (perpendicular)
assert sp.simplify(f(-q**2/(M*w**2) - p**2/(I0*w**2)) + rq + p**2/(4*sp.pi*e0*I0*c**2)) == 0
# IGP, magnetic: free needle, I theta'' = m B, B = E/c; dipole wave with d -> m/c
m_ind = mm*(mm/c)/(I0*(-w**2))
fm = sp.simplify(f(m_ind/c))
assert fm == -mm**2/(4*sp.pi*e0*I0*c**4) and w not in fm.free_symbols
# negative control: a wrong mass does not satisfy the limit
assert sp.limit(f(-q**2/(M*w**2) + bounded), w, 0) != -2*rq
print("PASS F01")
