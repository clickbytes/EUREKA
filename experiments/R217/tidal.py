"""Exact controls for R217/F01 and F02; no numerical trajectory evolution."""
import sympy as sp

x, y, t = sp.symbols("x y t", real=True)
c = sp.symbols("c", positive=True)
a, b, d, e = sp.symbols("a b d e", positive=True)
delta = sp.Function("delta")(x, y)
r = sp.exp(delta)
h = sp.log((a + b*r)/(d + e*r))
fi, fj = b*r/(a + b*r), e*r/(d + e*r)
q = sp.Matrix([sp.diff(delta, p) for p in (x, y)])
H = sp.hessian(delta, (x, y))
predicted = (fi-fj)*(H+(1-fi-fj)*q*q.T)
assert (sp.hessian(h, (x, y))-predicted).applyfunc(sp.simplify) == sp.zeros(2)

# A common spatial scale cancels from the difference, including its Hessian.
scale = sp.exp(x*y + x**2)
mi = scale*(1 + 2*sp.exp(x + y + x*y))
mj = scale*(2 + sp.exp(x + y + x*y))
acc_i = -c**2*sp.Matrix([sp.diff(sp.log(mi), p) for p in (x, y)])
acc_j = -c**2*sp.Matrix([sp.diff(sp.log(mj), p) for p in (x, y)])
assert ((acc_i-acc_j).jacobian((x, y)) + c**2*sp.hessian(sp.log(mi/mj), (x, y))).applyfunc(sp.simplify) == sp.zeros(2)

# Pure rows, proportional rows, and coefficient zero/sign branches.
assert sp.hessian(sp.log(r), (x, y)) == H
assert sp.hessian(sp.log(sp.cancel((2+4*r)/(1+2*r))), (x, y)) == sp.zeros(2)
for p, qv, sign in [(sp.Rational(1, 5), sp.Rational(2, 5), 1),
                   (sp.Rational(1, 5), sp.Rational(4, 5), 0),
                   (sp.Rational(3, 5), sp.Rational(4, 5), -1)]:
    assert sp.sign(1-p-qv) == sign

# Stationary ratio with nonzero curvature, and constant ratio with varying Lambda.
d0 = x**2 + y**2
h0 = sp.log((1+2*sp.exp(d0))/(2+sp.exp(d0)))
assert sp.hessian(h0, (x, y)).subs({x: 0, y: 0}) == sp.eye(2)*sp.Rational(2, 3)
assert sp.hessian(sp.log(sp.cancel((sp.Rational(3)*scale)/(sp.Rational(5)*scale))), (x, y)) == sp.zeros(2)

# Local Minkowski metric; x0 in metres. A varying normalized common velocity
# gives the nontrivial projected derivative term along x at the origin.
eta = sp.diag(-1, 1)
k, G, T, B = sp.symbols("k G T B", real=True)
U = c*sp.Matrix([sp.cosh(k*x), sp.sinh(k*x)])
P = sp.eye(2) + U*U.T*eta/c**2
logratio = T*t + G*x + B*x*x/2  # t here denotes x0, in metres
grad_h = eta*sp.Matrix([sp.diff(logratio, p) for p in (t, x)])
force = -c**2*P*grad_h
H_h = sp.hessian(logratio, (t, x))
xi = sp.Matrix([0, 1])
expected_at_release = -c**2*P*eta*H_h*xi - (grad_h.T*eta*U)[0]*sp.diff(U, x)
assert (P*sp.diff(force, x) - expected_at_release).applyfunc(sp.simplify) == sp.zeros(2, 1)
assert ((P*sp.diff(force, x)).subs(x, 0)-sp.Matrix([0, -c**2*(B+T*k)])).applyfunc(sp.simplify) == sp.zeros(2, 1)
assert (U.T*eta*force)[0].simplify() == 0
print("PASS R217 F01–F02 Hessian, sign and zero branches, release gradient and projected velocity-extension term")
