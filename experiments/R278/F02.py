from sympy import symbols, Matrix, Rational, I, solve, simplify, sqrt, diag, zeros, eye

# Theorem A, Lorentz: unknown P = lam*G + d, energy offset c0
lam, G0, Gx, Px, c0, b = symbols('lam G0 Gx Px c0 b')
gam = 1/sqrt(1 - b**2)
eq = lam*gam*(G0 - b*Gx) + c0 - gam*(lam*G0 + c0 - b*Px)
sol = solve(eq, Px)[0]
rest = simplify(sol - lam*Gx)
assert simplify(rest.subs(b, Rational(3, 5)) + rest.subs(b, Rational(-3, 5))) == 0   # odd in beta
assert solve(rest.subs(b, Rational(3, 5)), c0) == [0]
assert simplify(sol.subs(c0, 0) - lam*Gx) == 0

# Theorem A, Galilean: v (P - lam G) = (m - lam mu) v^2/2 for v = +-1
P, G, m, mu = symbols('P G m mu')
s = solve([(P - lam*G) - (m - lam*mu)/2, -(P - lam*G) - (m - lam*mu)/2], [P, m], dict=True)[0]
assert simplify(s[P] - lam*G) == 0 and simplify(s[m] - lam*mu) == 0

# explicit boost beta = 3/5 on two quanta (E, px, py), c = 1
L = Matrix([[Rational(5, 4), -Rational(3, 4), 0], [-Rational(3, 4), Rational(5, 4), 0], [0, 0, 1]])
M2 = lambda v: v[0]**2 - v[1]**2 - v[2]**2
g = Matrix([1, 1, 0]) + Matrix([1, 0, 1])
assert M2(g) != 0 and M2(L*g) == M2(g)
f = lambda v: (1 + M2(v))*v               # EGN dropped, MCV kept
assert f(L*g) == L*f(g) and f(g)[0] != g[0]
h = lambda v: diag(1, 2, 2)*v              # P = 2 G: not a four-vector (negative control)
assert h(L*g) != L*h(g)

# polarisation: diagonal values on e_i, e_i+e_j, e_i+i e_j fix X
x = symbols('x0:9')
X = Matrix(3, 3, x)
vecs = [eye(3)[:, i] for i in range(3)]
vecs += [eye(3)[:, i] + z*eye(3)[:, j] for i in range(3) for j in range(i + 1, 3) for z in (1, I)]
eqs = [(v.H*X*v)[0] for v in vecs]
assert solve(eqs, x, dict=True) == [{xi: 0 for xi in x}]
assert solve(eqs[:3], x, dict=True) != [{xi: 0 for xi in x}]   # basis states alone do not

# MMR only at large amplitude: N + 1 - delta_{N0}
p = lambda n: n + 1 - (1 if n == 0 else 0)
assert p(1) - p(0) == 2 and p(5) - p(4) == 1 and Rational(p(10**6), 10**6) - 1 < Rational(1, 10**5)

# standing wave one step: momentum +-k equal odds
s2 = Matrix([1, 1])/sqrt(2)
Pm = diag(1, -1)
assert (s2.H*Pm*s2)[0] == 0 and (s2.H*Pm*Pm*s2)[0] == 1
print('F02 ok')
