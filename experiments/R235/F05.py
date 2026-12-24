"""R235 F05: three-path term and the non-equilibrium density."""
import itertools
import sympy as sp

R = sp.Rational
p = sp.symbols("p", positive=True)

def I3(P):
    s = 0
    for k in range(4):
        for S in itertools.combinations(range(3), k):
            s += (-1)**(3 - k) * P(S)
    return sp.expand(s)

u = sp.symbols("u0:3", real=True)
v = sp.symbols("v0:3", real=True)
born = lambda S: sum(u[i] for i in S)**2 + sum(v[i] for i in S)**2
assert I3(born) == 0
quartic = lambda S: born(S)**2
assert I3(quartic) != 0  # negative control

equal = I3(lambda S: sp.Integer(len(S))**p if S else 0)
assert sp.expand(equal - (3**p - 3 * 2**p + 3)) == 0
assert equal.subs(p, 2) == 0 and equal.subs(p, 4) == 36
pairs = 3 * (2**p - 2)
slope = sp.diff(equal / pairs, p).subs(p, 2)
assert sp.simplify(slope - (9 * sp.log(3) - 12 * sp.log(2)) / 6) == 0
assert R(26, 100) < sp.N(slope) < R(27, 100)

# Non-equilibrium density is carried by a flow: continuity equation in 1D for a
# uniformly moving flow with rho = |psi|^2 h(x - v t).
x, t, vel = sp.symbols("x t v", real=True)
dens = sp.exp(-(x - vel * t)**2)
h = 1 + sp.sin(x - vel * t) / 2
rho = dens * h
assert sp.simplify(sp.diff(rho, t) + sp.diff(rho * vel, x)) == 0
bad = dens * (1 + sp.sin(x) / 2)  # not carried: control
assert sp.simplify(sp.diff(bad, t) + sp.diff(bad * vel, x)) != 0
print("PASS F05")
