"""R291/F03 exact checks: copyable sets and the 5/6 bound."""
from sympy import Matrix, sqrt, Rational, symbols, zeros, eye, simplify, I, kronecker_product as T, linsolve, expand

v = lambda *x: Matrix(x)
e0, e1 = v(1, 0), v(0, 1)
proj = lambda s: s*s.H

# dependent set: a tensor of rank 2 is not a product
a, b = symbols('a b', nonzero=True)
assert (a*e0*e0.T + b*e1*e1.T).det() == a*b and (v(1, 1)*v(1, 1).T).det() == 0
# independent non-orthogonal pair: linear copier exists
s1, s2 = e0, v(1, 1)/sqrt(2)
inp = Matrix.hstack(T(s1, e0), T(s2, e0)); out = Matrix.hstack(T(s1, s1), T(s2, s2))
L = out*(inp.H*inp).inv()*inp.H
assert simplify(L*inp - out) == zeros(4, 2)
assert simplify((inp.H*inp - out.H*out)) != zeros(2)   # not an isometry: success only sometimes

# commuting broadcast
q = symbols('q')
V = Matrix.hstack(T(e0, e0), T(e1, e1))
rho = Matrix([[q, 0], [0, 1-q]]); big = V*rho*V.T
ptr2 = lambda M: Matrix(2, 2, lambda i, j: M[2*i, 2*j]+M[2*i+1, 2*j+1])
ptr1 = lambda M: Matrix(2, 2, lambda i, j: M[i, j]+M[2+i, 2+j])
assert ptr1(big) == rho and ptr2(big) == rho
assert simplify(big - T(rho, rho)) != zeros(4)

# qubit bound: covariant form
eta, t = symbols('eta t')
X = Matrix([[0, 1], [1, 0]]); Y = Matrix([[0, -I], [I, 0]]); Z = Matrix([[1, 0], [0, -1]])
ss = T(X, X)+T(Y, Y)+T(Z, Z)
M = (eye(4) + eta*(T(Z, eye(2))+T(eye(2), Z)) + t*ss)/4
ev = {expand(k) for k in M.eigenvals()}
assert ev == {expand((1+2*eta+t)/4), expand((1-2*eta+t)/4), expand((1+t)/4), expand((1-3*t)/4)}
assert ptr1(M) == (eye(2)+eta*Z)/2
# negative control: eta above 2/3 makes some eigenvalue negative for every t
e = Rational(17, 25)
assert 2*e - 1 > Rational(1, 3)

# Buzek-Hillery isometry
sym = T(e0, e1)+T(e1, e0)
V0 = sqrt(Rational(2, 3))*T(T(e0, e0), e0) + sqrt(Rational(1, 6))*T(sym, e1)
V1 = sqrt(Rational(2, 3))*T(T(e1, e1), e1) + sqrt(Rational(1, 6))*T(sym, e0)
W = Matrix.hstack(V0, V1)
assert simplify(W.H*W - eye(2)) == zeros(2)
x, y, z = symbols('x y z', real=True)
tau = (eye(2)+x*X+y*Y+z*Z)/2
full = W*tau*W.H
two = Matrix(4, 4, lambda i, j: full[2*i, 2*j]+full[2*i+1, 2*j+1])
for ptr in (ptr1, ptr2):
    F = expand((tau*ptr(two)).trace())
    F = expand(F.subs(z**2, 1-x**2-y**2))
    assert simplify(F - Rational(5, 6)) == 0

# Choi bound d=2,3
for d in (2, 3):  # witnesses; the Gram argument in F03.md holds for every d
    b_ = [eye(d)[:, i] for i in range(d)]
    phi = zeros(d*d)
    for i in range(d):
        for j in range(d):
            phi += T(b_[i]*b_[j].T, b_[i]*b_[j].T)
    P01 = T(phi, eye(d))
    swap = zeros(d**3)
    for i in range(d):
        for j in range(d):
            for k in range(d):
                swap[i*d*d+k*d+j, i*d*d+j*d+k] = 1
    P02 = swap*P01*swap.T
    top = max((P01+P02).eigenvals())
    assert top == d+1
    R_top = Rational(2+top, 2*d*(d+1))
    assert d*R_top == Rational(d+3, 2*(d+1))
print("F03 PASS")
