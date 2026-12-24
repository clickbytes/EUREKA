"""F02: field equation, angular integrals and the factor 1/5."""
import sympy as sp
from common import avg, traceless, symmetric, norm2, amplitude
eta = sp.diag(-1, 1, 1, 1)
k = sp.Matrix(sp.symbols("k0:4"))          # k_mu
ku = eta*k
k2 = (k.T*ku)[0]
h = symmetric("h", 4)
def eom(h):
    """Fierz-Pauli Euler-Lagrange operator in momentum space (indices down)."""
    tr = sum(eta[a, a]*h[a, a] for a in range(4))
    v = h*ku                                 # k^l h_{l m}
    kk = (ku.T*v)[0]
    return sp.expand(k2*h - k*v.T - v*k.T + k*k.T*tr + eta*(kk - k2*tr))
E = eom(h)
# identically conserved, and gauge invariant
assert sp.expand(E.T*ku) == sp.zeros(4, 1)
xi = sp.Matrix(sp.symbols("xi0:4"))
assert eom(k*xi.T + xi*k.T) == sp.zeros(4)
# de Donder gauge: k^m (h - eta tr/2) = 0  ->  E = k^2 (h - eta tr/2)
tr = sum(eta[a, a]*h[a, a] for a in range(4))
hbar = h - eta*tr/2
cons = list(hbar*ku)
sol = sp.solve(cons, [h[0, 0], h[0, 1], h[0, 2], h[0, 3]], dict=True)[0]
assert sp.simplify((E - k2*hbar).subs(sol)) == sp.zeros(4)

# sphere
n = sp.symbols("n1:4", real=True)
A = traceless("a")
s = sp.Symbol("s", real=True)
S = A + sp.eye(3)*s/3
N = amplitude(S, n, sp.Rational(1, 2))
assert sp.simplify(avg(N, n) - sp.Rational(2, 5)*norm2(A)) == 0      # trace drops out
nv = sp.Matrix(n)
Pm = sp.eye(3) - nv*nv.T
TT = Pm*A*Pm - Pm*(Pm*A).trace()/2
assert sp.simplify(avg(norm2(TT), n) - sp.Rational(2, 5)*norm2(A)) == 0
# P = (G/2 pi c^5) * 4 pi <N(dT)> with S = Qddot/2
coeff = sp.Rational(1, 2)*4*sp.Rational(2, 5)*sp.Rational(1, 4)
assert coeff == sp.Rational(1, 5)
# negative control: forgetting that int T_ij = Qddot/2 gives 4/5
assert sp.Rational(1, 2)*4*sp.Rational(2, 5) == sp.Rational(4, 5)
# plane-wave integral used for Im of the retarded Green function
kr, u = sp.symbols("kr u", positive=True)
assert sp.simplify(sp.expand_complex(2*sp.pi*sp.integrate(sp.exp(sp.I*kr*u), (u, -1, 1)))
                   - 4*sp.pi*sp.sin(kr)/kr) == 0
# flux route: c^3/(32 pi G) * (4G/c^4)^2 = G/(2 pi c^5)
G, c = sp.symbols("G c", positive=True)
assert sp.simplify(c**3/(32*sp.pi*G)*(4*G/c**4)**2 - G/(2*sp.pi*c**5)) == 0
# work route: (4 G w/c^4)(w/(4 pi c)) / (2 w^2) = G/(2 pi c^5)
w = sp.symbols("w", positive=True)
assert sp.simplify((4*G*w/c**4)*(w/c/(4*sp.pi))/(2*w**2) - G/(2*sp.pi*c**5)) == 0
print("PASS F02")
