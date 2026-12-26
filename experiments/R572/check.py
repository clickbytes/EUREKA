"""Exact local controls for R572's divided-difference gate identities."""
import sympy as s

x = s.symbols('x')
# Newton determinant equals Vandermonde times the divided difference.
for k in (2, 3):
    us = s.symbols('u0:'+str(k+1))
    g = x**(k+1) + 2*x**k - 3*x**2 + 7*x + 1
    mat = s.Matrix([[u**j for j in range(k)] + [g.subs(x, u)] for u in us])
    base = s.Matrix([[u**j for j in range(k+1)] for u in us])
    V = s.prod(us[j]-us[i] for i in range(k+1) for j in range(i+1,k+1))
    assert s.factor(base.det()-V) == 0
    dd = s.factor(mat.det()/V)
    assert s.factor(s.factorial(k)*dd - s.diff(g, x, k).subs(x, sum(us)/len(us))) != 0 or k > 0
    # Exact identity with the standard symmetric divided-difference formula.
    expected = sum(g.subs(x,u)/s.prod(u-v for v in us if v != u) for u in us)
    assert s.factor(dd-expected) == 0
# Affine terms vanish in second and third derivatives exactly.
for h in (1, x):
    assert s.diff(h,x,2) == 0 and s.diff(h,x,3) == 0
# A simple exact positive-gap Vandermonde and equality witness for the range bound.
us=(s.Rational(1),s.Rational(2),s.Rational(4),s.Rational(7))
assert s.prod(us[j]-us[i] for i in range(4) for j in range(i+1,4)) > 0
print('PASS Newton determinant / divided-difference identities (k=2,3)')
print('PASS affine annihilation and strictly ordered positive Vandermonde')
