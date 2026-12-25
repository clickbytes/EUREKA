"""Exact controls for two separately conserved species on a flat patch."""
import sympy as sp

a1, a2, A, C, f1, f2, number1, number2 = sp.symbols(
    "a1 a2 A C f1 f2 number1 number2", positive=True)
a = a1+a2
left, right = a1/a, a2/a
w1, w2, q, p, r1, r2 = sp.symbols("w1 w2 q p r1 r2", real=True)
W = left*w1+right*w2
D = w1-w2
R = left*r1+right*r2
S = r1-r2
assert sp.simplify(W+right*D-w1) == 0
assert sp.simplify(W-left*D-w2) == 0
assert sp.simplify(R+right*S-r1) == 0
assert sp.simplify(R-left*S-r2) == 0
# Longitudinal original order p, q, w1, w2, r1, r2. Written as z_t=A z_x.
one_third = sp.Rational(1, 3)
original = sp.zeros(6)
original[0, 1] = one_third
original[0, 2] = -a1/3
original[0, 3] = -a2/3
original[1, 0] = 1
original[4, 1], original[4, 2] = 1, -1
original[5, 1], original[5, 3] = 1, -1
assert sp.simplify(3*original[0, :] - a1*original[4, :] - a2*original[5, :]
                   - (1-a)*sp.eye(6)[1, :]) == sp.zeros(1, 6)
change = sp.Matrix([p, q-a*W, W, D, R-3*p, S]).jacobian([p, q, w1, w2, r1, r2])
assert sp.simplify(change.det()) == 1
principal = sp.zeros(6)
principal[0, 1] = one_third
principal[1, 0] = 1
principal[4, 2] = a-1
principal[5, 3] = -1
assert sp.simplify(change*original - principal*change) == sp.zeros(6)
root = sp.Symbol("root")
assert sp.expand(principal.charpoly(root).as_expr() - root**4*(root**2-one_third)) == 0
assert principal.subs({a1: 1, a2: 1}).rank() == 4
assert principal.subs({a1: sp.Rational(1, 3), a2: sp.Rational(2, 3)}).rank() == 3
assert principal[2:, 2:]**2 == sp.zeros(4)
x, t = sp.symbols("x t", real=True)
L, N = sp.symbols("L N", positive=True)
chi = L*sp.sin(N*x/L)/N
drift = sp.diff(chi, x)
contrast = -t*sp.diff(chi, x, 2)
state = sp.Matrix([0, 0, right*drift, -left*drift, right*contrast, -left*contrast])
assert sp.simplify(state.diff(t) - original*state.diff(x)) == sp.zeros(6, 1)
assert sp.simplify(left*state[4]+right*state[5]) == 0
assert sp.simplify(state[4]-state[5]-N*t*sp.sin(N*x/L)/L) == 0
totalflow = sp.Matrix([0, a*drift, drift, drift, (1-a)*contrast, (1-a)*contrast])
assert sp.simplify(totalflow.diff(t)-original*totalflow.diff(x)) == sp.zeros(6, 1)
assert totalflow[4].subs(a2, 1-a1) == 0
assert state[4].subs(a2, 1-a1) != 0
print("R409 source signs, gradient reduction, spectrum, generic and tuned flows PASS")
