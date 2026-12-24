"""F04: scalar, massive, extra dimensions, unequal charges, incoming waves."""
import sympy as sp
from common import avg, traceless, norm2, amplitude
n = sp.symbols("n1:4", real=True)
A = traceless("a")
s = sp.Symbol("s", real=True)
S = A + sp.eye(3)*s/3
nv = sp.Matrix(n)
trT = sp.expand(S.trace() - (nv.T*S*nv)[0])
tr2 = avg(trT**2, n)
assert sp.simplify(tr2 - sp.Rational(2, 15)*norm2(A) - sp.Rational(4, 9)*s**2) == 0
# Nordstrom: P = (G/c^5) <|dT|^2>_sphere ; A = Qddot/2, s = Iddot_kk/2
assert sp.Rational(2, 15)/4 == sp.Rational(1, 30) and sp.Rational(4, 9)/4 == sp.Rational(1, 9)
assert sp.Rational(1, 30)/sp.Rational(1, 5) == sp.Rational(1, 6)
# scalar dipole: <(n.d)^2> * 4 pi / (4 pi) = 1/3
d = sp.symbols("d1:4")
assert sp.simplify(avg(sum(a*b for a, b in zip(n, d))**2, n) - sum(x*x for x in d)/3) == 0
# massive spin 2 (alpha = 1/3), beta -> 1
m1 = avg(amplitude(S, n, sp.Rational(1, 3)), n)
assert sp.simplify(m1 - sp.Rational(19, 45)*norm2(A) - sp.Rational(2, 27)*s**2) == 0
assert sp.Rational(19, 45)/sp.Rational(2, 5) == sp.Rational(19, 18)
assert sp.Rational(3, 4)*sp.Rational(19, 18) == sp.Rational(19, 24)
# comparison with Poddar et al: (19/18)|S|^2 - (1/6)|tr S|^2 in units of 2/5
assert sp.simplify(m1/sp.Rational(2, 5) - (sp.Rational(19, 18)*norm2(S) - s**2/6)) == 0
# trace-only source at any beta: monopole radiation
b = sp.Symbol("beta", positive=True)
mono = avg(amplitude(sp.eye(3)*s/3, n, sp.Rational(1, 3), b), n)
assert sp.simplify(mono - 2*b**4*s**2/27) == 0
assert sp.simplify(avg(amplitude(sp.eye(3)*s/3, n, sp.Rational(1, 2)), n)) == 0   # control
# static force normalisation: (1-alpha)*lam = 1/2
assert (1 - sp.Rational(1, 3))*sp.Rational(3, 4) == sp.Rational(1, 2)
# D dimensions: TT fraction
for D in (2, 3, 4, 5):
    nn = sp.symbols(f"m1:{D+1}", real=True)
    B = traceless("b", D)
    val = avg(amplitude(B, nn, sp.Rational(1, D-1)), nn)
    want = sp.Rational((D-2)*(D+1), (D-1)*(D+2))
    assert sp.simplify(val - want*norm2(B)) == 0
    # dimensions: G_D I^2 w^(D+3) / c^(D+2) is a power
    G = sp.Matrix([D, -1, -2]); I = sp.Matrix([2, 1, 0]); w = sp.Matrix([0, 0, -1]); c = sp.Matrix([1, 0, -1])
    assert G + 2*I + (D+3)*w - (D+2)*c == sp.Matrix([2, 1, -3])
# half retarded plus half advanced: Im of the kernel cancels
x = sp.Symbol("x", positive=True)
ret, adv = sp.exp(sp.I*x)/x, sp.exp(-sp.I*x)/x
assert sp.simplify(sp.expand_complex((ret + adv)/2).as_real_imag()[1]) == 0
assert sp.simplify(sp.expand_complex(adv).as_real_imag()[1] + sp.expand_complex(ret).as_real_imag()[1]) == 0
# scalar beside the tensor, equal charges
al = sp.Symbol("al", positive=True)
ratio = (1 + al**2/6)/(1 + al**2)
assert sp.simplify(ratio - 1) != 0 and ratio.subs(al, 0) == 1
# R + a R^2: extra scalar with one third of the tensor strength, beta -> 1
third = sp.Rational(1, 3)
assert sp.Rational(1, 5) + third*sp.Rational(1, 30) == sp.Rational(19, 90)
assert sp.Rational(19, 90)/sp.Rational(1, 5) == sp.Rational(19, 18) != 1
assert third*sp.Rational(1, 9) == sp.Rational(1, 27)
# G inside the range is 4/3 of G far beyond it
assert sp.Rational(19, 18)/sp.Rational(4, 3) == sp.Rational(19, 24)
# repulsive sign: h scales as 1/kappa, so the work on the source changes sign with kappa
kap = sp.Symbol("kappa")
assert (1/kap).subs(kap, -1) == -(1/kap).subs(kap, 1)
print("PASS F04")
