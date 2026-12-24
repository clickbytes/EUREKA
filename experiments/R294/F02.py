"""R294/F02: tree-level forward Compton amplitude on a spin-1/2 particle with a Pauli term (exact)."""
import sympy as sp

m, w, k = sp.symbols("m omega kappa", real=True)
I = sp.I
s = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
Z = sp.zeros(2)
def block(a, b, c, d):
    return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
g = [block(sp.eye(2), Z, Z, -sp.eye(2))] + [block(Z, x, -x, Z) for x in s]
eta = sp.diag(1, -1, -1, -1)
def slash(v):  # v contravariant
    return sum((eta[i, i]*v[i]*g[i] for i in range(4)), sp.zeros(4))
def vertex(eps, mom):  # eps.Gamma, mom = incoming photon momentum
    a, b = slash(eps), slash(mom)
    sig = I*(a*b - b*a)/2          # sigma^{mu nu} eps_mu mom_nu
    return a + I*k*sig/(2*m)
p = [m, 0, 0, 0]
kk = [w, 0, 0, w]
def amp(e_in, e_out):  # 2x2 spin matrix, u^dagger u = 2m
    ec = [sp.conjugate(x) for x in e_out]
    vin = vertex(e_in, kk)
    vout = vertex(ec, [-x for x in kk])
    tot = sp.zeros(4)
    for sign, first, second in ((1, vin, vout), (-1, vout, vin)):
        P = [p[i] + sign*kk[i] for i in range(4)]
        den = sp.expand(P[0]**2 - P[3]**2 - m**2)   # = +-2 m omega
        tot += second*(slash(P) + m*sp.eye(4))*first/den
    U = sp.Matrix([[1, 0], [0, 1], [0, 0], [0, 0]])*sp.sqrt(2*m)
    return (U.T*g[0]*tot*U).applyfunc(sp.factor)

ex, ey = [0, 1, 0, 0], [0, 0, 1, 0]
for e_in in (ex, ey):
    for e_out in (ex, ey):
        T = amp(e_in, e_out)
        a, b = sp.Matrix(e_in[1:]), sp.Matrix(e_out[1:])
        cross = b.cross(a)
        sc = sum((cross[i]*s[i] for i in range(3)), Z)
        # leading terms: charge part independent of kappa, spin part ~ kappa^2 omega
        series = T.applyfunc(lambda x: sp.series(x, w, 0, 2).removeO())
        want = 2*b.dot(a)*sp.eye(2) + I*k**2*w/m*sc
        assert sp.simplify(series - want) == sp.zeros(2), (e_in, e_out, series)
T = amp(ex, ey)
d1 = sp.diff(T, w).subs(w, 0)
assert d1.subs({k: 0, m: 1}) == sp.zeros(2)                    # minimal Dirac
assert d1.subs({k: 1, m: 1}) != d1.subs({k: 2, m: 1})          # negative control: moment matters
print("PASS F02")
