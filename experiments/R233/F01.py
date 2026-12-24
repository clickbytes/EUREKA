"""R233/F01 exact checks: Helmholtz conditions."""
import sympy as sp

t, x, y, u, w = sp.symbols('t x y u w')
X = (t, x, y, u, w)
q, v = (x, y), (u, w)
D0 = lambda F: sp.diff(F, t) + u*sp.diff(F, x) + w*sp.diff(F, y)

# Necessity for a generic L
L = sp.Function('L')(*X)
p = [L.diff(z) for z in v]
g = [[p[i].diff(v[j]) for j in range(2)] for i in range(2)]
h = [D0(p[i]) - L.diff(q[i]) for i in range(2)]
for i in range(2):
    for j in range(2):
        assert sp.expand(h[i].diff(v[j]) + h[j].diff(v[i]) - 2*D0(g[i][j])) == 0
        assert sp.expand(h[i].diff(q[j]) - h[j].diff(q[i])
                         - D0(h[i].diff(v[j]) - h[j].diff(v[i]))/2) == 0

# gPhi identity: linearised self-adjointness modulo Gamma g = gN + N^T g
f = sp.Matrix([sp.Function('f1')(*X), sp.Function('f2')(*X)])
a, b, c = [sp.Function(n)(*X) for n in 'abc']
G = sp.Matrix([[a, b], [b, c]])
Gam = lambda F: D0(F) + f[0]*sp.diff(F, u) + f[1]*sp.diff(F, w)
N = -f.jacobian(v)/2
Phi = -f.jacobian(q) - N*N - N.applyfunc(Gam)
M1, M0 = 2*G*N, -G*f.jacobian(q)
Gg = G*N + N.T*G                       # H2 value of Gamma g
lhs = M0 - M0.T - ((Gg*N + G*N.applyfunc(Gam)) - (Gg*N + G*N.applyfunc(Gam)).T)/2 * 1
half = (Gg*N + G*N.applyfunc(Gam) - N.applyfunc(Gam).T*G - N.T*Gg)   # Gamma(gN - N^T g)
lhs = M0 - M0.T - half
assert (lhs - (G*Phi - (G*Phi).T)).expand() == sp.zeros(2)

# Full equivalence on jets: third line = gPhi antisymmetry + multiples of the H2 defect
Lg = sp.Function('Lg')(*X)
gv = sp.Matrix(2, 2, lambda i, j: Lg.diff(v[i]).diff(v[j]))      # symmetric and H1
hv = -gv*f
Om = gv*N - N.T*gv
S3 = gv*Phi - (gv*Phi).T
E2 = gv.applyfunc(Gam) - gv*N - N.T*gv
T3 = sp.Matrix(2, 2, lambda i, j: hv[i].diff(q[j]) - hv[j].diff(q[i]) - D0(Om[i, j]))
tail = sp.Matrix(2, 2, lambda i, j: sum(f[k]*(E2[i, k].diff(v[j]) - E2[j, k].diff(v[i]))
                                      for k in range(2)))
rest = T3 - S3 + (E2*N - N.T*E2)
assert (rest + tail).expand() == sp.zeros(2)
assert rest.expand() != sp.zeros(2)                              # the H2 terms are needed

# Residual: E[a.v - phi] is the Lorentz-type force
a1, a2, ph = [sp.Function(n)(t, x, y) for n in ('A1', 'A2', 'phi')]
L1 = a1*u + a2*w - ph
r = [D0(L1.diff(v[i])) - L1.diff(q[i]) for i in range(2)]
A = [a1, a2]
for i in range(2):
    want = sum((A[i].diff(q[j]) - A[j].diff(q[i]))*v[j] for j in range(2)) + A[i].diff(t) + ph.diff(q[i])
    assert sp.expand(r[i] - want) == 0

# Converse on a nonlinear example: h-conditions equivalent to H1-H4
Lx = (1 + x**2)*u**2/2 + u*w*y + (2 + t**2)*w**2/2 + u**4/12 + x*y*w - x**2*y
P = [sp.diff(Lx, z) for z in v]
gm = sp.Matrix(2, 2, lambda i, j: sp.diff(P[i], v[j]))
hm = sp.Matrix([D0(P[i]) - sp.diff(Lx, q[i]) for i in range(2)])
fm = (-gm.inv()*hm).applyfunc(sp.cancel)


def conditions(gm, fm):
    Ga = lambda F: D0(F) + fm[0]*sp.diff(F, u) + fm[1]*sp.diff(F, w)
    Nm = -fm.jacobian(v)/2
    Ph = -fm.jacobian(q) - Nm*Nm - Nm.applyfunc(Ga)
    e2 = gm.applyfunc(Ga) - gm*Nm - Nm.T*gm
    e3 = gm*Ph - (gm*Ph).T
    point = {t: sp.Rational(1, 3), x: sp.Rational(2, 7), y: sp.Rational(3, 5),
             u: sp.Rational(1, 2), w: sp.Rational(4, 9)}
    return [sp.simplify(z.subs(point)) for z in list(e2) + list(e3)]


assert all(z == 0 for z in conditions(gm, fm))
assert any(z != 0 for z in conditions(gm, fm + sp.Matrix([w*x, 0])))   # negative control

# One degree of freedom
m, gam, om = sp.symbols('m gamma omega', positive=True)
Q = sp.Function('q')(t)
Lc = sp.exp(gam*t)*m*(Q.diff(t)**2 - om**2*Q**2)/2
E = sp.diff(Lc.diff(Q.diff(t)), t) - Lc.diff(Q)
assert sp.simplify(E - m*sp.exp(gam*t)*(Q.diff(t, 2) + gam*Q.diff(t) + om**2*Q)) == 0
Lv = Q.diff(t)*sp.log(Q.diff(t)) - gam*Q
E = sp.diff(Lv.diff(Q.diff(t)), t) - Lv.diff(Q)
assert sp.simplify(E - (Q.diff(t, 2) + gam*Q.diff(t))/Q.diff(t)) == 0
print('PASS R233/F01')
