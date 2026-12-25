"""R372 exact affine controls. Units µ=1 m for the two initial baselines."""
from sympy import Matrix, Rational, diag, diff, eye, simplify, sqrt, symbols, trace, zeros

t, u, p, q, h, spin = symbols("t u p q h w", real=True)
I = eye(2)
J = Matrix([[0, -1], [1, 0]])
S = Matrix([[p, h], [h, q]])
M = S*J - J*S
L = S + spin*J
C = L.T*L
assert M == Matrix([[2*h, q-p], [q-p, -2*h]])
assert simplify(C-S*S-spin*M-spin**2*I) == zeros(2)
assert simplify(trace(C-S*S) - 2*spin**2) == 0
assert simplify(trace(M.T*M)-2*(p-q)**2-8*h**2) == 0
assert simplify(trace(M.T*(C-S*S))-spin*trace(M.T*M)) == 0

def gram(X):
    return X.T*X


def recover(film):
    end = film.subs(t, 1)-I
    half = film.subs(t, Rational(1, 2))-I
    return simplify((4*half-end)/2), simplify(2*end-4*half)


assert Rational(2-0, 2-(-6)) == Rational(1, 4)
assert diff((u+u**2)/2, u, 2) == 1
X0 = Matrix([[3, 1], [0, 4]])
X = (I+t*L)*X0
normalized = simplify(X0.inv().T*gram(X)*X0.inv())
fitted_S, fitted_C = recover(normalized)
assert simplify(fitted_S-S) == zeros(2)
assert simplify(fitted_C-C) == zeros(2)
assert X0.det() != 0
assert diag(1, 0).det() == 0
for sign in [1, -1]:
    anisotropic = diag(1, 2) + sign*3*J
    assert gram(anisotropic) == Matrix([[10, 3*sign], [3*sign, 13]])
    assert gram(I+sign*t*J) == (1+t**2)*I
    assert gram(sign*sqrt(Rational(3, 2))*J) != diag(1, 2)

assert recover(I) == (zeros(2), zeros(2))
assert recover((1-t)*I) == (-I/2, zeros(2))
assert trace(zeros(2)-(-I/2)**2)/2 == -Rational(1, 4)
# A quadratic clock would force a quartic monomial in its square.
linear, quadratic = symbols("a b", real=True)
assert ((linear*u+quadratic*u**2)**2).expand().coeff(u, 4) == quadratic**2
stretch = diag(1-2*t, 1)
assert gram(stretch).subs(t, 0) == gram(stretch).subs(t, 1)
assert stretch.subs(t, Rational(1, 2)).det() == 0
assert simplify((stretch[0, 0]-1)/(-2)-t) == 0

first = (1+t)*I
second = (1+u/2)*I+sqrt(7)*u*J/2
clock = sqrt(1+u+2*u**2)-1
assert simplify(gram(first).subs(t, clock)-gram(second)) == zeros(2)
assert clock.subs(u, 0) == 0 and clock.subs(u, 1) == 1
assert clock.subs(u, Rational(1, 2)) == sqrt(2)-1
assert simplify(2*(1+clock)*diff(clock, u)-1-4*u) == 0
assert diff(first, t, 2) == diff(second, u, 2) == zeros(2)
assert simplify(second.det()-(1+u+2*u**2)) == 0
print("PASS R372 F01-F05: reference, Gram, rejected films, spin, crossing, nonlinear rival")
