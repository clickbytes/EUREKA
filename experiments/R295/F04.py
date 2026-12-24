"""F04: scale freedom against a mass scale."""
import sympy as sp

Q, m, lam = sp.symbols("Q m lam", positive=True)
F = 1 + Q / (Q + m)
assert sp.simplify(F.subs({Q: lam * Q, m: lam * m}, simultaneous=True) - F) == 0  # common factor
assert sp.simplify(F.subs(Q, lam * Q) - F) != 0                                   # a fixed scale
print("PASS F04")
