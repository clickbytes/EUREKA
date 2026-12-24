"""R237/F02 exact checks: soft emission algebra."""
import sympy as sp

eta = sp.diag(-1, 1, 1, 1)
dot = lambda a, b: (a.T * eta * b)[0]
V = lambda *x: sp.Matrix([sp.Rational(v) for v in x])

# Lorentz shift of the polarization
q = sp.Matrix(sp.symbols('q0:4'))
L = sp.Matrix(sp.symbols('L0:4'))
g = sp.symbols('g1:5')
eh = [-1, -1, 1, 1]
ps = [sp.Matrix(sp.symbols(f'p{n}_0:4')) for n in range(4)]
pl = [eta*p for p in ps]
ql, Ll = eta*q, eta*L
shift = ql*Ll.T + Ll*ql.T     # delta epsilon_{mu nu}
for n in range(4):
    num = (ps[n].T * shift * ps[n])[0]
    assert sp.expand(num - 2*dot(ps[n], q)*dot(ps[n], L)) == 0

# Exact elastic kinematics: masses 12 and 15/4, |p| = 5
pa, pb = V(13, 5, 0, 0), V('25/4', -5, 0, 0)
pa2, pb2 = V(13, 3, 4, 0), V('25/4', -3, -4, 0)
assert dot(pa, pa) == dot(pa2, pa2) == -144
assert dot(pb, pb) == dot(pb2, pb2) == sp.Rational(-225, 16)
assert pa + pb == pa2 + pb2
legs = [(-1, pa), (-1, pb), (1, pa2), (1, pb2)]
M1 = sp.Matrix.hstack(*[e*p for e, p in legs])
assert M1.rank() == 3
ns = M1.nullspace()
assert len(ns) == 1 and ns[0] == sp.ones(4, 1)        # all four g equal
# with species labels a, b, a, b the condition is (ga - gb) q = 0
ga, gb = sp.symbols('ga gb')
res = M1 * sp.Matrix([ga, gb, ga, gb])
assert res == sp.expand((ga - gb)*(pa2 - pa)) and pa2 != pa
assert sp.solve(list(res), [gb], dict=True) == [{gb: ga}]
# negative control: forward scattering leaves ga, gb free
F = sp.Matrix.hstack(-pa, -pb, pa, pb)
assert F*sp.Matrix([ga, gb, ga, gb]) == sp.zeros(4, 1)

# helicity 1: charge conservation only, unequal charges allowed
e = sp.symbols('e1:5')
assert sp.Matrix([eh]).dot(sp.Matrix([2, -1, 2, -1])) == 0

# helicity 3: the gauge parameter is traceless, so sum eta g p p = c eta^-1 is enough
gs = sp.symbols('g0:4'); c = sp.Symbol('c')
tensor = sum((s*gn*p*p.T for gn, (s, p) in zip(gs, legs)), sp.zeros(4)) - c*eta.inv()
assert sp.solve(list(tensor), [*gs, c], dict=True) == [{x: 0 for x in (*gs, c)}]

# lowest-order exchange: 2(pa.pb)^2 - ma^2 mb^2 equals ma^2 mb^2 at relative rest
ma, mb, E = sp.symbols('ma mb E', positive=True)
amp = lambda Pa, Pb: 2*dot(Pa, Pb)**2 - dot(Pa, Pa)*dot(Pb, Pb)
rest = lambda m: sp.Matrix([m, 0, 0, 0])
assert sp.expand(amp(rest(ma), rest(mb)) - ma**2*mb**2) == 0
assert sp.expand(amp(rest(ma), sp.Matrix([E, sp.sqrt(E**2 - mb**2), 0, 0])) - ma**2*(2*E**2 - mb**2)) == 0

# Preferred-frame countermodel: spatial polarization, no shift to cancel
eps = sp.Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]])    # helicity 2 about z
p3 = V(3, 4, 0)
assert (p3.T*eps*p3)[0] != 0 and eps.trace() == 0 and eps*V(0, 0, 1) == sp.zeros(3, 1)
print('F02 ok')
