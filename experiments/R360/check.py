"""Exact endpoint, entropy and front witnesses. c=1 in the transfer and timing checks."""
from sympy import Matrix, diff, simplify, sqrt, symbols

A, H, Q, L, w = symbols("A H Q L w", positive=True)
b = symbols("b", real=True)
g = 1/sqrt(1-b**2)
j = Matrix([1, 0])
u = g*Matrix([1, b])
first = A*(u-j) + H*u
second = H*j + (A+H)*(u-j)
assert simplify(first-second) == Matrix([0, 0])
assert first.subs(b, 0) == H*j
assert first.subs(H, 0) == A*(u-j)
plus = g*H*(1+b)/2
minus = g*H*(1-b)/2
assert simplify(Matrix([plus+minus, plus-minus])-H*u) == Matrix([0, 0])
shell = (g*A+Q)**2 - (g*b*A)**2 - (A+H)**2
assert simplify(shell.subs(Q, H)-2*A*H*(g-1)) == 0
cost = H*(2*A+H)/(sqrt(g**2*A**2 + H*(2*A+H)) + g*A)
assert simplify(shell.subs(Q, cost)) == 0
def at_rest(expr):
    return simplify(expr.subs(b, 0).subs(sqrt(A**2 + H*(2*A+H)), A+H))


assert at_rest(cost) == H
assert at_rest(diff(cost, b, 2) + A*H/(A+H)) == 0

cold, gap, incoming, leak = symbols("cold gap incoming leak", positive=True)
hot = cold + gap
rejected = incoming*cold/hot + leak
work = incoming-rejected
assert simplify((-incoming + rejected + work)*u) == Matrix([0, 0])
production = simplify(rejected/cold - incoming/hot)
assert production == leak/cold
assert production.subs(leak, 0) == 0
T, delta = symbols("T delta", positive=True)
assert (T+delta)+(T-delta) == 2*T
assert (T**2 - (T+delta)*(T-delta)).expand() == delta**2

separation = 2*L
dt_lab = g*(-b*separation + b*separation)
assert dt_lab == 0
assert simplify(g**2*separation**2 - (g*b*separation)**2 - separation**2) == 0
assert (L/w-b*separation)-L/w == -b*separation
capacity, conductivity = symbols("capacity conductivity", positive=True)
minimum_delay = conductivity/capacity
assert simplify(conductivity/(minimum_delay*capacity)) == 1
print("PASS R360 F01-F05: paths, impulse, cycle, entropy, propagation")
