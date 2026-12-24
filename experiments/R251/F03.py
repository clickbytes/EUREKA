"""R251 F03: heat statement versus unattainability, exact countermodels."""
from sympy import Rational, diff, integrate, limit, log, oo, symbols

T, X, V = symbols("T X V", positive=True)

# HS true, UN false: S = X T^3, X in [0,1]
S = X * T**3
F = -X * T**4 / 4
assert -diff(F, T) == S and diff(F, T, 2) == -3 * X * T**2   # concave in T
assert limit(S, T, 0, "+") == 0
assert S.subs(X, 0) == 0 == limit(S.subs(X, 1), T, 0)         # (T1,0) -> (0,1)
assert diff(S, T).subs(X, 0) == 0                              # C vanishes there
assert diff(S, T).subs({X: 1, T: 2}) > 0                       # control

# UN true, HS false: ideal gas
Sg = log(V) + Rational(3, 2) * log(T)
assert limit(Sg.subs(V, 1), T, 0, "+") == -oo
assert diff(Sg.subs(V, 2) - Sg.subs(V, 1), T) == 0 and Sg.subs(V, 2) != Sg.subs(V, 1)

# no overlap (reversible reach)
a, b = T / (T + 1), 2 + T / (T + 1)
assert (limit(a, T, 0), limit(a, T, oo), limit(b, T, 0), limit(b, T, oo)) == (0, 1, 2, 3)
assert diff(a, T).subs(T, 5) > 0
# with all entropy-raising steps: from (T,a) entropy is below S(0,b)
assert a.subs(T, 7) < limit(b, T, 0)

# no reach: two substances
sa, sb = T, 1 + T
assert sb.subs(T, 0) != sa.subs(T, 0) and sa.subs(T, 1) == sb.subs(T, 0)  # overlap holds

# OVER does not follow from connected X, continuous S(0,X), C > 0 ...
c = 2 * X + T / (T + 1)  # X in [0, 1]
assert limit(c, T, 0) == 2 * X and diff(c, T).subs(T, 3) > 0
assert limit(c.subs(X, 0), T, oo) == 1 < limit(c.subs(X, 1), T, 0) == 2
# ... yet some pair is joined: (T=1, X=0) -> (0, X=1/4)
assert c.subs({X: 0, T: 1}) == limit(c.subs(X, Rational(1, 4)), T, 0)
print("ok F03")
