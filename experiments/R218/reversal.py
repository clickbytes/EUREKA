"""R218/F02–F03: exact charge parity and neighboring rest-release controls."""
import sympy as sp


def same(left, right):
    assert sp.simplify(left - right) == 0, (left, right)


def same_matrix(left, right):
    assert left.shape == right.shape
    for value in left - right:
        same(value, 0)


def gradient(scalar, coordinates):
    return sp.Matrix([sp.diff(scalar, coordinate) for coordinate in coordinates])


def log_norm_gradient(vector, coordinates):
    squared_norm = sp.simplify(vector.dot(vector))
    if squared_norm.is_zero:
        raise ValueError("odd-channel vector is zero")
    return vector.jacobian(coordinates).T * vector / squared_norm


def check():
    x, y = sp.symbols("x y", real=True)
    c, charge, field = sp.symbols("c Q E", positive=True)
    m_plus, m_minus = sp.symbols("m_plus m_minus", positive=True)
    g_plus, g_minus = sp.symbols("g_plus g_minus", real=True)
    acceleration_plus = -c**2 * g_plus + charge * field / m_plus
    acceleration_minus = -c**2 * g_minus - charge * field / m_minus
    even = (acceleration_plus + acceleration_minus) / 2
    odd = (acceleration_plus - acceleration_minus) / 2
    same(even, -c**2 * (g_plus + g_minus) / 2 + charge * field * (1/m_plus - 1/m_minus) / 2)
    same(odd, -c**2 * (g_plus - g_minus) / 2 + charge * field * (1/m_plus + 1/m_minus) / 2)
    same(even.subs({m_minus: m_plus, g_minus: g_plus}), -c**2 * g_plus)
    same(odd.subs({m_minus: m_plus, g_minus: g_plus}), charge * field / m_plus)
    # Constant unequal masses in kg, identical absolute charge in C.
    constant = {m_plus: 1, m_minus: 2, charge: 1, field: 2, g_plus: 0, g_minus: 0}
    same(even.subs(constant), sp.Rational(1, 2))
    same(odd.subs(constant), sp.Rational(3, 2))
    # Equal values but unequal gradients at x=0: false scalar curvature.
    m0, length = sp.symbols("m0 L", positive=True)
    profiles = {m_plus: m0 * sp.exp(x/length), m_minus: m0 * sp.exp(-x/length),
                g_plus: 1/length, g_minus: -1/length}
    same(even.subs(profiles).subs(x, 0), 0)
    same(sp.diff(even.subs(profiles), x).subs(x, 0), -charge * field / (m0 * length))
    same(odd.subs(profiles).subs(x, 0), charge * field / m0 - c**2 / length)
    # Exact local profiles (coordinates measured in a fixed unit of length).
    coords = (x, y)
    Lambda = 1 + x**2
    v = 2 + x + y
    electric = sp.Matrix([2 + x, 1 + y])
    masses = [Lambda + v, 2 * Lambda + v]
    charges = [sp.Integer(2), sp.Integer(3)]
    evens, odds = [], []
    for mass, q in zip(masses, charges):
        grad_mass = gradient(sp.log(mass), coords)
        plus = -c**2 * grad_mass + q * electric / mass
        minus = -c**2 * grad_mass - q * electric / mass
        recovered_even = (plus + minus) / 2
        recovered_odd = (plus - minus) / 2
        evens.append(recovered_even)
        odds.append(recovered_odd)
        same_matrix(recovered_even, -c**2 * grad_mass)
        same_matrix(recovered_even.jacobian(coords), -c**2 * sp.hessian(sp.log(mass), coords))
        same_matrix(recovered_odd.jacobian(coords), q * electric.jacobian(coords) / mass
                    - recovered_odd * grad_mass.T)
    delta = sp.log(v / Lambda)
    fractions = [v / mass for mass in masses]
    g = gradient(delta, coords)
    H = sp.hessian(delta, coords)
    mass_log_ratio = sp.log(masses[0] / masses[1])
    contrast = evens[0] - evens[1]
    expected_gradient = (fractions[0] - fractions[1]) * g
    expected_hessian = (fractions[0] - fractions[1]) * (H + (1 - sum(fractions)) * g * g.T)
    same_matrix(contrast.jacobian(coords), -c**2 * expected_hessian)
    first, second = odds
    estimator = log_norm_gradient(second, coords) - log_norm_gradient(first, coords)
    same_matrix(estimator, gradient(mass_log_ratio, coords))
    same_matrix(estimator, expected_gradient)
    same_matrix(contrast, -c**2 * estimator)
    common_gain = 1 + x**2 + y
    observed_1 = 7 * common_gain * first
    observed_2 = 11 * common_gain * second
    same_matrix(log_norm_gradient(observed_2, coords) - log_norm_gradient(observed_1, coords), estimator)
    # A species-specific varying gain adds an exact first-component bias.
    varying = log_norm_gradient(sp.exp(x) * observed_2, coords) - log_norm_gradient(observed_1, coords)
    same_matrix(varying - estimator, sp.Matrix([1, 0]))
    # Constant field still leaves an inverse-mass derivative.
    test_d = sp.Matrix([1, 0]) / (1 + x)
    same_matrix(test_d.jacobian(coords).subs(x, 0), sp.Matrix([[-1, 0], [0, 0]]))
    # Ratios of zero odd vectors are forbidden, although derivative of E can survive.
    try:
        log_norm_gradient(sp.zeros(2, 1), coords)
    except ValueError:
        pass
    else:
        raise AssertionError("zero odd vector admitted")
    electric_zero = sp.Matrix([x, y])
    odd_zero = electric_zero / (1 + x)
    same_matrix(odd_zero.subs({x: 0, y: 0}), sp.zeros(2, 1))
    same_matrix(odd_zero.jacobian(coords).subs({x: 0, y: 0}), sp.eye(2))
    print("R218 F02/F03 charge parity, false scalar witnesses, Jacobians, norm gradients and gain/zero branches PASS")


if __name__ == "__main__":
    check()
