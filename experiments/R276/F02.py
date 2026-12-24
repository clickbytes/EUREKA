"""R276/F02 exact checks: finite speed limit."""
import sympy as sp

R = sp.Rational
gam = lambda v: 1/sp.sqrt(1-v**2)
add = lambda v, V: (v-V)/(1-v*V)
V, v = sp.symbols('V v')

# boost derivative G
for f in (gam(v), gam(v)**2):
    lhs = -sp.diff(f.subs(v, add(v, V)), V).subs(V, 0)
    assert sp.simplify(lhs - (1-v**2)*sp.diff(f, v)) == 0

# ranks
for d in range(1, 5):
    w = R(3, 5); g = R(5, 4)
    frames = [[0]*d] + [[w if i == j else 0 for j in range(d)] for i in range(d)] + [[-w]+[0]*(d-1)]
    rows = []
    for f in frames:
        gv = 1 if not any(f) else g
        rows.append([gv] + [-gv*x for x in f] + [1])
    M = sp.Matrix(rows)
    assert M.rank() == d+2
    assert M[:-1, :-1].rank() == d+1 and M[:-1, :].rank() == d+1

# d+1 frame witness with B
ins = [(R(23, 2), R(9, 4), 0)]
outs = [(5, 0, R(3, 5)), (5, 0, -R(3, 5)), (1, 0, R(3, 5))]
E = lambda bs, V: sp.nsimplify(sum(A*gam(add(x, V)) + B for A, B, x in bs))
for Vf, val in ((0, R(55, 4)), (R(3, 5), R(133, 8))):
    assert E(ins, Vf) == val and E(outs, Vf) == val
assert sum(A*gam(x)*x for A, B, x in outs) - 0 == R(3, 4)
assert E(ins, -R(3, 5)) != E(outs, -R(3, 5))

# gamma^2 collision
a, b = [2, 8, 8], [3, 3, 12]
assert sum(a) == sum(b) and sum(R(1, y) for y in a) == sum(R(1, y) for y in b)
vel = lambda y: R(y-1, y+1)
assert [vel(y) for y in a] == [R(1, 3), R(7, 9), R(7, 9)]
assert [vel(y) for y in b] == [R(1, 2), R(1, 2), R(11, 13)]
S = lambda V: sum(gam(add(vel(y), V))**2 for y in b) - sum(gam(add(vel(y), V))**2 for y in a)
assert sp.simplify(S(V)) == 0
p = sum(gam(vel(y))*vel(y) for y in b) - sum(gam(vel(y))*vel(y) for y in a)
assert sp.simplify(p - (R(19, 4)/sp.sqrt(3) - 4/sp.sqrt(2))) == 0 and p.evalf() != 0
# negative control: energy gamma sees this collision as non-conserving
assert (sum(gam(vel(y)) for y in b) - sum(gam(vel(y)) for y in a)).evalf(30) != 0

# leading boost limit and monotonic g
x, s = sp.symbols('x s')
for N in range(2, 9):
    g = sp.Poly(sp.expand((1-s*x)**N + (1+s*x)**N), x)
    assert all(mon[0] % 2 == 0 and c.as_poly(s).LC() > 0 for mon, c in g.terms())
    assert any(mon[0] >= 2 for mon, c in g.terms())
assert sp.expand((1-s*x) + (1+s*x)) == 2  # N=1: no constraint
# exact instance for gamma^2: head-on with 90 degree deflection fails in a boosted frame
w = R(3, 5); n = R(3, 5); gw = R(5, 4); gb = R(5, 4)
seen = lambda px, py: gb*gw*(1 - n*(px*w))
assert sum(seen(*q)**2 for q in [(0, 1), (0, -1)]) != sum(seen(*q)**2 for q in [(1, 0), (-1, 0)])
assert sum(seen(*q) for q in [(0, 1), (0, -1)]) == sum(seen(*q) for q in [(1, 0), (-1, 0)])
# relativistic velocity composition in three dimensions: G = (1 - v v^T) grad E
v3 = sp.Matrix(sp.symbols('v1:4')); n3 = sp.Matrix(sp.symbols('n1:4')); eps = sp.symbols('eps')
W = eps*n3
gW = 1/sp.sqrt(1-W.dot(W))
par = v3.dot(W)
moved = (v3/gW + (gW/(gW+1))*par*W - W)/(1-par)
dv = moved.diff(eps).subs(eps, 0)
assert sp.simplify(dv - (-(n3 - v3*v3.dot(n3)))) == sp.zeros(3, 1)

# countermodels of F02 section 5 (c = 1, y axis transverse)
w = R(3, 5); gw = R(5, 4); bf = sp.symbols('bf')   # bf = frame speed along x
gb = 1/sp.sqrt(1-bf**2)
seen = lambda p: gb*gw*(1 - bf*p[0]*w)            # gamma of a body with velocity w*p
refl_in, refl_out = [(1, 0)], [(-1, 0)]
head_in, head_out = [(1, 0), (-1, 0)], [(0, 1), (0, -1)]
tot = lambda bs, k: sum(seen(p)**k for p in bs)
mom = lambda bs: (sum(gw*w*p[0] for p in bs), sum(gw*w*p[1] for p in bs))
# EAF broken (law in S): energy holds in S only, momentum changes, a head-on deflection exists
for k in (1, 2):
    assert (tot(refl_out, k) - tot(refl_in, k)).subs(bf, 0) == 0
    assert sp.simplify(tot(refl_out, k) - tot(refl_in, k)) != 0
assert mom(refl_out) != mom(refl_in)
assert (tot(head_out, 2) - tot(head_in, 2)).subs(bf, 0) == 0
assert sp.simplify(tot(head_out, 2) - tot(head_in, 2)) != 0
# SFM broken: every frame reports the S value, so every difference vanishes identically
assert all((tot(o, 2) - tot(i, 2)).subs(bf, 0) == 0 for i, o in ((refl_in, refl_out), (head_in, head_out)))
# SEP and CLS broken: a store (field) takes the difference, momentum of bodies changes
store = gb*(0 - bf*(2*gw*w))                     # four-vector (0, 2 gw w) seen by the frame
assert sp.simplify(tot(refl_out, 1) + store - tot(refl_in, 1)) == 0
store2 = tot(head_in, 2) - tot(head_out, 2)
assert sp.simplify(store2) != 0                  # the store cannot be dropped
# IDB broken: kind X (gamma) head-on conserves energy in every frame; kind Y (gamma^2) triple too
assert sp.simplify(tot(head_out, 1) - tot(head_in, 1)) == 0
assert sp.simplify(S(V)) == 0 and p.evalf() != 0
# NCE broken: constant energy
assert len(refl_in) == len(refl_out) and mom(refl_out) != mom(refl_in)
# frame-invariant law: body 1 reversed in the rest frame of body 2
change = seen((-1, 0)) - seen((1, 0))
assert sp.simplify(change.subs(bf, 0)) == 0 and sp.simplify(change) != 0
print('PASS F02')
