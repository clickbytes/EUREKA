"""R200/F01 and F05. Exact construction and gain comparison in SI units."""
from fractions import Fraction as Q


def scaled(k, column):
    return tuple(Q(k)*x for x in column)


def add(first, second):
    return tuple(x+y for x, y in zip(first, second, strict=True))


def realize(columns, weights, ratios, *, gain=1, rho=1, seconds=(1, 1)):
    """Rebuild two positive histories and integrate the same union."""
    alpha, beta = map(Q, weights)
    r1, r2 = map(Q, ratios)
    gain, rho = Q(gain), Q(rho)
    assert min(alpha, beta, r1, r2, gain, rho, *seconds) > 0
    assert len(columns) == 3 and len(seconds) == 2
    assert all(min(column) > 0 for column in columns)
    assert all(c == alpha*a+beta*b for a, b, c in columns)
    assert columns[2] == add(scaled(r1, columns[0]), scaled(r2, columns[1]))
    gains = gain/r1, gain/r2, gain
    rho_a, rho_b = rho/alpha, rho/beta  # Hz per joule
    actions = []
    for (a, b, _), g, duration in zip(columns[:2], gains[:2], seconds, strict=True):
        energies = a/(g*rho_a*duration), b/(g*rho_b*duration)
        assert min(energies) > 0
        actions.append(scaled(duration, energies))
    actions.append(add(*actions))
    for (L, V), g, target in zip(actions, gains, columns, strict=True):
        assert (g*rho_a*L, g*rho_b*V, g*rho*(L+V)) == target
    fraction = actions[1][0]/actions[2][0]
    x1, x2, xu = (Q(b, a) for a, b, _ in columns)
    assert 0 < fraction < 1 and fraction == r2*columns[1][0]/columns[2][0]
    assert xu == (1-fraction)*x1+fraction*x2
    return tuple(actions), gains


def additive(columns):
    return add(columns[0], columns[1]) == columns[2]


# Plan controls. Gain freedom cannot move a pure ratio outside the hull.
first, second = (1, 1, 2), (1, 2, 3)
bad = first, second, (1, 3, 4)
assert all(c == a+b for a, b, c in bad)
x, y, z = (Q(b, a) for a, b, _ in bad)
assert (z-x)/(y-x) == 2  # forbidden second action fraction
good = first, second, (2, 3, 5)
assert additive(good)
assert realize(good, (1, 1), (1, 1))[0] == ((1, 1), (1, 2), (2, 3))
# Equal gains need not be unit gains. Durations need not give the action weights.
actions, gains = realize(good, (1, 1), (1, 1), gain=3, rho=7, seconds=(2, 5))
assert gains == (3, 3, 3) and actions[2] == (Q(2, 21), Q(1, 7))
assert actions[1][0]/actions[2][0] == Q(1, 2) != Q(5, 7)
# Nonunit species calibration and unequal column gains.
other = (2, 1, 7), (1, 3, 11), (7, 11, 47)
assert not additive(other)
realize(other, (2, 3), (2, 3), gain=5, rho=11, seconds=(3, 8))
print('PASS F01 planned failure and fit, positive actions, independent durations and nonunit calibration')

# Fourfold measured union. For d=exp(epsilon) the least union and greatest
# constituent sum are 4S/d and dS. At d=2 both equal 2S, in every row.
nominal = first, second, scaled(4, good[2])
assert not additive(nominal)
assert realize(nominal, (1, 1), (4, 4), gain=4)[1] == (1, 1, 4)
for d in (Q(1), Q(3, 2), Q(2), Q(3)):
    assert all((u/d <= d*(a+b)) == (d >= 2) for a, b, u in zip(*nominal, strict=True))
contact = scaled(2, first), scaled(2, second), scaled(Q(1, 2), nominal[2])
assert additive(contact)
realize(contact, (1, 1), (1, 1))
assert all(Q(obs, 2) <= val <= 2*obs
           for raw, actual in zip(nominal, contact, strict=True)
           for obs, val in zip(raw, actual, strict=True))

# Uncertain B2 and C3. Each row has an additive assignment, but simultaneous
# equal-gain addition forces alpha=0. A free-gain realization uses other cells.
loose = first, (1, 3, 4), (2, 3, 5)
actions, gains = realize(loose, (1, 1), (Q(3, 2), Q(1, 2)), gain=3)
assert gains == (2, 6, 3)
assert actions == ((Q(1, 2), Q(1, 2)), (Q(1, 6), Q(1, 2)), (Q(2, 3), 1))
forced_b2 = loose[2][1]-loose[0][1]
forced_c3 = loose[0][2]+loose[1][2]
forced = first, (1, forced_b2, 4), (2, 3, forced_c3)
for table in (loose, forced):
    assert 2 <= table[1][1] <= 3 and 5 <= table[2][2] <= 6
assert additive(forced) and not additive(loose)
beta = Q(forced[1][2]-first[2], forced_b2-first[1])
assert beta == 2 and first[2]-beta*first[1] == 0

# Proportional columns leave both ratios and species weights ambiguous.
p = (1, 2, 3)
columns = p, scaled(2, p), scaled(6, p)
for weights in ((1, 1), (2, Q(1, 2))):
    for ratios in ((2, 2), (4, 1)):
        realize(columns, weights, ratios)
assert not additive(columns)
print('PASS F05 equal gains versus free gains, exact log(2) contact, simultaneous row obstruction, proportional columns')
