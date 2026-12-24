"""R279/F05 exact checks: an added scalar breaks equal fall; the quoted error budget."""
import sympy as sp

G, M, r, aS, aX, aY = sp.symbols('G M r alpha_S alpha_X alpha_Y', real=True)
acc = lambda a: G*M/r**2*(1 + a*aS)
eta_XY = sp.simplify(2*(acc(aX) - acc(aY))/(acc(aX) + acc(aY)))
assert sp.simplify(eta_XY - 2*(aX - aY)*aS/(2 + (aX + aY)*aS)) == 0
assert eta_XY.subs(aY, aX) == 0 and eta_XY.subs(aS, 0) == 0
assert eta_XY.subs({aS: 1, aX: sp.Rational(1, 10), aY: 0}) != 0
q = sp.sqrt(sp.Rational(23, 10)**2 + sp.Rational(15, 10)**2)
assert sp.Rational(27, 10) < q < sp.Rational(28, 10)
print('F05 ok')
