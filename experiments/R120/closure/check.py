"""Find the first fixed-schedule collision in the bounded R120 search."""
from fractions import Fraction
from itertools import combinations, permutations
from math import pi


def trace(mass, order):
    energy, p = mass, 0
    x = action = 0
    for photon in order:
        assert energy > abs(p)
        x += Fraction(p, energy)
        action += energy - Fraction(p*p, energy)
        energy -= abs(photon)
        p -= photon
    assert energy > abs(p) and energy + sum(map(abs, order)) == mass
    assert p + sum(order) == 0
    return (energy, p, x), action


def search():
    checked = 0
    for mass in range(1, 61):
        for pulses in combinations([q for q in range(-12, 13) if q], 3):
            if pulses[0]*pulses[-1] >= 0 or mass <= sum(map(abs, pulses))+abs(sum(pulses)):
                continue
            checked += 1
            by_event = {}
            for order in permutations(pulses):
                event, action = trace(mass, order)
                by_event.setdefault(event, []).append((order, action))
            for event, rows in by_event.items():
                if len({a for _, a in rows}) > 1:
                    print("lists", checked, "initial", mass, "pulses", pulses)
                    for key, group in by_event.items():
                        print("event E,p,x", *key, "orders and actions", *group)
                    gap = max(a for _, a in rows) - min(a for _, a in rows)
                    print("gap", gap, "unit-scale turns", float(gap)/(2*pi))
                    print("distinct first recoils", len({-o[0] for o, _ in rows}) == len(rows))
                    return
    print("No witness inside the search box", checked)


def family():
    count = 0
    for a in map(Fraction, (1, 2, 5)):
        for e in [3*a, 3*a+Fraction(1, 7), 4*a, 6*a, Fraction(13, 2)*a, 7*a, 11*a, 101*a]:
            b = 3*a*(e-a)/(e+a)
            if e*e - 7*a*e + 4*a*a <= 0:
                assert e-2*a-b <= b and b > 0
                continue
            assert b > a and e > 2*(a+b)
            pair = [(-a, a, -b), (a, -b, -a)]
            event = (e-2*a-b, b, a/(e-a))
            matching = {p: trace(e, p)[1] for p in permutations(pair[0])
                        if trace(e, p)[0] == event}
            assert set(matching) == set(pair)
            assert matching[pair[0]]-matching[pair[1]] == 2*a*(e-2*a)/(e-a)
            assert pair[0][0] < 0 < pair[1][0]
            count += 1
    print("PASS", count, "rational family controls, twelve excluded controls")


if __name__ == "__main__":
    search()
    family()
