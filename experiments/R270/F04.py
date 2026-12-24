"""R270/F04: price. Exact checks of where the demand may be applied."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import log, prod
import sympy as sp


def passive_pair(a, b, n, k):
    st = [(i + j, a[0] ** (n - i) * a[1] ** i * b[0] ** (k - j) * b[1] ** j)
          for i in range(n + 1) for j in range(k + 1)]
    return not any(e < f and x < y for e, x in st for f, y in st)


hot, cold = (Q(2, 3), Q(1, 3)), (Q(4, 5), Q(1, 5))
# Each bath alone is completely passive; the two together are not.
assert all(passive_pair(hot, cold, n, 0) and passive_pair(hot, cold, 0, n) for n in range(1, 20))
assert passive_pair(hot, cold, 1, 1)                  # equal gaps: one copy each passive
assert any(not passive_pair(hot, cold, n, n) for n in range(2, 8))
# With gap 2 on the hot side and gap 1 on the cold side one swap is an engine.
move = hot[1] * cold[0] - hot[0] * cold[1]       # probability moved, |10> -> |01>
heat_from_hot, heat_from_cold = 2 * move, -1 * move
work = heat_from_hot + heat_from_cold
assert move == Q(2, 15) and work == Q(2, 15) and work / heat_from_hot == Q(1, 2)
beta_h, beta_c = sp.log(2) / 2, sp.log(4) / 1
assert float(work / heat_from_hot) < float(1 - beta_h / beta_c)     # 1/2 < 3/4
# Uniform (infinite temperature) state is completely passive: BPS is not implied.
u = (Q(1, 2), Q(1, 2))
assert all(passive_pair(u, u, n, 0) for n in range(1, 20))
# Inverted bath (negative temperature) is excluded by the demand.
assert not passive_pair((Q(1, 3), Q(2, 3)), cold, 1, 0)
# Sufficiency identity: beta (tr H s - tr H g) = D(s||g) for s with the spectrum of g.
b, q = sp.symbols("b q", positive=True)
Z = 1 + sp.exp(-b)
g0, g1 = 1 / Z, sp.exp(-b) / Z
s0, s1 = g1, g0                                           # swapped state
D = s0 * sp.expand_log(sp.log(s0 / g0), force=True) + s1 * sp.expand_log(sp.log(s1 / g1), force=True)
assert sp.simplify(sp.powdenest(D - b * (s1 - g1), force=True)) == 0


def no_work(states):
    """states: (energy, weight). True if no swap draws work."""
    by = {}
    for e, w in states:
        lo, hi = by.get(e, (w, w))
        by[e] = (min(lo, w), max(hi, w))
    floor = None
    for e in sorted(by):
        if floor is not None and by[e][1] > floor:
            return False
        floor = by[e][0] if floor is None else min(floor, by[e][0])
    return True


# FR19: thermal baths (ratios 1/2 per 2 J, 1/4 per 1 J) obey the bound for every
# permutation of the pair; beta_h = ln2/2, beta_c = 2 ln2, so units of ln 2 are rational.
lv = [(2 * i, 1 * j, hot[i] * cold[j]) for i in range(2) for j in range(2)]
for perm in permutations(range(4)):
    Qh = sum(lv[k][2] * (lv[k][0] - lv[perm[k]][0]) for k in range(4))
    Qc = sum(lv[k][2] * (lv[k][1] - lv[perm[k]][1]) for k in range(4))
    assert Q(1, 2) * Qh + 2 * Qc <= 0
# Control: a bath that is not thermal gives work alone (three copies of 4,3,1).
assert not no_work([(sum(s), prod((Q(4, 8), Q(3, 8), Q(1, 8))[i] for i in s))
                    for s in product(range(3), repeat=3)])


# FR30: bit times a bath of two units: beta_ref Q >= -dS for every permutation.
def erasure_margin(bath, beta):
    """Smallest beta*Q + (S_final - S_start) of the bit over all permutations."""
    states = [(m, b1 + b2, Q(1, 2) * bath[b1] * bath[b2])
              for m in range(2) for b1 in range(2) for b2 in range(2)]
    worst = float("inf")
    for perm in set(permutations(range(8))):
        heat = sum(states[k][2] * (states[perm[k]][1] - states[k][1]) for k in range(8))
        mem = [float(sum(states[k][2] for k in range(8) if states[perm[k]][0] == m)) for m in (0, 1)]
        ds = -sum(x * log(x) for x in mem if x) - log(2)
        worst = min(worst, beta * float(heat) + ds)
    return worst


assert erasure_margin((Q(4, 5), Q(1, 5)), log(4)) > -1e-12          # thermal bath
assert erasure_margin((Q(1, 5), Q(4, 5)), log(4)) < -1e-3           # control: inverted bath

# FR29: the response relation needs ln(p_a/p_b) = beta (E_b - E_a) for all pairs.
def one_beta(E, p):
    return len({sp.simplify(sp.expand_log(sp.log(p[a] / p[b]), force=True) / (E[b] - E[a]))
                for a in range(3) for b in range(3) if E[a] < E[b]}) == 1


assert one_beta((0, 1, 3), (sp.Rational(8, 13), sp.Rational(4, 13), sp.Rational(1, 13)))
assert not one_beta((0, 1, 2), (sp.Rational(4, 8), sp.Rational(3, 8), sp.Rational(1, 8)))

# FR31: a frozen state at another temperature than the bath is not safe with the bath.
frozen, bath = (Q(2, 3), Q(1, 3)), (Q(4, 5), Q(1, 5))
assert any(not passive_pair(frozen, bath, n, n) for n in range(1, 8))
assert all(passive_pair(bath, bath, n, n) for n in range(1, 12))

# FR38: with all operations a chemical potential is not allowed.
N = (0, 1, 2)
H = (0, 1, 2)                       # weights e^{-H ln4} e^{N ln2} = 1, 1/2, 1/4 are thermal
assert no_work([(e, Q(1, 4) ** e * 2**n) for e, n in zip(H, N)])
H = (0, 3, 4)                       # not proportional to N: the same mu gives work on copies
w = [Q(1, 2) ** e * 4**n for e, n in zip(H, N)]
assert not all(no_work([(sum(H[i] for i in s), prod(w[i] for i in s))
                        for s in product(range(3), repeat=n)]) for n in range(1, 4))

# FR42: three molecules A <-> B with E_B - E_A = ln2: thermal weights give <N_B>/<N_A> = 1/2;
# removing a composition (blocked reaction) is active.
full = [(bin(s).count("1"), Q(1, 2) ** bin(s).count("1")) for s in range(8)]
Z = sum(x for _, x in full)
nB = sum(k * x for k, x in full) / Z
assert nB / (3 - nB) == Q(1, 2)
assert no_work(full)
assert not no_work([(k, Q(0) if k == 1 else x) for k, x in full])

# FR20: two modes truncated at three steps: one beta passes, two betas fail.
def modes(r1, r2, n):
    one = [(i + 2 * j, r1**i * r2**j) for i in range(3) for j in range(3)]
    return no_work([(sum(e for e, _ in s), prod(x for _, x in s)) for s in product(one, repeat=n)])


assert all(modes(Q(1, 2), Q(1, 4), n) for n in range(1, 4))
assert not all(modes(Q(1, 2), Q(1, 9), n) for n in range(1, 4))
print("PASS F04")
