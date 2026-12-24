"""R291/F01 exact checks: linear route, overlap route, nonlinear flow, signalling."""
from sympy import Matrix, I, sqrt, Rational, symbols, eye, cos, sin, pi, zeros, simplify, solve, Interval, S, solveset
from sympy.physics.quantum import TensorProduct as T

def v(*x): return Matrix(x)
e0, e1 = v(1, 0), v(0, 1)
plus, minus = v(1, 1)/sqrt(2), v(1, -1)/sqrt(2)

# linear route: the (a*,b*) component separates the two sides
al, be, ga = symbols('al be ga')
lhs = al*T(e0, e0) + be*T(e1, e1)
rhs = ga*T(e0+e1, e0+e1)
assert lhs[1] == 0 and rhs[1] == ga
assert solve(list(lhs-rhs), [al, be, ga], dict=True) == [{al: 0, be: 0, ga: 0}]

# overlap route
c = symbols('c', real=True)
assert solveset(c**2 - c >= 0, c, Interval(0, 1)) == S.Reals.intersect({0, 1})

# nonlinear flow copying |0> and |+>
vv = T(plus, e0); bb = T(plus, plus)
w = (T(e0, e1) + T(e1, e1))/sqrt(2)
assert (vv.H*w)[0] == 0 and simplify((vv+w)/sqrt(2) - bb) == zeros(4, 1)
K = I*(w*vv.H - vv*w.H); P = (K*K).applyfunc(simplify)
assert K == K.H and simplify(P*P - P) == zeros(4) and simplify(P - vv*vv.H - w*w.H) == zeros(4)
def U(th): return eye(4) - P + cos(th)*P - I*sin(th)*K
def flow(psi, wt):
    g = simplify((psi.H*P*psi)[0])
    return (U(wt*(2*g-1))*psi).applyfunc(simplify), g
for psi, target, g0 in ((T(e0, e0), T(e0, e0), Rational(1, 2)), (vv, bb, 1)):
    out, g = flow(psi, pi/4)
    assert g == g0 and simplify(out - target) == zeros(4, 1) and simplify((out.H*out)[0]) == 1
assert (T(e0, e0).H*vv)[0] == 1/sqrt(2) and (T(e0, e0).H*bb)[0] == Rational(1, 2)
# negative control: the same rotation as a LINEAR map moves |00> and fails
assert simplify(U(pi/4)*T(e0, e0) - T(e0, e0)) != zeros(4, 1)

# signalling: chance that the two copies differ
def differ(states):
    tot = 0
    for s in states:
        o = T(s, s)
        tot += Rational(1, 2)*(abs(o[1])**2 + abs(o[2])**2)
    return simplify(tot)
assert differ([e0, e1]) == 0 and differ([plus, minus]) == Rational(1, 2)
# both ensembles have the same density operator
assert simplify(e0*e0.T + e1*e1.T - plus*plus.T - minus*minus.T) == zeros(2)
# CNOT writes "differ" on the second copy
cnot = Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
def second_one(states):
    return simplify(sum(Rational(1, 2)*(abs((cnot*T(s, s))[1])**2 + abs((cnot*T(s, s))[3])**2) for s in states))
assert second_one([e0, e1]) == 0 and second_one([plus, minus]) == Rational(1, 2)
print("F01 PASS")
