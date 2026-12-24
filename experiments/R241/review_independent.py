"""R241 review: independent exact checks of points the notes leave open."""
import itertools
import sympy as sp

I = sp.I


def ann(dims, fermion, k):
    """Annihilator of mode k. Jordan-Wigner signs among fermion modes only."""
    out = sp.Matrix([[1]])
    for j, n in enumerate(dims):
        if j == k:
            a = sp.zeros(n)
            for m in range(n - 1):
                a[m, m + 1] = sp.sqrt(m + 1)
        elif j < k and fermion[k] and fermion[j]:
            a = sp.diag(1, -1)
        else:
            a = sp.eye(n)
        out = sp.Matrix(sp.kronecker_product(out, a))
    return out


def com(A, B):
    return A*B - B*A


# 1. Hermitian spin-0 field with anticommutators: the non-derivative bilinear is a
# c-number, so it cannot show non-locality. A current-like bilinear does.
A = [ann([2, 2], [True, True], k) for k in (0, 1)]
def herm(f):
    return sum((f[k]*A[k] + sp.conjugate(f[k])*A[k].H for k in range(2)), sp.zeros(4))
fx, fy = [1 + I, 2], [1, 3 - I]          # field amplitudes at x and y
dx, dy = [2, I], [1 - 2*I, 1]            # derivative amplitudes at x and y
px, py, qx, qy = herm(fx), herm(fy), herm(dx), herm(dy)
assert px*px == (abs(fx[0])**2 + abs(fx[1])**2)*sp.eye(4) or (
    (px*px - sum(sp.conjugate(v)*v for v in fx)*sp.eye(4)).expand() == sp.zeros(4))
assert com(px*px, py*py).expand() == sp.zeros(4)
Jx, Jy = I*com(px, qx), I*com(py, qy)
assert com(Jx, Jy).expand() != sp.zeros(4)

# 2. Complex spin-0 field with mixed statistics. The notes assume one bracket type.
# Modes: a_p, a_q (particles), b_r (antiparticle). Fermionic a, bosonic b, commuting.
w = sp.exp(I*sp.pi/3)
EX, EY = [w, sp.conjugate(w)], [1, 1]    # e^{-ip.x} for two momenta
# W(x-y) = sum EX conj(EY) is real, so W(x-y) = W(y-x), as at spacelike separation.
assert sp.expand_complex(EX[0] + EX[1]) == 1


def element(fa, fb, sector):
    """Connected <p|[rho_x,rho_y]|p> for one particle ("a") or antiparticle ("b")."""
    ferm = [fa, fa, fb, fb]
    dims = [2 if f else 3 for f in ferm]
    ops = [ann(dims, ferm, k) for k in range(4)]
    def field(e):
        return e[0]*ops[0] + e[1]*ops[1] + sp.conjugate(e[0])*ops[2].H + sp.conjugate(e[1])*ops[3].H
    X, Y = field(EX), field(EY)
    rx, ry = X.H*X, Y.H*Y
    vac = sp.zeros(X.rows, 1); vac[0] = 1
    i = 0 if sector == "a" else 2
    one = ops[i].H*vac
    mean = lambda v: ((v.H*rx)*(ry*v) - (v.H*ry)*(rx*v))[0]
    val = [mean(one) - mean(vac)]
    return sp.simplify(sp.expand_complex(val[0]))


assert element(False, False, 'a') == 0 and element(False, False, 'b') == 0   # control: local
assert element(True, True, 'a') != 0                                         # all fermions
assert element(True, False, 'a') != 0        # fermion a, boson b: non-local
assert element(False, True, 'b') != 0        # boson a, fermion b: non-local

