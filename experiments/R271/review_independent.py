"""Independent exact checks for the R271 review. No author code is imported."""
import sympy as sp

R_ = sp.Rational
u, ph, t = sp.symbols("u phi t", real=True)

# 1. Point charge: angular integral per emission time, beta = 3/5 along z, any a
be = R_(3, 5)
ax, ay, az = sp.symbols("ax ay az", real=True)
s = sp.sqrt(1 - u**2)
n = sp.Matrix([s*sp.cos(ph), s*sp.sin(ph), u])
b = sp.Matrix([0, 0, be])
a = sp.Matrix([ax, ay, az])
v = n.cross((n - b).cross(a))
num = sp.expand(v.dot(v))
num = sp.expand(sp.integrate(num, (ph, 0, 2*sp.pi)))
w = sp.symbols("w", positive=True)                      # w = 1 - be*u
poly = sp.Poly(sp.expand(num.subs(u, (1 - w)/be)), w)
def integral(power):
    return sp.expand_log(sum(c*sp.integrate(w**(p - power), (w, 1 - be, 1 + be))/be
                             for (p,), c in poly.terms()), force=True)
g6 = 1/(1 - be**2)**3
want = R_(8, 3)*sp.pi*g6*(a.dot(a) - b.cross(a).dot(b.cross(a)))
assert sp.simplify(integral(5) - want) == 0
assert sp.simplify(integral(6) - want) != 0             # reception-time power is another number

# 2. Shell: sphere mean of the outgoing wave, observer outside (r > R)
k, r, R, x = sp.symbols("k r R x", positive=True)
mean = sp.integrate(sp.exp(sp.I*k*x), (x, r - R, r + R), conds="none")/(2*r*R)   # x = distance
assert sp.simplify((mean - sp.exp(sp.I*k*r)/r*sp.sin(k*R)/(k*R)).rewrite(sp.exp)) == 0
# hence every harmonic with k_n R = pi n m vanishes everywhere outside, not only far away
assert all(sp.sin(sp.pi*i*m) == 0 for i in range(1, 7) for m in range(1, 4))
assert sp.sin(sp.pi*R_(3, 2)) != 0                      # control: m = 3/2 radiates at n = 1

# 3. Born-Infeld two shells: cross term and first-order change of the slow power
th = sp.symbols("theta")
e1 = sp.Matrix([sp.sin(th), 0, sp.cos(th)])
e2 = sp.Matrix([0, 0, 1])
cross = e2 + 2*e1.dot(e2)*e1
avg = sp.integrate(cross[2]*sp.sin(th), (th, 0, sp.pi))/2
assert avg == R_(5, 3)
q, W, bb = sp.symbols("q W b", positive=True)
S = sp.Function("s")(t)
d = -q*S + R_(1, 2)/bb**2*2*avg*W*q/(4*sp.pi*S**2)     # two shells
acc = sp.symbols("acc", nonzero=True)
dd = d.diff(t, 2).subs(S.diff(t, 2), acc).subs(S.diff(t), 0)
eps = sp.symbols("eps")
ratio = sp.cancel(((dd/(-q*acc))**2).subs(bb, 1/sp.sqrt(eps)))
first = sp.simplify(sp.diff(ratio, eps).subs(eps, 0))
assert sp.simplify(first - 5*W/(3*sp.pi*S**3)) == 0 and first != 0

# 4. Covariant extra force: u.d/ds(da/ds - 3/2 (a.a/c^2) u) = 0 for a general 3D path
c = sp.symbols("c", positive=True)
f = [sp.Function(f"w{i}")(t) for i in range(3)]
U = c*sp.Matrix([sp.sqrt(1 + sum(y**2 for y in f))] + f)
dot = lambda p, q_: -p[0]*q_[0] + p[1]*q_[1] + p[2]*q_[2] + p[3]*q_[3]
A = U.diff(t)
B = A.diff(t) - R_(3, 2)*dot(A, A)/c**2*U
expr = dot(U, B.diff(t))
subs = []
for order in (3, 2, 1):
    for i, y in enumerate(f):
        subs.append((y.diff(t, order), R_(2*order + i - 3, 7 + i)))
