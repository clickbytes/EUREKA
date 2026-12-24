"""R291/F02 exact checks: the models that separate the two routes."""
from sympy import Matrix, sqrt, Rational, symbols, zeros, eye, simplify, Abs
from sympy.physics.quantum import TensorProduct as T

v = lambda *x: Matrix(x)
e0, e1 = v(1, 0), v(0, 1)
p, m = v(1, 1)/sqrt(2), v(1, -1)/sqrt(2)
proj = lambda s: s*s.H

# model A: p=4 signals
def bob0(power, alice):
    psi = (T(e0, e0)+T(e0, e1)+T(e1, e0))/sqrt(3)
    w = [abs((T(a, b).H*psi)[0])**power for a in alice for b in (e0, e1)]
    return simplify((w[0]+w[2])/sum(w))
assert bob0(4, (e0, e1)) == Rational(2, 3) and bob0(4, (p, m)) == Rational(8, 9)
assert bob0(2, (e0, e1)) == bob0(2, (p, m)) == Rational(2, 3)

# model B: rho -> rho x rho does not signal, and is not affine
def avg(f, states): return (f(proj(states[0])) + f(proj(states[1])))/2
rho_copy = lambda r: T(r, r)
full = lambda s: s
half = eye(2)/2
assert simplify(rho_copy((proj(e0)+proj(e1))/2) - rho_copy((proj(p)+proj(m))/2)) == zeros(4)
assert simplify(avg(rho_copy, (e0, e1)) - avg(rho_copy, (p, m))) != zeros(4)   # CDV fails
for s in (e0, p):
    assert simplify(rho_copy(proj(s)) - proj(T(s, s))) == zeros(4)

# model D: fold
def bloch(s):
    r = proj(s)
    return (simplify(2*r[0, 1].as_real_imag()[0]), simplify(-2*r[0, 1].as_real_imag()[1]), simplify(r[0, 0]-r[1, 1]))
fold = lambda n: (n[0], n[1], Abs(n[2]))
assert [fold(bloch(s)) for s in (e0, e1)] == [(0, 0, 1)]*2
assert [fold(bloch(s)) for s in (p, m)] == [(1, 0, 0), (-1, 0, 0)]
mean = lambda ss: tuple((fold(bloch(ss[0]))[i]+fold(bloch(ss[1]))[i])/2 for i in range(3))
assert mean((e0, e1)) == (0, 0, 1) and mean((p, m)) == (0, 0, 0)
z1, z2 = symbols('z1 z2', real=True)
gain = Abs(z1)*Abs(z2) - z1*z2
assert all(gain.subs({z1: s*Rational(2, 3), z2: t*Rational(1, 5)}) >= 0 for s in (1, -1) for t in (1, -1))

# filter: linear, raises distinguishability
M = Matrix([[1, 0], [0, 2]])
a, b = v(2, 1)/sqrt(5), v(2, -1)/sqrt(5)
n = lambda s: s/sqrt((s.H*s)[0])
assert (a.H*b)[0] == Rational(3, 5) and simplify((n(M*a).H*n(M*b))[0]) == 0
# negative control: a unitary keeps the overlap
H = Matrix([[1, 1], [1, -1]])/sqrt(2)
assert simplify(((H*a).H*(H*b))[0]) == Rational(3, 5)

# trace norm of a difference of pure states
for x, y in ((e0, p), (a, b)):
    ev = (proj(x)-proj(y)).eigenvals()
    assert simplify(sum(abs(k)*mult for k, mult in ev.items()) - 2*sqrt(1-abs((x.H*y)[0])**2)) == 0
print("F02 PASS")
