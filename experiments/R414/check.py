"""Exact controls for a pressure law, with singular cases checked before inversion."""
import sympy as sp

C, f, z, lam = sp.symbols("C f z lam", positive=True)
F = f*z+lam*z**2
K = C-F+z*sp.diff(F, z)
h = z*sp.diff(F, z)
G = 4*K-h
b = z*sp.diff(F, z, 2)/sp.diff(F, z)
D = sp.expand(G-z*sp.diff(G, z))
d = h/(4*K)
assert sp.expand(K-C-lam*z**2) == 0
assert sp.expand(G-4*C+f*z-2*lam*z**2) == 0
assert D == 4*C-2*lam*z**2
assert sp.simplify((f+2*lam*z)*(D-b*G)-4*C*f+8*lam**2*z**3) == 0
assert sp.simplify(1-d - G/(4*K)) == 0
assert sp.simplify(1-3*d*b-D/(4*K)) == 0


def state(f_value, coefficient):
    point = {C: 1, f: f_value, z: 1, lam: coefficient}
    return tuple(sp.simplify(value.subs(point)) for value in (K, h, G, D, b, d))


r = sp.Rational
regular = state(1, r(1, 8))
assert regular == (r(9, 8), r(5, 4), r(13, 4), r(15, 4), r(1, 5), r(5, 18))
assert regular[4]*regular[2]/regular[3] == r(13, 75)
assert regular[4]*regular[5] == r(1, 18)
assert sp.simplify((D-b*G).subs({C: 1, f: 1, lam: r(1, 8)})-(16-z**3/2)/(4+z)) == 0
assert sp.expand(G.subs({C: 1, f: 1, lam: r(1, 8)})-3-(z-2)**2/4) == 0
assert 32 < 4**3
for coefficient_f, value, target in [(1, r(15, 8), r(405, 19)),
                                     (6, r(1, 4), -r(3, 91)), (1, r(1, 4), r(1, 3))]:
    _, _, flux, inertia, compress, _ = state(coefficient_f, value)
    assert inertia != 0
    assert compress*flux/inertia == target
assert state(1, 2)[2:5] == (7, 0, r(4, 5))
assert state(5, r(1, 2))[2:5] == (0, 3, r(1, 6))
assert state(8, 2)[2:5] == (0, 0, r(1, 3))
assert state(1, 0)[2:5] == (3, 4, 0)
ratio = G/(D*b)
assert sp.limit(ratio.subs({C: 1, z: 1, f: 1}), lam, 0, dir="+") == sp.oo
assert sp.limit(ratio.subs({C: 1, z: 1, f: 4}), lam, 0, dir="+") == 1
t, x = sp.symbols("t x", real=True)
k, W = sp.symbols("k W", positive=True)
theta = r(13, 15)
s = sp.sqrt(theta*regular[4])
w = W*sp.cos(s*k*t)*sp.sin(k*x)
density = -theta*W*sp.sin(s*k*t)*sp.cos(k*x)/s
potential = -regular[5]*W*sp.cos(s*k*t)*sp.cos(k*x)/k
assert sp.simplify(sp.diff(density, t)+theta*sp.diff(w, x)) == 0
assert sp.simplify(sp.diff(w, t)+regular[4]*sp.diff(density, x)) == 0
assert sp.simplify(sp.diff(potential, x)-regular[5]*w) == 0
assert sp.simplify(sp.diff(potential, t)+regular[5]*regular[4]*density) == 0
growth = k*sp.sqrt(r(3, 91))
unstable = sp.cos(k*x)*sp.exp(growth*t)
velocity = -sp.diff(unstable, x)/(13*growth)
assert sp.simplify(sp.diff(velocity, t)+sp.diff(unstable, x)/13) == 0
assert sp.simplify(sp.diff(unstable, t)-r(3, 7)*sp.diff(velocity, x)) == 0
assert sp.limit(sp.sin(lam*k*t)/lam, lam, 0) == k*t
print("R414 pressure coefficients, regular speeds, singular branches, growing mode and dust limits PASS")
