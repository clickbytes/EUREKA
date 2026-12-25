"""R351. Checks of the elimination lemma, of one formalisation of STO's postulates, and of a construction.

The table ITEMS is an input chosen by the author of the run, not something derived here.
Matching is structural (generic): it cannot see ranges or degenerate coefficients.
The subset run restates the typed table. It is bookkeeping, not evidence.
"""
from itertools import combinations
import math
import sympy as sp


def matching(eqs):
    """Size of a maximum matching between equations and the unmeasured quantities in them."""
    owner = {}

    def augment(i, seen):
        for v in sorted(eqs[i]):
            if v in seen:
                continue
            seen.add(v)
            if v not in owner or augment(owner[v], seen):
                owner[v] = i
                return True
        return False

    return sum(augment(i, set()) for i in range(len(eqs)))


def circuits(named):
    """Minimal sets of equations that cannot all be given their own unmeasured quantity."""
    found = []
    for n in range(1, len(named) + 1):
        for c in combinations(range(len(named)), n):
            if any(set(f) <= set(c) for f in found):
                continue
            if matching([named[i][1] for i in c]) < n:
                found.append(c)
    return found


def joint(items, chosen):
    """Circuits that use equations of two or more chosen items (K = known physics does not count)."""
    named = [(name, set(e)) for name in chosen + ["K"] for e in items.get(name, [])]
    return [c for c in circuits(named) if len({named[i][0] for i in c} - {"K"}) >= 2]


# Each equation is listed by the UNMEASURED quantities in it. Measured ones are not eliminated.
ITEMS = {
    "rule": [{"dV_avg", "J", "rho_hist", "beta"}],   # field equation; rho_hist and beta shared with O5
    "O1": [], "O2": [], "O3": [], "O6": [],          # identities of known physics or no equation
    "O4": [set(), set()],                            # lambda = 0 and beta_lambda = 0: SM couplings only
    "O5g": [{"rho_hist", "beta", "V_avg", "kin_avg"}, {"v_bare", "seq_factor"}],
    "O5l": [{"rho_hist", "beta", "V_avg", "kin_avg", "dLambda"}, {"v_bare", "seq_factor"}],
    "N1": [set(), set()],                            # assumption: alpha and m_f/v constant
    "K": [set()],                                    # clock response formula
}

count = 0
for closure in ("O5g", "O5l"):
    names = ["rule", "O1", "O2", "O3", "O4", closure, "O6", "N1"]
    for n in range(2, len(names) + 1):
        for sub in combinations(names, n):
            assert joint(ITEMS, list(sub)) == [], sub
            count += 1
assert count == 2 * (2**8 - 1 - 8)

# The run can fail: a table in which rule and closure have more equations than shared unknowns.
mutant = dict(ITEMS, rule=[{"rho_hist"}, {"beta"}], O5g=[{"rho_hist", "beta"}])
assert joint(mutant, ["rule", "O5g"]) != []

# Single-item circuits: O4 and N1 give relations of their own, nothing else does.
own = {k for k, eqs in ITEMS.items() if k != "K" and circuits([(k, e) for e in eqs])}
assert own == {"O4", "N1"}

# The plan's sentence is false: one private quantity for two equations is not enough.
# A: x = z.  B: y = p (p private), w = z.  Union gives w = x.
x, y, z, w, p = sp.symbols("x y z w p")
assert joint({"A": [{"z"}], "B": [{"p"}, {"z"}]}, ["A", "B"]) != []
assert sp.solve([x - z, y - p, w - z], [z, p, w], dict=True)[0][w] == x

# Range. A: y = z. B: exp(q) = x - z. Each alone allows any (x, y); together x > y. Matching misses it.
q = sp.symbols("q", real=True)
assert joint({"A": [{"z"}], "B": [{"q", "z"}]}, ["A", "B"]) == []
assert sp.solve(sp.exp(q) - (x - y), q) == [sp.log(x - y)] and sp.exp(q).is_positive

