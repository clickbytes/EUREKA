"""R268 F01: exact checks for one mode (hand-coded identities)."""
import sympy as sp

w, h = sp.symbols('omega h', positive=True)
lam = 1  # units with lambda = 1
N = 12


def c(n, hh):
    """a a_dag^n v = c_n a_dag^(n-1) v."""
    return 2*lam*(n//2) if n % 2 == 0 else 2*lam*(n//2 + hh)


def chain(cs):
    """a and a_dag in the basis e_n = a_dag^n v."""
    A, B = sp.zeros(N), sp.zeros(N)
    for n in range(1, N):
        A[n-1, n] = cs(n)
        B[n, n-1] = 1
    return A, B


# Theorem B: recursion c_n + c_{n+1} = 2 lam (n + h) with c_0 = 0.
assert c(0, h) == 0
for n in range(N):
    assert sp.simplify(c(n, h) + c(n+1, h) - 2*lam*(n+h)) == 0

A, B = chain(lambda n: c(n, h))
E = (w/2)*(A*B + B*A)
I = N - 2  # columns that do not feel the truncation
for n in range(I):
    for m in range(N):
        assert sp.simplify(E[m, n] - (lam*w*(n+h) if m == n else 0)) == 0
assert (E*A - A*E + lam*w*A)[:, :I].expand() == sp.zeros(N, I)   # amplitude equation
C = A*B - B*A                                                    # [x,p] = i C
for n in range(I):
    assert sp.simplify(C[n, n] - (2*lam*h if n % 2 == 0 else 2*lam*(1-h))) == 0
assert [C.subs(h, sp.Rational(1, 2))[n, n] for n in range(I)] == [1]*I
assert C[0, 0].subs(h, sp.Rational(1, 4)) != C[1, 1].subs(h, sp.Rational(1, 4))
# all norms positive for h > 0; one negative norm for h = -1/4 (indefinite form)
assert all(c(n, sp.Rational(1, 4)) > 0 for n in range(1, N))
assert c(1, sp.Rational(-1, 4)) < 0

# negative control: a wrong sequence breaks the equation of motion
A2, B2 = chain(lambda n: n*n)
E2 = (w/2)*(A2*B2 + B2*A2)
assert (E2*A2 - A2*E2 + w*A2)[:, :I] != sp.zeros(N, I)

# No EGN: weighted shift with weight n. G = w*number keeps AEQ, energy has unequal steps.
W = sp.zeros(N)
for n in range(1, N):
    W[n-1, n] = n
G = w*sp.diag(*range(N))
assert (G*W - W*G + w*W) == sp.zeros(N)
Ew = (w/2)*(W*W.T + W.T*W)
lv = [Ew[n, n] for n in range(I)]
assert all(sp.simplify(lv[n] - w*(n**2 + (n+1)**2)/2) == 0 for n in range(I))
assert lv[1]-lv[0] != lv[2]-lv[1]
assert (G*Ew - Ew*G) == sp.zeros(N)


# No AEQ: spin j = 2 with x = Jx, p = Jy (omega = 1).
def spin(j):
    d = 2*j + 1
    ms = [j - k for k in range(d)]
    Jp = sp.zeros(d)
    for k in range(1, d):
        m = ms[k]
        Jp[k-1, k] = sp.sqrt(j*(j+1) - m*(m+1))
    Jm = Jp.T
    return (Jp+Jm)/2, (Jp-Jm)/(2*sp.I), sp.diag(*ms)


X, P, Z = spin(2)
H = ((X*X + P*P)/2).expand()
assert H == sp.diag(1, sp.Rational(5, 2), 3, sp.Rational(5, 2), 1)
assert (sp.I*(H*X - X*H) - P).expand() != sp.zeros(5)   # x-dot != p


def commutant_dim(ops):
    d = ops[0].shape[0]
    s = sp.symbols('s0:%d' % (d*d))
    S = sp.Matrix(d, d, s)
    eqs = []
    for O in ops:
        eqs += list((S*O - O*S).expand())
    M, _ = sp.linear_eq_to_matrix(eqs, s)
    return d*d - M.rank()


assert commutant_dim([X, P]) == 1

# No OEN: rungs of size 1, 2, 1. AEQ, EGN, IRR hold.
a = sp.zeros(4)
a[0, 1] = 1              # rung 1 -> rung 0
a[1, 3] = 1
a[2, 3] = 1              # rung 2 -> rung 1
Nn = sp.diag(0, 1, 1, 2)
assert Nn*a - a*Nn == -a
assert commutant_dim([a, a.T]) == 1
assert commutant_dim([sp.diag(a, a), sp.diag(a.T, a.T)]) == 4  # control: reducible

# No IRR: h = 1/2 plus h = 1/4; union of levels has unequal steps.
levels = sorted([n + sp.Rational(1, 2) for n in range(4)] + [n + sp.Rational(1, 4) for n in range(4)])
assert set(levels[i+1]-levels[i] for i in range(7)) == {sp.Rational(1, 4), sp.Rational(3, 4)}
# the constant in the energy form moves the zero and keeps the equations (NOO choice)
cE = w*h
E0m = E - cE*sp.eye(N)
assert sp.simplify(E0m[0, 0]) == 0
assert (E0m*A - A*E0m + w*A)[:, :I].expand() == sp.zeros(N, I)

# commuting amplitude, no other variable: dimension one, and then U a U* = a
z, th = sp.symbols('z theta')
assert sp.simplify(sp.exp(sp.I*th)*z*sp.exp(-sp.I*th) - z) == 0

# Koopman-von Neumann: amplitude equation holds, energy is a zero mode of G
xs, ps = sp.symbols('x p', real=True)
Gk = lambda f: -sp.I*(ps*sp.diff(f, xs) - w**2*xs*sp.diff(f, ps))
ak = (w*xs + sp.I*ps)/sp.sqrt(2*w)
fn = sp.Function('f')(xs, ps)
assert sp.expand(Gk(ak*fn) - ak*Gk(fn) + w*ak*fn) == 0
assert sp.expand(Gk((ps**2 + w**2*xs**2)/2)) == 0
print('F01 ok')
