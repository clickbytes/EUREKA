"""F05: reciprocity of linearized mass action."""
import sympy as sp

k, m = sp.symbols('k m', positive=True)
def L(nus, R):
    out = sp.zeros(3, 3)
    for v, r in zip(nus, R):
        v = sp.Matrix(v)
        out += r*v*v.T
    return out
M = L([[-1, -1, 1], [-2, 0, 1]], [k, m])
assert M == M.T and M.is_positive_semidefinite is not False
x = sp.Matrix(sp.symbols('x0:3'))
assert sp.expand((x.T*M*x)[0] - k*(x[2]-x[0]-x[1])**2 - m*(x[2]-2*x[0])**2) == 0
# ring without reversal, equal shares
ring = sp.zeros(3, 3)
for i in range(3):
    for j, rate in (((i+1) % 3, 2), ((i-1) % 3, 1)):
        ring[i, i] -= rate
        ring[j, i] += rate
assert -ring == sp.Matrix([[3, -1, -2], [-2, 3, -1], [-1, -2, 3]])
assert ring != ring.T
print("F05 ok")
