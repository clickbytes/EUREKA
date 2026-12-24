from sympy import Matrix

lam = Matrix([1, 3, 2])
energy = Matrix([[-1, -1, 2]])
assert energy.rank() == 1 and energy*lam == Matrix([0])      # FR47 model
# transfers of a(w=1,k=(1,0)) + b(w=1,k=(0,1)) -> c(w=2,k=(1,1))
M = Matrix([[-1, -1, 2], [-1, 0, 1], [0, -1, 1]])
assert M.rank() == 2 and len(M.nullspace()) == 1 and M*lam != Matrix([0, 0, 0])
assert M*Matrix([1, 1, 1]) == Matrix([0, 0, 0])
# collinear massless: momentum rows add nothing
C = Matrix([[-1, -1, 2], [-1, -1, 2]])
assert C.rank() == 1 and C*lam == Matrix([0, 0])
# HOM dropped: conserves momentum with constants 1,2 but not wave number
l2, delta = Matrix([1, 2]), Matrix([2, -1])
assert l2.dot(delta) == 0 and sum(delta) != 0
# CON dropped: conserves wave number, not momentum
delta = Matrix([1, -1])
assert sum(delta) == 0 and l2.dot(delta) != 0
# helicity: lp G+ + lm G- is boost covariant for any lp, lm; parity (+ <-> -, k -> -k) needs lp = lm
B = Matrix([[5, -3], [-3, 5]])/4
Gp, Gm = Matrix([1, 1]), Matrix([2, -2])
P = lambda a, b: 1*a + 2*b
assert P(B*Gp, B*Gm) == B*P(Gp, Gm)
R = Matrix.diag(1, -1)
assert P(R*Gm, R*Gp) != R*P(Gp, Gm)
# Compton-Simon figures quoted: 18 of 38, 20 others
assert 18 + 20 == 38
print('F05 ok')
