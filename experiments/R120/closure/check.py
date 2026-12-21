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


if __name__ == "__main__":
    search()
