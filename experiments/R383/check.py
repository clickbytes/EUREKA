"""Exact controls for product-grid area and density ambiguity."""
import sympy as sp

t, x, u, v, origin1, origin2 = sp.symbols("t x u v origin1 origin2", real=True)
s, A, B, T, rho, width, eps = sp.symbols("s A B T rho width eps", positive=True)
labels = sp.Matrix([t-x/s, t+x/s])
assert labels.jacobian([t, x]).det() == 2/s
null_metric = sp.Matrix([[0, sp.Rational(1, 2)], [sp.Rational(1, 2), 0]])
assert null_metric.det() == -sp.Rational(1, 4)
assert sp.integrate(2*t, (t, 0, T/2))*2 == T**2/2
transformed = sp.Matrix([A*u+origin1, B*v+origin2])
jac = transformed.jacobian([u, v])
assert jac.T*null_metric*jac == A*B*null_metric
swap = sp.Matrix([[0, 1], [1, 0]])
assert swap.T*null_metric*swap == null_metric
assert swap.det() == -1
assert sp.diag(-1, 1)*null_metric*sp.diag(-1, 1) == -null_metric
assert (A*B*u*v).subs(B, 1/A) == u*v
z = sp.symbols("z", real=True)
change = eps*width*z**2*(1-z)**2
assert change.subs(z, 0) == change.subs(z, 1) == 0
assert sp.diff(change, z).subs(z, 0) == sp.diff(change, z).subs(z, 1) == 0
assert change.subs(z, sp.Rational(1, 2)) == eps*width/16
outside = u + (u-T)**3/T**2
assert outside.subs(u, T) == T
assert sp.diff(outside, u).subs(u, T) == 1
f = u + u**3/T**2
weight = rho/(1+3*u**2/T**2)
assert sp.simplify(sp.diff(f, u)*weight-rho) == 0
assert f.subs(u, T) == 2*T
assert sp.integrate(sp.simplify(weight*sp.diff(f, u)/2), (u, 0, T), (v, 0, T)) == rho*T**2/2
assert sp.diff(u*v/T**2, u, v) == T**-2
print("R383 diamond, orientation, normalized slopes, finite windows and density controls PASS")
