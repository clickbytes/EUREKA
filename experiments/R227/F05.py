import sympy as sp

x, y, z, b = sp.symbols('x y z b', real=True)
rr = sp.sqrt(x*x+y*y+z*z)
U = -(1/rr + b*(3*z*z-rr**2)/rr**5)
assert sp.simplify(sum(sp.diff(U, t, 2) for t in (x, y, z))) == 0
assert sp.simplify(U - U.subs({x: -x, y: -y, z: -z}, simultaneous=True)) == 0
# not isotropic
assert sp.simplify(U.subs({x: 2, y: 0, z: 0}) - U.subs({x: 0, y: 0, z: 2})).subs(b, 1) != 0
# radial derivative: attraction for r^2 > 6|b|
r, c = sp.symbols('r c', real=True)
W = -(1/r + b*(3*c*c-1)/r**3)
dW = sp.diff(W, r)
assert sp.simplify(dW - (r**2 + 3*b*(3*c*c-1))/r**4) == 0
assert max(abs(3*(3*cc*cc-1)) for cc in (0, 1)) == 6

# angle-dependent central law: divergence free, even, not isotropic, no potential
cc = 1 + b*z*z/rr**2
field = [-cc*t/rr**3 for t in (x, y, z)]
assert sp.simplify(sum(sp.diff(f, t) for f, t in zip(field, (x, y, z)))) == 0
flip = {x: -x, y: -y, z: -z}
assert all(sp.simplify(f.subs(flip, simultaneous=True) + f) == 0 for f in field)
assert sp.simplify(sp.diff(field[0], z) - sp.diff(field[2], x)) != 0

# apsidal angle pi/sqrt(3+r f'/f)
rs = sp.symbols('rs', positive=True)
def cond(f):
    return sp.simplify(3 + rs*sp.diff(f, rs)/f)
for D in (2, 3, 4):
    assert cond(rs**(1-D)) == 4 - D
assert cond(1/rs) == 2
d = sp.symbols('delta')
assert sp.series(2*sp.pi/sp.sqrt(1-d) - 2*sp.pi, d, 0, 2).removeO() == sp.pi*d
al, lam = sp.symbols('alpha lam', positive=True)
force = (1 + al*(1+rs/lam)*sp.exp(-rs/lam))/rs**2
adv = 2*sp.pi/sp.sqrt(cond(force)) - 2*sp.pi
first = sp.simplify(sp.diff(adv, al).subs(al, 0))
assert sp.simplify(first - sp.pi*(rs/lam)**2*sp.exp(-rs/lam)) == 0
# delta/2 relation and arithmetic of the lunar reading
assert 2*sp.Rational('1.6e-11') == sp.Rational('3.2e-11')
# p=3 advance is not zero (negative control)
assert cond(1/rs) != 1
print('F05 ok')
