"""F05 arithmetic of the quoted totals (values from opened sources)."""
import sympy as sp

count, ec = sp.Rational('99.1'), sp.Rational('4.3')     # elastic + inelastic
fwd, ef = sp.Rational('98.6'), sp.Rational('2.2')       # elastic forward + theorem
diff = count - fwd
quad = sp.sqrt(ec**2 + ef**2)
assert diff == sp.Rational(1, 2) and abs(quad - sp.Rational('4.83')) < sp.Rational('0.01')
assert diff < quad
# luminosity enters counting as 1/L and the forward route as 1/sqrt(L)
L, A, B = sp.symbols('L A B', positive=True)
dlog = lambda s: sp.simplify(L * s.diff(L) / s)
assert dlog(A / L) == -1 and dlog(sp.sqrt(B / L)) == -sp.Rational(1, 2)
# the step the proof uses, checked on one partial wave with absorption:
# scattered + inflow = forward, and scattered alone falls short
k = sp.symbols('k', positive=True)
a, b = sp.symbols('a b', real=True)                  # S0 = a + i b
sc = sp.pi / k**2 * ((1 - a)**2 + b**2)
inflow = sp.pi / k**2 * (1 - a**2 - b**2)
f0 = (a + sp.I * b - 1) / (2 * sp.I * k)
fw = 4 * sp.pi / k * sp.im(f0)
assert sp.simplify(sc + inflow - fw) == 0
assert sp.simplify((sc - fw).subs({a: 0, b: 0})) != 0
print('F05 PASS')
