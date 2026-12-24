"""F05: loss per turn, the classical reaction parameter, and the quoted table."""
import sympy as sp

q, e0, c, g, be, rho, m, hbar, F = sp.symbols("q epsilon0 c gamma beta rho m hbar F", positive=True)
acc = (be*c)**2/rho                       # circle, a perpendicular to v
P6 = q**2*g**6*(acc**2 - be**2*acc**2)/(6*sp.pi*e0*c**3)
P = q**2*g**4*acc**2/(6*sp.pi*e0*c**3)
assert sp.simplify((P6 - P).subs(g, 1/sp.sqrt(1 - be**2))) == 0
U0 = sp.simplify(P*2*sp.pi*rho/(be*c))
assert sp.simplify(U0 - q**2*be**3*g**4/(3*e0*rho)) == 0
assert sp.simplify(U0 - q**2*be**3*g**2/(3*e0*rho)) != 0

# tau gamma F/(m c) = (2 alpha/3) chi
tau = q**2/(6*sp.pi*e0*m*c**3)
alpha = q**2/(4*sp.pi*e0*hbar*c)
chi = g*F*hbar/(m**2*c**3)
assert sp.simplify(tau*g*F/(m*c) - sp.Rational(2, 3)*alpha*chi) == 0

# NSLS-II table (measured, calculated) in kV: relative differences
rows = [(297, 287), (422, 412), (527, 538), (654, 664)]
diff = [sp.Rational(abs(a - b), b) for a, b in rows]
assert all(d < sp.Rational(36, 1000) for d in diff)
assert diff[0] > sp.Rational(3, 100) and all(d < sp.Rational(3, 100) for d in diff[1:])
print("PASS F05")
