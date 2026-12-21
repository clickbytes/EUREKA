"""Exact R86/T03 periodic transfer and T04 radial null checks."""
import sympy as s
import mpmath as mp

x, k, mu, g = s.symbols('x k mu g', positive=True, real=True)
T = -36 * (1 + s.cos(2*k*x))
psi = -36*g/mu**2 - 36*g*s.cos(2*k*x)/(mu**2 + 4*k**2)
helm = s.trigsimp(s.diff(psi, x, 2) - mu**2*psi + g*T)
assert helm == 0
W = 1 + s.cos(2*k*x)
mean = lambda h: s.integrate(s.expand_trig(h), (x, 0, s.pi/k)) / (s.pi/k)
assert s.simplify(mean(W)-1) == 0
weighted = s.simplify(mean(W*psi))
assert s.simplify(weighted - (-36*g/mu**2 - 18*g/(mu**2 + 4*k**2))) == 0
assert s.simplify(mean(psi) - (-36*g/mu**2)) == 0
shifted = s.simplify(mean((1-s.cos(2*k*x))*psi))
assert s.simplify(shifted - (-36*g/mu**2 + 18*g/(mu**2 + 4*k**2))) == 0
# Fourier route: each mode has eigenvalue -(q^2+mu^2).
assert s.simplify((-mu**2)*(-36*g/mu**2) + g*(-36)) == 0
assert s.simplify((-(mu**2+4*k**2))*(-36*g/(mu**2+4*k**2)) + g*(-36)) == 0
# Random relative phase removes the coherent spatial harmonic.
phase, t = s.symbols('phase t', real=True)
field = 2*s.cos(t- k*x) + 2*s.cos(t+k*x+phase)
T_phase = s.simplify(-9*s.integrate(s.expand_trig(field**2), (t, 0, 2*s.pi))/(2*s.pi))
T_incoherent = s.simplify(s.integrate(s.expand_trig(T_phase), (phase, 0, 2*s.pi))/(2*s.pi))
assert s.trigsimp(T_incoherent + 36) == 0
psi_incoherent = -36*g/mu**2
assert s.simplify(mean(W*psi_incoherent)-mean(psi_incoherent)) == 0
# k -> 0 merges both harmonics; positive mu gives constant source/response.
assert s.simplify(s.limit(psi, k, 0) - (-72*g/mu**2)) == 0
print('PASS periodic ODE and Fourier routes; uniform, weighted, shifted detector means')
print('mu=0: nonzero mean source violates periodic Poisson solvability; zero mode has no unique constant')

# T04: three spherical shells, two distinct positive ranges. Their exact
# kernel-value cross product is a nonzero null vector for both charges.
def q(M, r):
    return s.sinh(M*r)/(M*r)
M1, M2 = s.Integer(1), s.Integer(2)
rs = [s.Integer(1), s.Integer(2), s.Integer(3)]
a = [q(M1, r) for r in rs]
b = [q(M2, r) for r in rs]
c = [s.simplify(a[1]*b[2]-a[2]*b[1]),
     s.simplify(a[2]*b[0]-a[0]*b[2]),
     s.simplify(a[0]*b[1]-a[1]*b[0])]
A0,A1,A2,B0,B1,B2=s.symbols('A0 A1 A2 B0 B1 B2')
generic_cross=[A1*B2-A2*B1,A2*B0-A0*B2,A0*B1-A1*B0]
assert s.expand(sum(ai*ci for ai, ci in zip([A0,A1,A2], generic_cross))) == 0
assert s.expand(sum(bi*ci for bi, ci in zip([B0,B1,B2], generic_cross))) == 0
assert s.N(c[0], 30) != 0
# Source measure has nonzero radial structure and is not the zero measure.
assert len(set(rs)) == 3 and c[0] != 0

mp.mp.dps = 60
cv = [mp.mpf(str(s.N(ci, 60))) for ci in c]
def qmp(M, r): return mp.sinh(M*r)/(M*r)
charges = [sum(cv[i]*qmp(M, i+1) for i in range(3)) for M in (1, 2)]
resid = max(abs(v) for v in charges)
scale = max(mp.mpf(1), sum(abs(cv[i]*qmp(M, i+1)) for i in range(3) for M in (1, 2)))
assert resid/scale < mp.mpf('1e-50')
print('T04 exact shell weights:', [str(s.N(ci, 12)) for ci in c])
print('T04 60-digit max charge residual:', mp.nstr(resid, 8), 'normalized:', mp.nstr(resid/scale, 8))
print('PASS two calibrated ranges admit a nonzero three-shell radial null source')

# Add known total signed trace as a third independent measurement. Four
# shells give a 3x4 matrix with a nonzero cofactor null vector.
r2 = [s.Integer(1), s.Integer(2), s.Integer(3), s.Integer(4)]
rows = [[s.Integer(1) for _ in r2],
        [q(M1, rr) for rr in r2],
        [q(M2, rr) for rr in r2]]
null4 = []
for j in range(4):
    minor = s.Matrix([[row[i] for i in range(4) if i != j] for row in rows]).det()
    null4.append(s.simplify((-1)**j * minor))
# Cofactor identity: a row dotted with its signed maximal minors vanishes.
U = s.symbols('U0:4')
V = s.symbols('V0:4')
Z = s.symbols('Z0:4')
generic = s.Matrix([U, V, Z])
generic_null = [(-1)**j * generic[:, [i for i in range(4) if i != j]].det()
                for j in range(4)]
assert all(s.expand(sum(row[j]*generic_null[j] for j in range(4))) == 0
           for row in generic.tolist())
assert s.N(null4[0], 30) != 0

mp.mp.dps = 60
nv = [mp.mpf(str(s.N(ci, 60))) for ci in null4]
def hmp(M, r): return mp.sinh(M*r)/(M*r)
constraints = [sum(nv),
               sum(nv[i]*hmp(1, i+1) for i in range(4)),
               sum(nv[i]*hmp(2, i+1) for i in range(4))]
resid4 = max(abs(v) for v in constraints)
scale4 = max(mp.mpf(1), sum(abs(v) for v in nv),
             sum(abs(nv[i]*hmp(M, i+1)) for i in range(4) for M in (1, 2)))
assert resid4/scale4 < mp.mpf('1e-50')
# Positive baseline plus a finite nonzero null perturbation preserves
# nonnegative shell trace weights and known total while both charges persist.
baseline = [mp.mpf(300)]*4
perturbed = [baseline[i] + nv[i]/10 for i in range(4)]
assert all(v > 0 for v in perturbed)
assert abs(sum(perturbed)-sum(baseline)) < mp.mpf('1e-50')
for M in (1, 2):
    qb = sum(baseline[i]*hmp(M, i+1) for i in range(4))
    qp = sum(perturbed[i]*hmp(M, i+1) for i in range(4))
    assert abs(qp-qb)/max(mp.mpf(1),abs(qb)) < mp.mpf('1e-50')
print('T04 known-total four-shell null weights:', [str(s.N(ci, 12)) for ci in null4])
print('T04 60-digit max total/charge residual:', mp.nstr(resid4, 8),
      'normalized:', mp.nstr(resid4/scale4, 8))
print('T04 positive baseline/perturbation: total and two charges unchanged')
print('PASS known total plus two ranges admit a nonzero four-shell null source')
