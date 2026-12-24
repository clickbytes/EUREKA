"""R259/F01: reversal symmetry of response. Exact rational checks."""
from itertools import product
from sympy import Matrix, Rational as R, I, symbols, expand, zeros, diag

# Finite reversible model: position x in Z_5, velocity s; theta flips s.
N = 5
states = list(product(range(N), (1, -1)))
step = lambda z, n: ((z[0] + n * z[1]) % N, z[1])
th = lambda z: (z[0], -z[1])
for z in states:
    assert th(step(th(z), 1)) == step(z, -1)

w = [R(k, 15) for k in (1, 2, 3, 4, 5)]          # non-uniform, depends on x
pi = {z: R(1, 2 * N) for z in states}            # stationary and even
mean = lambda f: sum(pi[z] * f(z) for z in states)
f1 = lambda z: w[z[0]]                           # even
f2 = lambda z: int(z[0] in (0, 2))               # even
f3 = lambda z: z[1] * (w[z[0]] + int(z[0] == 1))  # odd
var = [(f1, 1), (f2, 1), (f3, -1)]
def C(n):
    return Matrix(3, 3, lambda i, j: mean(lambda z: var[i][0](step(z, n)) * var[j][0](z))
                  - mean(var[i][0]) * mean(var[j][0]))
E = diag(1, 1, -1)
for n in range(8):
    assert C(n) == E * C(n).T * E
    flux = C(n) - C(0)                           # flux over n steps per unit lambda
    assert flux == E * flux.T * E
    # the flux really is the change of the mean from the tilted start
    lam = [R(1, 100), R(-1, 70), R(1, 90)]
    for i in range(3):
        g = lambda z: 1 + sum(lam[j] * (var[j][0](z) - mean(var[j][0])) for j in range(3))
        d = mean(lambda z: g(z) * (var[i][0](step(z, n)) - var[i][0](z)))
        assert d == sum(flux[i, j] * lam[j] for j in range(3))
assert any(C(n)[0, 2] != 0 for n in range(8))    # mixed parity is not empty
assert any(C(n)[0, 2] != C(n)[2, 0] for n in range(8))  # Casimir sign matters

# Quantum, three levels, E = 0,1,2 (hbar = 1), t = pi/2: phases are 1, i, -1.
def U(Vm):
    return Vm * diag(1, -I, -1) * Vm.H           # exp(-i H t)
def kubo(H_vec, rho, X, Y, w_sym):
    """sum_mn w_mn X_mn Y_nm in the energy basis."""
    Xe, Ye = H_vec.H * X * H_vec, H_vec.H * Y * H_vec
    return expand(sum(w_sym[m][n] * Xe[m, n] * Ye[n, m] for m in range(3) for n in range(3)))
q = symbols('q01 q02 q12', real=True)
p = symbols('p0 p1 p2', positive=True)           # any stationary weights
ws = [[p[0], q[0], q[1]], [q[0], p[1], q[2]], [q[1], q[2], p[2]]]
c, s = R(3, 5), R(4, 5)
O = Matrix([[c, -s, 0], [s, c, 0], [0, 0, 1]]) * Matrix([[1, 0, 0], [0, c, -s], [0, s, c]])
A = Matrix([[1, 2, 0], [2, 0, 1], [0, 1, -1]])
B = Matrix([[0, 1, 3], [1, 2, 0], [3, 0, 1]])
def corr(V, X, Y):                               # (X(t), Y) Kubo-Mori
    u = U(V)
    return kubo(V, None, u.H * X * u, Y, ws)
def comm(V, X, Y):                               # Tr rho i[X(t), Y]
    u = U(V)
    Xt = u.H * X * u
    rho = V * diag(*p) * V.H
    return expand((rho * (I * (Xt * Y - Y * Xt))).trace())
assert expand(corr(O, A, B) - corr(O, B, A)) == 0
assert expand(comm(O, A, B) - comm(O, B, A)) == 0
# A field: complex eigenvectors. V(-B) = conj V(B).
W = diag(1, I, 1) * O * diag(1, 1, (3 + 4 * I) / 5) * O
Wm = W.conjugate()
assert expand(corr(W, A, B) - corr(Wm, B, A)) == 0
assert expand(comm(W, A, B) - comm(Wm, B, A)) == 0
assert expand(corr(W, A, B) - corr(W, B, A)) != 0      # control: fixed field
assert expand(comm(W, A, B) - comm(W, B, A)) != 0
print("ok F01")
