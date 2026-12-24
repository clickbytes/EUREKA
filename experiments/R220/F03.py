"""R220 F03: Galilean balance, witness and limit."""
import sympy as sp

u, v, m, B, K, Q = sp.symbols('u v m B K Q')
E = lambda mm, s, U: mm * s**2 / 2 + U
# transformation
assert sp.expand(E(m, v - u, B) - (E(m, v, B) - u * m * v + m * u**2 / 2)) == 0
# witness: 2 -> 1 + 1 with release Q, in any frame
s = sp.sqrt(Q)
before = (2 * (-u), E(2, -u, Q))
after = ((s - u) + (-s - u), E(1, s - u, 0) + E(1, -s - u, 0))
assert all(sp.expand(a - b) == 0 for a, b in zip(before, after))
# negative control: non-conserved mass breaks boosted momentum
assert sp.expand(2 * (-u) - ((-u) + 2 * (-u))) != 0
# limit
L = -m / K * sp.sqrt(1 - K * v**2) + B
ser = sp.series(L, K, 0, 2).removeO()
assert sp.simplify(ser - (B - m / K + m * v**2 / 2 + m * K * v**4 / 8)) == 0
# a reaction with Q != 0 cannot keep every mass fixed
dm, dU, m1 = sp.symbols('dm dU m1')
assert sp.solve(sp.Poly(dm - K * dU, K).coeffs(), [dm, dU], dict=True) == [{dm: 0, dU: 0}]
# K-dependent mass difference K*dU gives the finite release -dU
assert sp.limit(-(K * dU) / K, K, 0) == -dU
print('PASS R220 F03')
