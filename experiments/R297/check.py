"""R297 exact checks: identities and witnesses only, not the general theorems."""
import sympy as sp

z, x, y, mu, a, b, g, m, eta, Om, al, k, kap, s = sp.symbols('z x y mu a b g m eta Omega alpha k kappa s')

# tower self-energy: integral of 1/(mu-z) equals the log, at z=-1, a=1, b=3
assert sp.simplify(sp.integrate(1/(mu+1), (mu, 1, 3)) - sp.log(sp.Rational(4, 2))) == 0
# sign of Im 1/(mu-z), so Im K = -y (1 + positive integral)
X, Y = sp.symbols('X Y', real=True)
M = sp.symbols('M', real=True)
assert sp.simplify(sp.im(sp.expand_complex(1/(M - X - sp.I*Y))) - Y/((M-X)**2 + Y**2)) == 0
# derivative of K on the negative axis is negative
K = m**2 - z - g**2/(b-a)*sp.log((b-z)/(a-z))
assert sp.simplify(sp.diff(K, z) - (-1 - g**2/((a-z)*(b-z)))) == 0
# witness stable: m=1, g=1, a=1, b=2 gives K(0)=1-ln2>0
assert float(K.subs({z: 0, m: 1, g: 1, a: 1, b: 2})) > 0
# one hidden field: fourth order local equation
phi, chi, G = sp.symbols('phi chi G')
Ms = sp.symbols('Ms')
sol = sp.solve([(m**2-z)*phi + g*chi - G, (Ms-z)*chi + g*phi], [phi, chi], dict=True)[0]
assert sp.simplify(((m**2-z)*(Ms-z) - g**2)*sol[phi] - (Ms-z)*G) == 0
# Riesz power: spectral integral at z=-1, alpha=1/3
al0 = sp.Rational(1, 3)
val = sp.Integral(mu**(-al0)/(mu+1), (mu, 0, sp.oo)).evalf(20)
assert abs(val*sp.sin(sp.pi*al0).evalf(20)/sp.pi.evalf(20) - 1) < 1e-8
# Gaussian form factor: each sign grows on one ray of the forward tube
assert sp.limit(sp.exp(-(sp.I*eta)**2), eta, sp.oo) == sp.oo          # e^{-z} grows at z=-eta^2
assert sp.re(sp.expand((Om + sp.I/100)**2)).subs(Om, 10) > 0          # e^{+z} grows there
# ghost witness K = sqrt z sin sqrt z: K'(n^2 pi^2) = (-1)^n/2
w = sp.sqrt(z)*sp.sin(sp.sqrt(z))
for n in range(1, 6):
    assert sp.simplify(sp.diff(w, z).subs(z, (n*sp.pi)**2) - sp.Rational((-1)**n, 2)) == 0
assert sp.limit(w/z, z, 0) == 1
# route B, illustration only (true by construction): symmetric and causal => diagonal
N = 5
H = sp.Matrix(N, N, lambda i, j: sp.Symbol(f'h{min(i,j)}{max(i,j)}'))
eqs = [H[i, j] for i in range(N) for j in range(N) if j > i]
assert H.subs({e: 0 for e in eqs}).is_diagonal()
# the retarded kernel is causal and nonlocal; its action gives an advanced part
R = sp.Matrix(N, N, lambda i, j: 1 if j <= i else 0)
assert not ((R + R.T)/2).is_lower
# 1D finite-range witness: H^2 = k^2 + kappa^2, not polynomial
s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]]); s3 = sp.diag(1, -1)
h = k*s1 + kap*(sp.cos(a*k)*s2 + sp.sin(a*k)*s3)
assert sp.simplify(h*h - (k**2 + kap**2)*sp.eye(2)) == sp.zeros(2)
assert not h[0, 0].is_polynomial(k)
# square root: not entire, so no sharp cone
assert not sp.sqrt(k**2 + kap**2).is_polynomial(k)
assert sp.diff(sp.sqrt(k**2 + 1), k).subs(k, sp.I*(1 - sp.Rational(1, 10**8))).evalf().__abs__() > 1000
# finite data: even rational R(omega) is a ratio in z = omega^2 - k^2
om = sp.symbols('omega')
Rw = (om**2 + 1)/(om**4 + 2)
assert sp.simplify(Rw.subs(om, sp.sqrt(z + k**2)).as_numer_denom()[1].is_polynomial(z))
# negative control: without symmetry, causality does not force a local (diagonal) kernel
assert not R.is_diagonal()
# negative control: K(0)<0 gives a zero at z<0 (growth)
bad = K.subs({m: sp.Rational(1, 2), g: 1, a: 1, b: 2})
assert bad.subs(z, 0).evalf() < 0 and bad.subs(z, -100).evalf() > 0
# FR22 converse: U = cos(wt) - i t sinc(wt) H is even in w, so a function of w^2 = k^2 + kappa^2
w_, t_ = sp.symbols('w t')
for f in (sp.cos(w_*t_), sp.sin(w_*t_)/w_):
    assert sp.simplify(f.subs(w_, -w_) - f) == 0
# a local higher-derivative K = z(1+cz) also makes alpha run between two spacelike points
c_, Q = sp.symbols('c Q', positive=True)
run = (z/(z*(1 + c_*z))).subs(z, -Q)
assert sp.simplify(run.subs(Q, sp.Rational(607, 100)) - run.subs(Q, sp.Rational(181, 100))) != 0
print("PASS R297")