# Degenerate coefficient. A: z = 0. B: z p = y. Together y = 0. Matching misses it.
assert joint({"A": [{"z"}], "B": [{"p", "z"}]}, ["A", "B"]) == []
assert sp.solve([z, z * p - y], [z, y], dict=True) == [{z: 0, y: 0}]

# Solvability of the private quantities actually used (nonzero derivative, unrestricted range).
J, dV, brho, Lam, kap, rho, V, K2, dL = sp.symbols("J dV brho Lambda kappa rho V K2 dL", real=True)
field = dV + brho + J
closure = Lam - kap * (-rho - 4 * V + K2) / 4 - dL
assert sp.diff(field, J) == 1
assert sp.diff(closure, dL) == -1          # local closure: any Lambda

# Global closure with fluid content only (no V, no field): one fixed sign. A single-item inequality.
r = sp.symbols("r", nonnegative=True)
k = sp.symbols("k", positive=True)
assert (-k * r / 4).is_nonpositive

# Construction for rule + global closure. Units kappa = 1. T is computed with U = V + Lambda_res.
t = sp.symbols("t")
a = sp.Function("a")(t)
D = sp.symbols("D", positive=True)
H = a.diff(t) / a
R = 6 * (H.diff(t) + 2 * H**2 + k / a**2)
# identity behind (C)
assert sp.simplify(a**3 * R - 6 * ((a**2 * a.diff(t)).diff(t) + a * (k - a.diff(t)**2))) == 0
# the field read off a(t) satisfies Friedmann and T_U = -R
kin = 2 * (-H.diff(t) + k / a**2) - D / a**3
U = H.diff(t) + 3 * H**2 + 2 * k / a**2 - D / a**3 / 2
assert sp.simplify(3 * (H**2 + k / a**2) - (D / a**3 + kin / 2 + U)) == 0
assert sp.simplify(-D / a**3 + kin - 4 * U + R) == 0
# the split of U into V and Lambda_res drops out of the closure
Vs = sp.symbols("V_s")
assert sp.expand((Lam - (-rho + K2 - 4 * Vs) / 4).subs(Vs, V - Lam)) == sp.expand(-(-rho + K2 - 4 * V) / 4)
# static phase: kinetic term and U positive above a* = D/(2k), and it adds k a_L tau to Q
aL, tau = sp.symbols("a_L tau", positive=True)
static = {a.diff(t, 2): 0, a.diff(t): 0}
assert sp.simplify(kin.subs(static).subs(a, aL) - (2 * k / aL**2 - D / aL**3)) == 0
assert sp.integrate(aL * k, (t, 0, tau)) == aL * k * tau
# the barrier that today's field density must exceed
s_ = sp.symbols("s", positive=True)
f = k / s_**2 - D / (3 * s_**3)
assert sp.solve(f.diff(s_), s_) == [D / (2 * k)]
assert sp.simplify(f.subs(s_, D / (2 * k)) - 4 * k**3 / (3 * D**2)) == 0

# Cycles that lower Q: a = a1 cosh(w t), w^2 = k/(2 a1^2). (A single collapse with |H| <= H_c cannot.)
a1 = sp.symbols("a1", positive=True)
w = sp.sqrt(k / 2) / a1
ac = a1 * sp.cosh(w * t)
Hc = ac.diff(t) / ac
kin_c = 2 * (-Hc.diff(t) + k / ac**2) - D / ac**3
assert sp.simplify(Hc.diff(t) - k / (2 * ac**2)) == 0
assert sp.simplify(kin_c - (k / ac**2 - D / ac**3)) == 0          # positive for a > D/k = 2a*
assert sp.simplify(ac.diff(t)**2 - k / 2 * (ac**2 / a1**2 - 1)) == 0
# field density (times 3) falls with a above 2a*
assert sp.factor((k / (2 * a1**2) + k / (2 * s_**2) - D / (3 * s_**3)).diff(s_) - (D - k * s_) / s_**4) == 0
# half cycle: integral of a (k - a'^2) dt = (a1 k / w)(S - S^3/6), S = sinh(w t_L)
u, S = sp.symbols("u S", positive=True)
half = sp.integrate(sp.cosh(u) * (1 - sp.sinh(u)**2 / 2), u) * a1 * k / w
assert sp.simplify(half - a1 * k / w * (sp.sinh(u) - sp.sinh(u)**3 / 6)) == 0
assert (S - S**3 / 6).subs(S, sp.sqrt(99)) < 0

