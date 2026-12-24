"""R268 F03: exact checks for transitions."""
import sympy as sp

N = 14
a = sp.zeros(N)
for n in range(1, N):
    a[n-1, n] = sp.sqrt(n)
ad = a.T


def changes(M, n0=6):
    return {f - n0 for f in range(N) if sp.expand(M[f, n0]) != 0}


for k in (1, 2, 3):
    assert changes(a**k) == {-k}
    V = a**k + ad**k
    assert changes(V) == {-k, k}
    assert changes(V*V) == {-2*k, 0, 2*k}
assert changes(a**2 * a**2) == {-4}

# a power of x is not a power of a
x = a + ad
assert changes(x*x) == {-2, 0, 2}
assert changes(x**3) == {-3, -1, 1, 3}

# two couplings at once mix the steps (control for "multiples of k")
V = a + ad + a**2 + ad**2
assert 1 in changes(V*V) and 3 in changes(V*V)

# two-level partner: N + k |e><e| is conserved, so change is 0 or +-k at all orders
sm = sp.Matrix([[0, 1], [0, 0]])          # basis (g, e)
kron = sp.kronecker_product
for k in (1, 2, 3):
    Vk = kron(a**k, sm.T) + kron(ad**k, sm)
    Q = kron(sp.diag(*range(N)), sp.eye(2)) + k*kron(sp.eye(N), sp.diag(0, 1))
    assert (Q*Vk - Vk*Q).expand() == sp.zeros(2*N)
    bad = kron(a**k + ad**k, sm + sm.T)     # keeps counter terms
    assert (Q*bad - bad*Q).expand() != sp.zeros(2*N)

# three-field monomial: every order changes (n1,n2,n3) by a multiple of e = (1,1,-1)
e = (1, 1, -1)
reach = {(0, 0, 0)}
for order in range(5):
    reach = {tuple(r[i] + s*e[i] for i in range(3)) for r in reach for s in (1, -1)}
    assert all(r[0] == r[1] == -r[2] for r in reach)
print('F03 ok')
