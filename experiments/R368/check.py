"""Exact controls for continuous calibration on the unit rail."""
from sympy import Rational, diff, integrate, prod, simplify, symbols

x, a, b, d, T = symbols("x a b d T", real=True)
first = T*x
label = (x+x**2)/2
transported = 2*T/(1+2*x)
assert simplify(transported*diff(label, x) - T) == 0
assert simplify(integrate(T, (x, a, b)) - T*(b-a)) == 0
assert label.subs(x, Rational(1, 2)) == Rational(3, 8)
second = T*(x+x**2*(1-x)**2)
assert simplify(diff(second, x) - T*(1+2*x*(1-x)*(1-2*x))) == 0
assert simplify(Rational(1, 4)-x*(1-x)-(x-Rational(1, 2))**2) == 0


def duration(clock, start, end):
    return clock.subs(x, end)-clock.subs(x, start)


for clock in (first, second):
    assert simplify(duration(clock, a, b)+duration(clock, b, d)-duration(clock, a, d)) == 0
    assert duration(clock, 0, 1) == T
    assert diff(clock, x).subs(x, 0) == diff(clock, x).subs(x, 1) == T
assert second.subs(x, Rational(1, 2)) - first.subs(x, Rational(1, 2)) == T/16
assert duration(first, 0, Rational(1, 4)) == duration(first, Rational(3, 4), 1)
assert simplify(duration(second, 0, Rational(1, 4)) - duration(second, Rational(3, 4), 1)) == 9*T/128

# Any exact finite set leaves an unseen perturbation. On [0,1] each term
# in the product derivative has magnitude <=2, so 1/(4N) is admissible.
marks = [0, Rational(1, 3), Rational(2, 5), 1]
poly = prod((x-mark)**2 for mark in marks)
perturbed = first + T*poly/(4*len(marks))
for mark in marks:
    assert perturbed.subs(x, mark) == first.subs(x, mark)
    assert diff(perturbed, x).subs(x, mark) == T
assert poly.subs(x, Rational(1, 2)) > 0
print("PASS R368 F01-F05: order control, transported tick, additivity, calibration, hidden drift")
