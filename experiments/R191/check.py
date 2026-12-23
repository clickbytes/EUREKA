"""R191. Exact ratio, moment, dwell and width controls in dimensionless units."""

import sympy as sp


def equal(left, right):
    delta = sp.simplify(left-right)
    if delta != 0:
        raise AssertionError(delta)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. M2 is the uniform second moment. X and Y use B as reference.
mu, M2 = sp.symbols("mu M2", positive=True)
X, Y = 1/mu, M2/mu
equal(1/X, mu)
equal(Y/X, M2)
equal((X*Y-1)/X**2, M2-mu**2)
equal((1+mu)/(2*mu), (1+X)/2)
equal(Y.subs(M2, mu**2), mu)

# F02. L,R are the distances from the mean to the candidate edges.
L, R, V = sp.symbols("L R V", positive=True)
y = sp.symbols("y", real=True)
equal((y+L)*(R-y), L*R+(R-L)*y-y**2)
equal((L+R)**2-4*L*R, (L-R)**2)

# F03. Lagrange basis at the candidate edges and the mean.
nodes = (-L, 0, R)
basis = (y*(y-R)/(L*(L+R)), (y+L)*(R-y)/(L*R), y*(y+L)/(R*(L+R)))
weights = (V/(L*(L+R)), 1-V/(L*R), V/(R*(L+R)))
for degree, target in enumerate((1, 0, V)):
    equal(sum(h*z**degree for h, z in zip(basis, nodes)), y**degree)
    equal(sum(w*z**degree for w, z in zip(weights, nodes)), target)
eps, c1, c2 = sp.symbols("eps c1 c2", real=True)
ramp = (c1, c2, 1-c1-c2)
dwell = [w-eps*c for w, c in zip(weights, ramp)]
equal(sum(dwell), 1-eps)
for h, w, c in zip(basis, weights, ramp):
    equal(eps*c+sum(t*h.subs(y, z) for t, z in zip(dwell, nodes)), w)

# Exact piecewise linear control for x_i=x_f=mu=1, edges 1/2 and 3/2.
# Four equally timed ramps traverse each half twice. Their total time is 1/4.
s = sp.symbols("s", real=True)
half = sp.S.Half
knots = (0, -half, 0, half, 0)
waits = (sp.Rational(5, 24), sp.Rational(1, 3), sp.Rational(5, 24))
for degree, target in enumerate((1, 0, sp.Rational(1, 8))):
    ramps = sum(sp.integrate((v+(w-v)*s)**degree, (s, 0, 1))/16
                for v, w in zip(knots, knots[1:]))
    equal(ramps+sum(t*z**degree for t, z in zip(waits, knots[1:-1])), target)

# F04. Width at the contact LR=V, with one-sided band and endpoint clamps.
equal((L+V/L).diff(L), (L**2-V)/L**2)
equal(L+V/L-2*sp.sqrt(V), (L-sp.sqrt(V))**2/L)
# Interpolate a closed optimizer toward the full, strictly feasible band.
A, B = sp.symbols("A B", positive=True)
left = L+s*(A-L)
right = R+s*(B-R)
equal(left*right-L*R, s*((A-L)*R+L*(B-R))+s**2*(A-L)*(B-R))
# An asymmetric cap A=1/4, B=1 at V=1/8 forces L<=1/4 and R>=1/2.
v = sp.Rational(1, 8)
cap = sp.Rational(1, 4)
equal(cap+v/cap, sp.Rational(3, 4))
require(cap < sp.sqrt(v))
require(cap*1 > v)
# Endpoint-forced width with a=b=1/2 allows strict slack and attainment.
require(half**2 > v)
equal(2*sp.sqrt(v), sp.sqrt(2)/2)

# Evaluate the closed contact optimizer for exact rational controls.
# Inputs satisfy 0<V<AB and ab<=V. The returned contact is not attained.
def contact(A, B, a, b, variance):
    lower = max(a, variance/B)
    upper = min(A, variance/b) if b else A
    require(lower <= upper)
    lft = min(upper, max(lower, sp.sqrt(variance)))
    return lft, variance/lft


for left_cap, right_cap, a, b, lft, rgt in [
        (1, 1, 0, 0, sp.sqrt(v), sp.sqrt(v)),
        (cap, 1, 0, 0, cap, half),
        (1, cap, 0, 0, half, cap),
        (1, 1, half, 0, half, cap),
        (1, 1, 0, half, cap, half),
        (1, 1, cap, half, cap, half)]:
    result = contact(left_cap, right_cap, a, b, v)
    equal(result[0], lft)
    equal(result[1], rgt)

# F05. The two-node affine construction imposes only the mean.
equal(R/(L+R)+L/(L+R), 1)
equal(-L*R/(L+R)+R*L/(L+R), 0)
wave = 1+half*sp.sin(2*sp.pi*s)
mean = sp.integrate(wave, (s, 0, 1))
equal(1/mean, 1)
equal(sp.integrate(wave**2, (s, 0, 1))/mean, 1+v)
equal(sp.integrate((1+wave)/2, (s, 0, 1))/mean, 1)
require(sp.Rational(4, 5)**2 > v)
print("R191 F01–F05: ratios, strict support, corrected dwells and span controls PASS")
