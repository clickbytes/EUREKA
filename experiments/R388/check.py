"""Exact controls for near-null positive states and fixed measurement tolerance."""
import sympy as sp

A, B, E, delta = sp.symbols("A B E delta", positive=True)
eta = sp.log(A/B)/4
shift = sp.exp(2*eta)
assert sp.simplify(A/shift-B*shift) == 0
assert sp.simplify(A/shift+B*shift - 2*sp.sqrt(A*B)) == 0
speed = (sp.sqrt(A)-sp.sqrt(B))/(sp.sqrt(A)+sp.sqrt(B))
assert sp.simplify(speed-(shift-1)/(shift+1)) == 0
assert sp.simplify(speed.subs(A, B)) == 0
assert sp.limit(speed, B, 0, dir="+") == 1
assert sp.limit(eta, B, 0, dir="+") == sp.oo
metric = sp.diag(-1, 1)
block = sp.Matrix([[A+B, A-B], [A-B, A+B]])*metric
lam = sp.symbols("lam")
assert sp.expand(block.charpoly(lam).as_expr() - (lam**2-4*A*B)) == 0
assert block.subs(B, 0)**2 == sp.zeros(2)
assert block.subs({A: 0, B: 0}) == sp.zeros(2)
fixed = eta.subs(A, E-B)
assert sp.simplify(sp.diff(fixed, B)+E/(4*B*(E-B))) == 0
J = sp.symbols("J", real=True)
assert sp.simplify(sp.diff(fixed.subs(B, (E-J)/2), J)-E/(2*(E**2-J**2))) == 0
N = sp.symbols("N", integer=True, positive=True)
assert sp.simplify(((E-delta/N**4)/(delta/N**4))/((E-delta)/delta)
                   - N**4*(E-delta/N**4)/(E-delta)) == 0
assert speed.subs({A: 16, B: 1}) == sp.Rational(3, 5)
assert 2*sp.sqrt(16) == 8
assert (17-sp.Rational(1, 16))/sp.Rational(1, 16) == 271
assert sp.Rational(271, 16) > 2**4
bx = sp.symbols("bx", real=True)
reading = (E-B)*(1-bx)**2+B*(1+bx)**2
assert sp.expand(reading-E*(1-bx)**2-4*B*bx) == 0
assert sp.diff(reading, B).subs(bx, 0) == 0
print("R388 zero flux, eigenvalues, null boundary, rapidity derivatives and resolution controls PASS")
