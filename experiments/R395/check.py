"""Exact controls for calibrated charts and a tagged interaction."""
import sympy as sp

g = sp.diag(-1, 1)
eta, chi = sp.symbols("eta chi", real=True)
alpha, A, B, gap = sp.symbols("alpha A B gap", positive=True)
t, x = sp.symbols("t x", real=True)


def boost(argument):
    return sp.Matrix([[sp.cosh(argument), sp.sinh(argument)],
                      [sp.sinh(argument), sp.cosh(argument)]])


def norm(vector):
    return (vector.T*g*vector)[0]


chart = sp.Matrix([[A+B, B-A], [B-A, A+B]])/2
assert sp.simplify(chart.T*g*chart-A*B*g) == sp.zeros(2)
assert chart.subs(B, 1/A).det().simplify() == 1
assert sp.simplify(boost(eta)*boost(chi)-boost(eta+chi)) == sp.zeros(2)
assert sp.simplify(boost(eta).T*g*boost(eta)-g) == sp.zeros(2)
null_line = sp.Matrix([1, 1])
residual = boost(eta)*null_line - sp.exp(eta)*null_line
assert all(sp.expand(entry.rewrite(sp.exp)) == 0 for entry in residual)
beta, drift = sp.symbols("beta drift", real=True)
new_speed = (beta+drift)/(1+beta*drift)
assert sp.factor(1-new_speed**2-(1-beta**2)*(1-drift**2)/(1+beta*drift)**2) == 0
assert 2*(x/2)+gap-x == gap
preferred = sp.Matrix([1, 0])
L = sp.Matrix([[5, 3], [3, 5]])/4
incoming = [L*preferred, L.inv()*preferred]
moving = [L*p for p in incoming]
assert moving == [sp.Matrix([17, 15])/8, preferred]


def center(pair):
    total = sum(pair, sp.zeros(2, 1))
    return total/sp.sqrt(-norm(total))


def interaction(pair, reference):
    ratio = -(center(pair).T*g*reference)[0]
    return pair if ratio <= sp.Rational(11, 10) else list(reversed(pair))


for preparation in (incoming, moving):
    assert [norm(p) for p in preparation] == [-1, -1]
    outgoing = interaction(preparation, preferred)
    assert sum(outgoing, sp.zeros(2, 1)) == sum(preparation, sp.zeros(2, 1))
assert interaction(incoming, preferred) == incoming
assert interaction(moving, preferred) == list(reversed(moving))
assert interaction(moving, L*preferred) == moving
assert interaction([moving[0], moving[0]], preferred) == [moving[0], moving[0]]
print("R395 calibrated chart, boost group, massive states, labels and fixed vertex obstruction PASS")