# Quadrature control: a = A sin t (k = 1) from a cut to the top, static tau, mirror image down.
A, Dn, t0 = 3.0, 0.5, 0.2


def simpson(fun, lo, hi, n=2000):
    h = (hi - lo) / n
    return h / 3 * (fun(lo) + fun(hi) + sum((4 if i % 2 else 2) * fun(lo + i * h) for i in range(1, n)))


def source(an, ad, add):
    """a^3 (-rho + kin - 4U), and the kinetic term."""
    h, hd = ad / an, add / an - (ad / an)**2
    kn = 2 * (-hd + 1 / an**2) - Dn / an**3
    un = hd + 3 * h**2 + 2 / an**2 - Dn / an**3 / 2
    return an**3 * (-Dn / an**3 + kn - 4 * un), kn


def moving(s):
    return source(A * math.sin(s), A * math.cos(s), -A * math.sin(s))


assert min(moving(t0 + i * (math.pi / 2 - t0) / 500)[1] for i in range(501)) > 0
assert source(A, 0.0, 0.0)[1] > 0
ramps = 2 * simpson(lambda s: moving(s)[0], t0, math.pi / 2)
bracket = -2 * (A * math.sin(t0))**2 * A * math.cos(t0)
by_parts = bracket + 2 * simpson(lambda s: A * math.sin(s) * (1 - (A * math.cos(s))**2), t0, math.pi / 2)
assert abs(ramps + 6 * by_parts) < 1e-8          # source = -6 Q
assert by_parts < 0                              # without the static phase the closure fails
tau_n = -by_parts / A
total = ramps + tau_n * source(A, 0.0, 0.0)[0]
assert tau_n > 0 and abs(total) < 1e-8           # the static phase closes it
assert abs(ramps) > 1                            # control: tau = 0 does not

# Negative control: the tree-level electroweak relation must be found.
g, gp, v, e, MW, MZ, GF = sp.symbols("g gp v e M_W M_Z G_F", positive=True)
EW = {"gauge": [{"g", "gp"}], "doublet": [{"g", "v"}, {"g", "gp", "v"}, {"v"}]}
assert len(joint(EW, ["gauge", "doublet"])) == 1
assert circuits([("gauge", s) for s in EW["gauge"]]) == []
assert circuits([("doublet", s) for s in EW["doublet"]]) == []
vals = {MW: g * v / 2, MZ: sp.sqrt(g**2 + gp**2) * v / 2, GF: 1 / (sp.sqrt(2) * v**2),
        e: g * gp / sp.sqrt(g**2 + gp**2)}
rel = MW**2 * (1 - MW**2 / MZ**2) - e**2 / (4 * sp.sqrt(2) * GF)
assert sp.simplify(rel.subs(vals, simultaneous=True)) == 0
# A wrong relation is rejected.
assert sp.simplify((rel + MW**2).subs(vals, simultaneous=True)) != 0
# Giving the theory a free quantity it does not have (a free rho parameter) loses the relation.
spoiled = {"gauge": EW["gauge"], "doublet": [EW["doublet"][0], EW["doublet"][1] | {"rho0"}, {"v"}]}
assert joint(spoiled, ["gauge", "doublet"]) == []

print(f"checked {count} subsets")
print("PASS R351")
