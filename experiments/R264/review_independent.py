"""Independent exact checks for the R264 review. No author code is imported."""
import sympy as sp

R, I_ = sp.Rational, sp.I
X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -I_], [I_, 0]])
Z = sp.diag(1, -1); E = sp.eye(2); O = sp.zeros(2)
x, y = sp.symbols('x y', real=True)

# F01: |x psi + c psi'|^2 integrates to <x^2> - c + c^2 <k^2>; test on a non-Gaussian
psi = (1 + x) * sp.exp(-x**2 / 2)
ig = lambda f: sp.integrate(sp.expand(f), (x, -sp.oo, sp.oo))
n = ig(psi**2)
mx = ig(x * psi**2) / n
vx = ig((x - mx)**2 * psi**2) / n
vk = ig(sp.diff(psi, x)**2) / n            # real psi: <k> = 0
assert sp.simplify(vx * vk - R(1, 4)) > 0

# F02: entropy bound, derivative proof of h(t) >= (1-t^2) ln 2 by series coefficients
t = sp.symbols('t', real=True)
h = -(1+t)/2*sp.log((1+t)/2) - (1-t)/2*sp.log((1-t)/2)
ser = sp.series(h, t, 0, 9).removeO()
assert sp.expand(sp.expand_log(ser - sp.log(2), force=True)
                 + sum(t**(2*k)/R(2*k*(2*k-1)) for k in range(1, 5))) == 0
# angle: boundary term with a chirped state that is nonzero at the cut
th = sp.symbols('th', real=True)
ps = (2 + sp.exp(I_*th)*I_) / sp.sqrt(10*sp.pi)
it = lambda f: sp.simplify(sp.integrate(sp.expand(f), (th, 0, 2*sp.pi)))
c = sp.conjugate(ps)
a = it(th*c*ps); l = it(c*(-I_)*sp.diff(ps, th))
cross = it((th-a)*c*(-I_*sp.diff(ps, th) - l*ps))
assert sp.simplify(sp.im(cross) - (1 - 2*sp.pi*sp.simplify((c*ps).subs(th, 0)))/2) == 0

# F03: Ozawa identity for a meter with a non-real unitary
kron = lambda p, q: sp.Matrix(sp.kronecker_product(p, q))
c3, s3 = R(3, 5), R(4, 5)
U = kron(E, E)*c3 + kron(X, Y)*(I_*s3)
assert sp.expand(U.H*U) == sp.eye(4)
Mo = U.H*kron(E, Z)*U; Bo = U.H*kron(Y, E)*U
N = Mo - kron(X, E); D = Bo - kron(Y, E)
com = lambda p, q: p*q - q*p
assert sp.expand(com(kron(X, E), kron(Y, E))
                 + com(N, D) + com(N, kron(Y, E)) + com(kron(X, E), D)) == sp.zeros(4)

# F03: worst-case bound. Attaining POVM, and the hidden premise "outcomes are +-1"
r = 1/sp.sqrt(2)
P = {(i, j): (E + (i*X + j*Z)*r)/4 for i in (1, -1) for j in (1, -1)}
assert sum(P.values(), O) == E
assert all(sp.simplify(M.trace()) == R(1, 2) and sp.simplify(M.det()) == 0 for M in P.values())
C = sum((i*M for (i, j), M in P.items()), O); Dm = sum((j*M for (i, j), M in P.items()), O)
assert sp.simplify(C - X*r) == O and sp.simplify(Dm - Z*r) == O
# same joint measurement, outcomes relabelled +-sqrt2: both mean errors vanish
assert sp.simplify(sp.sqrt(2)*C - X) == O and sp.simplify(sp.sqrt(2)*Dm - Z) == O
# symmetry step: T(c,d) = (Rd, Rc) preserves the objective
cv = sp.Matrix(sp.symbols('c0:3', real=True)); dv = sp.Matrix(sp.symbols('d0:3', real=True))
Rm = sp.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
ex, ez = sp.Matrix([1, 0, 0]), sp.Matrix([0, 0, 1])
sq = lambda v: sp.expand(v.dot(v))
assert sq(Rm*dv - ex) == sq(dv - ez) and sq(Rm*cv - ez) == sq(cv - ex)

# F02/F04 indefinite-metric countermodel: a unit state with NEGATIVE variance
eta = sp.diag(1, 1, -1); e1 = sp.Matrix([1, 0, 0]); f = sp.Matrix([0, 1, 1])
A = f*e1.T*eta + e1*f.H*eta
w = sp.Matrix([1, R(1, 2), -R(1, 2)])
ip = lambda p, q: sp.expand((p.H*eta*q)[0])
assert ip(w, w) == 1
m = ip(w, A*w); var = ip(A*w - m*w, A*w - m*w)
assert var == -3
assert A**3 == sp.zeros(3) and A**2 != sp.zeros(3)     # not diagonalisable

# F04: Lorentzian/Gaussian facts and the short-time obstruction
g = sp.symbols('g', positive=True)
assert sp.N(2*sp.sqrt(2*sp.log(2))) > R(235, 100)
assert sp.series(sp.exp(-t) - sp.cos(t)**2, t, 0, 2).removeO() == -t

# F05: neutron product is below 1 only on part of the circle
prod = lambda phi: 2*sp.sin(phi/2)*sp.sqrt(2)*abs(sp.cos(phi))
assert prod(sp.pi) == 2*sp.sqrt(2) and prod(sp.pi) > 1
# F05 note: at phi = pi/2 the mean disturbance vanishes identically
obs = Y
pr = [(E + k*obs)/2 for k in (1, -1)]
Dbar = sum((p*Y*p for p in pr), O) - Y
assert Dbar == O
# F05: covariance of a mixture keeps det >= 1/4 (sample with offset means)
S1 = sp.Matrix([[1, 0], [0, R(1, 4)]]); S2 = sp.Matrix([[R(1, 4), 0], [0, 1]])
d = sp.Matrix([1, 2])
mix = (S1 + S2)/2 + d*d.T/4
assert mix.det() >= R(1, 4)

# Second round: positivity under a complete probability rule
eta2 = sp.diag(1, -1); unit = sp.Matrix([R(5, 4), R(3, 4)])
nrm2 = lambda v, M: sp.expand((v.H*eta2*M*v)[0])
assert nrm2(unit, E) == 1
# a state-dependent projective rule: the weights sum to 1 but one is negative
w1, w2 = nrm2(unit, sp.diag(1, 0)), nrm2(unit, sp.diag(0, 1))
assert w1 + w2 == 1 and w2 == -R(9, 16)
# the trivial rule E_a = mu_a 1 is nonnegative on unit states, and A is then a multiple of 1
assert nrm2(unit, E/3) == R(1, 3) and nrm2(unit, 2*E/3) == R(2, 3)

print("PASS R264 review")
