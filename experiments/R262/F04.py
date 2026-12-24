"""R262 F04: exponent forced by scale invariance; 5/3 against logarithmic growth."""
import sympy as sp

h, lam, r, k, N = sp.symbols("h lambda r k N", positive=True)
sol = sp.solve(sp.Eq(3*h, 1), h)
assert sol == [sp.Rational(1, 3)] and 2*sol[0] == sp.Rational(2, 3)
assert sp.simplify(((lam*r)**(3*sol[0])) - lam*r) == 0

low53 = sp.integrate(k**sp.Rational(-5, 3), (k, 1, N))
low1 = sp.integrate(1/k, (k, 1, N))
assert sp.limit(low53, N, sp.oo) == sp.Rational(3, 2)     # bounded
assert sp.limit(low1, N, sp.oo) == sp.oo                  # logarithmic
assert sp.limit(low53/sp.log(N), N, sp.oo) == 0
# exponent bookkeeping: S2 ~ r^z  <->  E ~ k^-(1+z)
assert 1 + 2*sol[0] == sp.Rational(5, 3) != 2
print("ok F04")
