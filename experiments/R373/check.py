"""R373. Local controls in the flat representative on t>|x|, B>0."""
from sympy import Matrix, Rational, diag, diff, eye, simplify, sqrt, symbols, zeros

t, x, y, z = symbols("t x y z", real=True)
A, B, L, omega = symbols("A B L omega", positive=True)
coordinates = (t, x, y, z)
metric = diag(-1, 1, 1, 1)
rho = sqrt(t**2 - x**2)
rest = Matrix([1, 0, 0, 0])
moving = Matrix([t, x, 0, 0]) / rho
transverse = Matrix([x, t, 0, 0]) / rho


def gradient(profile):
    return Matrix([diff(profile, coordinate) for coordinate in coordinates])


def norm_and_divergence(profile):
    covector = gradient(profile)
    norm = -(covector.T * metric * covector)[0]
    current = norm * metric * covector
    divergence = sum(diff(component, coordinate) for component, coordinate in zip(current, coordinates))
    return simplify(norm), simplify(divergence)


linear = A * t
expanding = Rational(3, 2) * B * rho**Rational(2, 3)
assert norm_and_divergence(linear) == (A**2, 0)
assert norm_and_divergence(expanding) == (B**2 / (t**2-x**2)**Rational(1, 3), 0)
for profile in (0, t-x, x):
    norm, divergence = norm_and_divergence(profile)
    assert divergence == 0 and norm <= 0
assert omega**4 * omega**(-2) * omega**(-2) == 1

assert simplify(metric * gradient(expanding) + B * rho**(-Rational(1, 3)) * moving) == zeros(4, 1)
assert simplify(moving.dot(metric * moving)) == -1
assert simplify(transverse.dot(metric * transverse)) == 1
assert simplify(moving.dot(metric * transverse)) == 0
shape = moving.jacobian(coordinates)
assert simplify(shape - transverse * transverse.T * metric / rho) == zeros(4)
spatial = eye(4) + moving * moving.T * metric
shear = shape - shape.trace() * spatial / 3
assert simplify((shear**2).trace() - 2 / (3 * rho**2)) == 0
assert rest.jacobian(coordinates) == zeros(4)

# An infinitesimal spatial trace shift drops out under a conformal change.
shift = symbols("shift", real=True)
principal = diag(1/rho, 0, 0)
rescaled = (principal + shift * eye(3)) / omega
assert simplify(rescaled - rescaled.trace()*eye(3)/3 -
                (principal - principal.trace()*eye(3)/3)/omega) == zeros(3)


def reading(tetrad, covector):
    derivatives = tetrad.T * covector
    return simplify(sum(value**2 for value in derivatives[1:]) / derivatives[0]**2)


boost = eye(4)
boost[:2, :2] = Matrix([[5, 3], [3, 5]]) / 4
assert boost.T * metric * boost == metric
assert reading(eye(4), gradient(linear)) == 0
assert reading(boost, gradient(linear)) == Rational(9, 25)
for profile in (linear, expanding):
    original = gradient(profile)
    transported = boost.inv().T * original
    assert boost.T * transported == original
    assert reading(boost, transported) == reading(eye(4), original)

event = {t: 5*L, x: 3*L, B: A*(4*L)**Rational(1, 3)}
assert reading(eye(4), gradient(expanding)).subs(event) == Rational(9, 25)
assert simplify(norm_and_divergence(expanding)[0].subs(event)) == A**2
print("PASS R373 current, degenerate branches, shear, rescaling, detector boosts, matched norm")
