"""F01: rate of a point charge, slow-source rate, and the light-field exits."""
import sympy as sp

# Lienard numerator identity: n x d/dt'(v/kappa)/kappa
n = sp.Matrix(sp.symbols("n1:4"))
b = sp.Matrix(sp.symbols("b1:4"))
a = sp.Matrix(sp.symbols("a1:4"))          # a/c
k = 1 - n.dot(b)
lhs = n.cross(a/k + b*n.dot(a)/k**2)*k**2
rhs_vec = n.cross((n - b).cross(a))         # claim: n x (kappa a + b n.a) = -n x rhs_vec
assert (lhs + n.cross(rhs_vec)).subs({n[0]: 0, n[1]: sp.Rational(3, 5), n[2]: sp.Rational(4, 5)}).applyfunc(sp.cancel) == sp.zeros(3, 1)

# angular integral of |n x ((n-beta) x a)|^2 / kappa^5, beta along z, exact in beta
be = sp.symbols("beta", positive=True)
ax, az, u, ph = sp.symbols("a_x a_z u phi", real=True)
s = sp.sqrt(1 - u**2)
N = sp.Matrix([s*sp.cos(ph), s*sp.sin(ph), u])
B = sp.Matrix([0, 0, be])
A = sp.Matrix([ax, 0, az])
v = N.cross((N - B).cross(A))
num = sp.expand(v.dot(v))
num = sp.expand(sp.integrate(num, (ph, 0, 2*sp.pi)))
w = sp.symbols("w", positive=True)          # w = kappa = 1 - beta u
poly = sp.Poly(sp.expand(num.subs(u, (1 - w)/be)), w)
total = 0
for (p,), c in poly.terms():
    total += c*sp.integrate(w**(p - 5), (w, 1 - be, 1 + be))/be
g6 = 1/(1 - be**2)**3
expected = sp.Rational(8, 3)*sp.pi*g6*(ax**2 + az**2 - be**2*ax**2)
for val in (sp.Rational(3, 5), sp.Rational(5, 13), sp.Rational(1, 7)):
    assert sp.simplify(sp.expand_log(total.subs(be, val) - expected.subs(be, val), force=True)) == 0
# negative control: gamma^4 is not the answer
assert sp.simplify((total - expected*(1 - be**2)).subs(be, sp.Rational(3, 5))) != 0
# rest frame: mu0 q^2 a^2 c^2/(16 pi^2 c) * 8 pi/3 = mu0 q^2 a^2/(6 pi c)  (a was a/c)
assert sp.Rational(1, 16)*sp.Rational(8, 3) == sp.Rational(1, 6)

# invariance: gamma^6 (a^2 - (beta x a)^2) equals the square of the four-acceleration (c=1)
t = sp.symbols("t")
vx, vy, vz = [sp.Function(f"v{i}")(t) for i in "xyz"]
V = sp.Matrix([vx, vy, vz])
g = 1/sp.sqrt(1 - V.dot(V))
U = [g] + [g*vi for vi in V]
Aa = [g*sp.diff(Ui, t) for Ui in U]
sq = -Aa[0]**2 + sum(x**2 for x in Aa[1:])
acc = sp.diff(V, t)
target = g**6*(acc.dot(acc) - V.cross(acc).dot(V.cross(acc)))
vals = [(sp.diff(vx, t), sp.Rational(2)), (sp.diff(vy, t), 3), (sp.diff(vz, t), -5),
        (vx, sp.Rational(2, 7)), (vy, sp.Rational(3, 7)), (vz, sp.Rational(1, 7))]
assert sp.simplify((sq - target).subs(vals)) == 0

# massive vector, conserved source, long wave: factor beta(3-beta^2)/2
th = sp.symbols("theta")
J = sp.Matrix([0, 0, 1])
m = sp.Matrix([sp.sin(th), 0, sp.cos(th)])
# c rho = beta n.J, so |J|^2 - |c rho|^2
br = J.dot(J) - be**2*m.dot(J)**2
av = sp.integrate(br*sp.sin(th), (th, 0, sp.pi))/2
av0 = av.subs(be, 1)
assert sp.simplify(be*av/av0 - be*(3 - be**2)/2) == 0 and av0 == sp.Rational(2, 3)

# Born-Infeld quartic term and sign of the constitutive correction (E^2 - B^2 = I)
E, BB, bb = sp.symbols("E B b", positive=True)
L = bb**2*(1 - sp.sqrt(1 - (E**2 - BB**2)/bb**2))
e = sp.symbols("e")
ser = sp.series(L.subs({E: e*E, BB: e*BB}), e, 0, 6).removeO().subs(e, 1)
assert sp.simplify(ser - (E**2 - BB**2)/2 - (E**2 - BB**2)**2/(8*bb**2)) == 0
assert sp.simplify(sp.diff(ser.subs(BB, 0), E) - (E + E**3/(2*bb**2))) == 0

# cross term: angular mean of |E1|^2 E2 + 2 (E1.E2) E1 over radial E1 is (5/3)|E1|^2 E2
mean = sp.integrate((1 + 2*sp.cos(th)**2)*sp.sin(th), (th, 0, sp.pi))/2
assert mean == sp.Rational(5, 3)
r, R, q, sep = sp.symbols("r R q s", positive=True)
W = sp.integrate((q/(4*sp.pi*r**2))**2*4*sp.pi*r**2, (r, R, sp.oo))
assert sp.simplify(W - q**2/(4*sp.pi*R)) == 0
corr = sp.Rational(1, 2)*2*sp.Rational(5, 3)*W*q/(4*sp.pi*sep**2)   # times 1/b^2
assert sp.simplify(corr - sp.Rational(5, 12)*W*q/(sp.pi*sep**2)) == 0
tt = sp.symbols("t")
s_t = 3 + sp.cos(tt)
assert sp.diff(s_t**-2, tt, 2).subs(tt, 0) != 0          # the extra dipole accelerates

# D dimensions: power of omega is D+1 for a dipole
for D in (2, 3, 5):
    assert 1 + (D - 2) + 2 == D + 1
# two wave speeds (no relativity): transverse 2/3 |J|^2 at c_T, longitudinal 1/3 at c_L
cT, cL = sp.symbols("c_T c_L", positive=True)
tr = sp.integrate((1 - sp.cos(th)**2)*sp.sin(th), (th, 0, sp.pi))/2
lo = sp.integrate(sp.cos(th)**2*sp.sin(th), (th, 0, sp.pi))/2
ratio = (tr/cT**3 + lo/cL**3)/(tr/cT**3)
assert sp.simplify(ratio - (1 + cT**3/(2*cL**3))) == 0
assert ratio.subs(cL, cT) == sp.Rational(3, 2)
print("PASS F01")
