"""F05: spectra of the listed alternatives and the numbers of the chosen experiment."""
import sympy as sp

k, c, D, a, d = sp.symbols("k c Delta a d", positive=True)
assert sp.limit(c*k/k, k, 0) == c                       # sound
assert sp.limit(a*k**2/k, k, 0) == 0                    # ideal gas, ferromagnet
assert sp.limit(sp.sqrt(D**2 + (c*k)**2)/k, k, sp.oo) == c   # relativistic gap: infimum c
assert sp.diff(sp.sqrt(D**2 + (c*k)**2)/k, k).subs({D: 1, c: 1, k: 1}) < 0
# Raman et al.: onset about 1.6 mm/s, peak sound speed 6.2 mm/s (no uncertainties quoted)
ratio = sp.Rational("6.2")/sp.Rational("1.6")
assert 3 < ratio < 4
print("PASS F05")