for i, y in enumerate(f):
    subs.append((y, [R_(2, 3), R_(-1, 3), R_(2, 3)][i]))
assert sp.simplify(expr.subs(subs)) == 0
assert sp.simplify(dot(U, (A.diff(t) + R_(3, 2)*dot(A, A)/c**2*U).diff(t)).subs(subs)) != 0

# 5. A constant v x h force does no work but gives momentum (displacement x h)
X = sp.Matrix([3*t**2 - 2*t**3, 0, 0])                  # rest to rest on [0, 1]
V = X.diff(t)
h = sp.Matrix([0, 0, 1])
assert V.cross(h).dot(V) == 0
assert V.cross(h).integrate((t, 0, 1)) != sp.zeros(3, 1)

# 6. Standing wave
om, d0, E0 = sp.symbols("omega d0 E0", positive=True)
T = 2*sp.pi/om
D = d0*sp.cos(om*t)
out = sp.integrate(D.diff(t, 2)**2/(6*sp.pi) - D.diff(t)*(-E0*sp.sin(om*t)), (t, 0, T))/T
assert sp.simplify(out - (om**4*d0**2/(12*sp.pi) - om*d0*E0/2)) == 0

# 7. Massive vector and scalar charge
beta = sp.symbols("beta", positive=True)
angle = lambda g: sp.integrate(g*sp.sin(th), (th, 0, sp.pi))/2
m_ = beta*angle(1 - beta**2*sp.cos(th)**2)/angle(1 - sp.cos(th)**2)
assert sp.simplify(m_ - beta*(3 - beta**2)/2) == 0
assert 4*sp.pi*angle(sp.cos(th)**2)/(16*sp.pi**2) == 1/(12*sp.pi)

# Second round
# 8. Vector light with two wave speeds (relativity dropped), Coulomb potential auxiliary.
#    L = Adot^2/2 - cT^2 (curl A)^2/2 - cL^2 (div A)^2/2 + |grad A0|^2/2 - rho A0 + J.A
cT, cL, amp = sp.symbols("cT cL amp", positive=True)
transverse = 2*sp.pi*sp.integrate((1 - u**2), (u, -1, 1))*amp**2/(16*sp.pi**2*cT**3)
longitudinal = 2*sp.pi*sp.integrate(u**2, (u, -1, 1))*amp**2/(16*sp.pi**2*cL**3)
assert sp.simplify(transverse - amp**2/(6*sp.pi*cT**3)) == 0          # Larmor part
ratio2 = sp.simplify((transverse + longitudinal)/transverse)
assert sp.simplify(ratio2 - 1 - cT**3/(2*cL**3)) == 0
assert ratio2.subs(cL, cT) == sp.Rational(3, 2)                        # one cone, still not Larmor
assert sp.limit(ratio2, cL, sp.oo) == 1                                # Coulomb-gauge Maxwell
# no gauge symmetry: a gradient shift changes div A unless cL = 0
kv = sp.Matrix(sp.symbols("k1:4", real=True))
assert sp.expand(cL**2*kv.dot(kv)**2) != 0

# 9. d(v^2 v)/dt: total-derivative work, but impulse [v^2 v] between different end speeds
vv = sp.Matrix([sp.Function(f"v{i}")(t) for i in range(3)])
G = (vv.dot(vv)*vv).diff(t)
assert sp.simplify(G.dot(vv) - (sp.Rational(3, 4)*vv.dot(vv)**2).diff(t)) == 0

# 10. Stored momentum f(s)u + h(s)a: u.dB/ds = -c^2 f'(s) sdot - h s
ss, sdot, fp, hh = sp.symbols("s sdot fp h")
condition = -c**2*fp*sdot - hh*ss
assert sp.solve([condition.subs({sdot: 0, ss: 1}), condition.subs({sdot: 1, ss: 1})], [fp, hh]) == {fp: 0, hh: 0}

print("PASS R271 review")
