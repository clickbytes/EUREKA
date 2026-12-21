"""Reproduce the two series from explicit coefficients and velocity."""
import sympy as s

z, p = s.symbols('z p', real=True)
a, m, c, U = s.symbols('a m c U', positive=True)
root = s.sqrt(1 + z**2)
log = 1 + s.log(s.cosh(z))
x = sum(z**(2*k)/s.factorial(2*k) for k in range(1, 4))
direct = [sum(s.binomial(s.S.Half, k)*z**(2*k) for k in range(4)),
          (1+x-x**2/2+x**3/3).series(z, 0, 8).removeO()]
for f, velocity, target in zip([root, log], [z/root, s.tanh(z)], direct):
    assert s.simplify(f.diff(z)-velocity) == 0
    integrated = 1+s.integrate(velocity.series(z, 0, 7).removeO(), z)
    assert s.expand(integrated-target) == 0
    print(integrated)
assert s.expand(direct[1]-direct[0]-z**4/24+29*z**6/720) == 0
for f, ref in [(root, '2.23606797749979'), (log, '2.3250027473578645')]:
    norm = f.diff(z)**2+(f-z*f.diff(z))**2
    for expr, expected in [(f, ref), (norm, '1' if f == root else '1.0869165621356836')]:
        value = expr.subs(z, 2).evalf(40)
        print(value, 'absolute error', abs(value-s.Rational(expected)))
        assert abs(value-s.Rational(expected)) < 5e-14
H = U*(1+s.log(s.cosh(a*p*c/U))/a)
assert H.diff(p, 2).subs(p, 0) == a*c**2/U
fixed = H.subs(U, a*m*c**2)
assert s.simplify(fixed.diff(a)-m*c**2) == 0 and s.simplify(fixed.diff(a, p)) == 0
print('PASS reproduction')
