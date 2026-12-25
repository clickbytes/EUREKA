"""Exact ordered snapshots. Baselines in metres. No sampling or simulation."""
from sympy import Matrix, Rational as R, diag, diff, eye, simplify, sqrt, symbols, zeros

t, u, a, b = symbols("t u a b", real=True)
I = eye(2)
J = Matrix([[0, -1], [1, 0]])
base = Matrix([[1, 2], [1, 3]])
assert base.det() == 1


def gram(X):
    return X.T*X


def verify_pair(first, second, i, j):
    for left, right in [(0, 0), (i, j), (1, 1)]:
        path = first.subs(t, left)
        rival = second.subs(u, right)
        assert path.det() != 0 and rival.det() != 0
        assert simplify(gram(path)-gram(rival)) == zeros(2)
    assert 0 < i < 1 and 0 < j < 1 and i != j


s = 1+a+b
rival = u*(s-2*u)/(s-2)
assert simplify(rival.subs(u, a)-a*(1-a+b)/(s-2)) == 0
assert simplify(1-rival.subs(u, b)-(1-b)*(a-b-1)/(s-2)) == 0
assert simplify((rival**2-4*u*(u-a)*(u-b)*(u-1)/(s-2)**2).expand().coeff(u, 3)) == 0
assert s.subs({a: R(1, 3), b: R(2, 3)}) == 2

first = diag(1-t/2, 1-3*t)*base
second = diag(1-3*u/2, 1-3*u)*base
verify_pair(first, second, R(1, 2), R(1, 6))
assert Matrix([[-1, -6], [R(1, 4), 9]]).det() != 0
assert first.subs(t, R(1, 3)).det() == 0
assert second.subs(u, R(2, 3)).det() == 0


def reflected(c):
    sine = sqrt(1-c**2)
    return Matrix([[2*c, sine/2], [2*sine, -c/2]])


left = reflected(R(9, 16))
right = reflected(R(-9, 16))
assert left.det() == right.det() == -1
verify_pair((1-t)*I+t*left, (1-u)*I+u*right, R(1, 3), R(2, 3))

# Signed stretches disagree in the unsampled first gap.
z = symbols("z", positive=True)
assert simplify((1+t).subs(t, z-1)**2-(1-3*u).subs(u, (1+z)/3)**2) == 0
assert (1-3*u).subs(u, 0) == 1
assert (1-3*u).subs(u, R(1, 3)) == 0
assert (1+z).subs(z, 2)/3 == 1
scale1, scale2, c = symbols("scale1 scale2 c", positive=True)
rotation = Matrix([[c, -sqrt(1-c**2)], [sqrt(1-c**2), c]])
U = rotation*diag(scale1, scale2)
H = gram((1-t)*I+t*U)
contrast = H[0, 0]/scale1-H[1, 1]/scale2
assert simplify(diff(contrast, t)-2*(scale1-scale2)*((1-t)/(scale1*scale2)+t)) == 0
assert simplify(((1-t)*I + t*J*diag(2, 3)).det()-(1-t)**2-6*t**2) == 0

n = Matrix([1, 0])
start = Matrix([1, 3])
end = Matrix([1, 4])
d = Matrix([3, -1])
line = n*((1-t)*start + t*end).T
assert line.det() == 0
assert simplify((d.T*gram(line)*d)[0] - t**2) == 0

e, K = symbols("e K", positive=True)
slope = (e-1-K)/2
scalar = (1-t)+e*t-K*t*(1-t)
assert simplify(gram((1+slope*t)*I + sqrt(K-slope**2)*t*J) - scalar*I) == zeros(2)
assert simplify(4*(K-slope**2) - (K-(sqrt(e)-1)**2)*((sqrt(e)+1)**2-K)) == 0
assert diff(scalar, K) == -t*(1-t)
assert simplify(scalar.subs(K, (sqrt(e)+1)**2) - (1-(1+sqrt(e))*t)**2) == 0
print("PASS R381 F01-F05: order, two three-frame rivals, hidden crossing, parity, collinearity, scalar bounds")
