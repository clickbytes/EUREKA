"""Exact controls for fibers, report coverage and restoration at finite separation."""
from itertools import product
from fractions import Fraction


def image(transform, candidates):
    return {transform(x) for x in candidates}


def transported(history):
    label, channel = history
    return 1-label, channel


def visible(history):
    return history[0]


universe = set(product((0, 1), repeat=2))
diagonal = {(0, 0), (1, 1)}
accessible = {(0, 0), (1, 0)}
partial = accessible | {(0, 1)}
for record in universe:
    assert visible(transported(record)) == 1-visible(record)
assert len(image(visible, diagonal)) == len(diagonal)
assert image(visible, diagonal) == image(visible, universe)
assert image(transported, diagonal) != diagonal
assert image(transported, accessible) == accessible
assert image(transported, partial) != partial
for slot in (0, 1):
    assert {row[slot] for row in diagonal} == {row[slot] for row in universe}
# Exhaust all choices of accepted histories on this finite candidate set.
ordered = sorted(universe)
for choices in product((False, True), repeat=len(ordered)):
    allowed = {row for row, use in zip(ordered, choices) if use}
    reports = image(visible, allowed)
    saturation = {row for row in universe if visible(row) in reports}
    closed = image(transported, saturation) == saturation
    assert closed == ({1-value for value in reports} == reports)
    if saturation == allowed:
        assert closed == (image(transported, allowed) == allowed)
actual = {"a": "b", "b": "a", "c": "c"}
wrong = {"a": "a", "b": "c", "c": "b"}
assert actual["a"] != wrong["a"] and wrong["a"] == "a"
K = Fraction(7, 2)
eps = Fraction(1, 125)
history = K*eps
assert abs(history/K) == eps
assert abs(history-(-history)) == 2*K*eps
small = Fraction(1, 5)
assert small**3 == eps and 2*small > 2*eps
print("R393 finite fibers, hidden marks, inaccessible runs, calibration and sharp error PASS")