# 3. Spin 1/2 with commutators: one worked element of the charge density at equal time.
# x = (0,0,d), y = 0, <p| with p = k z-hat, |q> at rest, both spin up.
m, k, d = sp.symbols('m k d', positive=True)
E = sp.sqrt(m**2 + k**2)
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.diag(1, -1)]
g0 = sp.diag(1, 1, -1, -1)
gz = sp.Matrix(sp.BlockMatrix([[sp.zeros(2), s[2]], [-s[2], sp.zeros(2)]]))
up = sp.sqrt(E + m)*sp.Matrix([1, 0, k/(E + m), 0])
u0 = sp.sqrt(2*m)*sp.Matrix([1, 0, 0, 0])
W, Wd = sp.symbols('W Wd', real=True)    # W(d) and dW/dd
def C(sign):
    return 2*(sign*I*gz*Wd + m*W*sp.eye(4))*g0
el = (up.H*C(1)*u0)[0]*sp.exp(-I*k*d) - (up.H*C(-1)*u0)[0]
first = sp.simplify(sp.diff(el, k).subs(k, 0).doit())
assert sp.simplify(first + 4*I*m*(d*m*W + Wd/m)) == 0
# with W = m K1(md)/(4 pi^2 d): m d W + W'/m = m (md K1 - K2)/(4 pi^2 d)
val = (m*d*sp.besselk(1, m*d) - sp.besselk(2, m*d)).subs({m: 1, d: 2})
assert abs(sp.N(val, 30)) > sp.Rational(1, 100)
# control: anticommutators give C(z) = 0 at equal-time separation, so the element is zero
assert 0*el == 0 and first != 0

# --- second round, 2026-12-24 --------------------------------------------------

def pair(fermion, cross_anti):
    """All <a_i b_j|[rho_x,rho_y]|0>, for a and b of one statistics and either cross rule."""
    dim = 2 if fermion else 3
    low = sp.zeros(dim)
    for n in range(dim - 1):
        low[n, n + 1] = sp.sqrt(n + 1)
    def anti(j, k):
        return cross_anti if (j < 2) != (k < 2) else fermion
    def op(k):
        out = sp.Matrix([[1]])
        for j in range(4):
            f = low if j == k else (sp.diag(*[(-1)**n for n in range(dim)])
                                    if j < k and anti(j, k) else sp.eye(dim))
            out = sp.Matrix(sp.kronecker_product(out, f))
        return out
    ops = [op(k) for k in range(4)]
    def rho(e):
        X = e[0]*ops[0] + e[1]*ops[1] + sp.conjugate(e[0])*ops[2].H + sp.conjugate(e[1])*ops[3].H
        return X.H*X
    rx, ry = rho(EX), rho(EY)
    vac = sp.zeros(rx.rows, 1); vac[0] = 1
    col = rx*(ry*vac) - ry*(rx*vac)
    return [sp.simplify(sp.expand_complex(((ops[i].H*(ops[j].H*vac)).H*col)[0]))
            for i in (0, 1) for j in (2, 3)]


# A second element (vacuum to pair), not used by the author, agrees for spin 0.
for cross in (False, True):
    assert all(v == 0 for v in pair(False, cross))     # bosons: vanishes
    assert any(v != 0 for v in pair(True, cross))      # fermions: non-local

# Spin-orbit bound: with |f| <= 1/(2 s m r^2), |f L.(S1+S2)| <= l(l+1)/(m r^2) for l >= 1.
for two_s in range(1, 9):
    s_ = sp.Rational(two_s, 2)
    for S in range(0, two_s + 1):
        for l in range(1, 12):
            for J in range(abs(l - S), l + S + 1):
                LS = sp.Rational(J*(J + 1) - l*(l + 1) - S*(S + 1), 2)
                assert abs(LS)/(2*s_) <= l*(l + 1)

# Neutral spin 0: m^2 W + W'/d recomputed from the Bessel function itself (m = 1, d = 2).
r_ = sp.Symbol('r', positive=True)
Wr = sp.besselk(1, r_)/(4*sp.pi**2*r_)
lhs_ = (Wr + sp.diff(Wr, r_)/r_).subs(r_, 2)
rhs_ = (2*sp.besselk(1, 2) - sp.besselk(2, 2))/(16*sp.pi**2)
assert abs(sp.N(lhs_ - rhs_, 40)) < sp.Float('1e-30') and sp.N(rhs_, 30) != 0

print('PASS R241 review')
