"""R272/F02: exact witnesses for the conflicts."""
import itertools

import sympy as sp


def dispersion():
    """A nonzero-mass dispersion cannot be invariant under Galilean and Lorentz boosts."""
    k, v, C = sp.symbols("k v C")
    m, c = sp.symbols("m c", positive=True)
    f = k**2 / (2 * m) + C
    # Galilean covariance: f(k + m v) = f(k) + k v + m v^2/2
    assert sp.simplify(f.subs(k, k + m * v) - (f + k * v + m * v**2 / 2)) == 0
    # Lorentz covariance needs w^2 - c^2 k^2 constant
    poly = sp.Poly(sp.expand(f**2 - c**2 * k**2), k)
    assert poly.degree() == 4 and poly.coeff_monomial(k**4) == 1 / (4 * m**2)


def chsh():
    """Local factorised values give 2; a two-qubit state with projective settings gives 2 sqrt 2."""
    best = max(abs(a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1)
               for a0, a1, b0, b1 in itertools.product((-1, 1), repeat=4))
    assert best == 2
    X = sp.Matrix([[0, 1], [1, 0]])
    Z = sp.Matrix([[1, 0], [0, -1]])
    A, B = (Z, X), ((Z + X) / sp.sqrt(2), (Z - X) / sp.sqrt(2))
    psi = sp.Matrix([1, 0, 0, 1]) / sp.sqrt(2)
    kron = sp.kronecker_product
    S = sum((psi.T * kron(A[x], B[y]) * psi)[0] * (-1 if x == y == 1 else 1)
            for x in range(2) for y in range(2))
    assert sp.simplify(S - 2 * sp.sqrt(2)) == 0


def incompressible():
    """u = f(t) y-hat is divergence free; after a boost along y it is not, unless K = 0. c = 1/sqrt K."""
    t, y, v, K = sp.symbols("t y v K")
    f = sp.Function("f")
    g = 1 / sp.sqrt(1 - K * v**2)
    T = g * (t + K * v * y)  # rest-frame time of the boosted point (t, y)
    u = (f(T) - v) / (1 - K * v * f(T))
    div = sp.diff(u, y)
    expected = g * K * v * sp.diff(f(T), t) / g * (1 - K * v**2) / (1 - K * v * f(T))**2
    assert sp.simplify(div - expected) == 0
    assert sp.simplify(div.subs(K, 0)) == 0
    assert sp.simplify(div.subs(f(T), T).subs({K: sp.Rational(1, 4), v: 1, t: 0, y: 0}).doit()) != 0


def newton():
    """A pull that depends on position only is not frame independent when K > 0."""
    u, V = sp.symbols("u V")
    a = sp.symbols("a", positive=True)
    gam = 1 / sp.sqrt(1 - V**2)
    a_new = a / (gam**3 * (1 - u * V)**3)  # c = 1
    assert sp.simplify(sp.diff(a_new, u)) != 0
    assert sp.simplify(a_new.subs(V, 0) - a) == 0
    # constant Newtonian pull reaches any speed
    t = sp.symbols("t", positive=True)
    assert sp.solve(a * t - 1, t) == [1 / a]


def recurrence():
    """On a finite set, a count-preserving motion lets no function of the state strictly grow."""
    states = range(4)
    for T in itertools.permutations(states):
        for S in itertools.product(range(3), repeat=4):
            if all(S[T[x]] >= S[x] for x in states):
                assert all(S[T[x]] == S[x] for x in states)
    T = (1, 2, 3, 3)  # control: a merging map
    S = (0, 1, 2, 3)
    assert all(S[T[x]] >= S[x] for x in states) and S[T[0]] > S[0]


def long_range():
    """1/(4 pi r) solves the massless static equation; only the massive one decays exponentially."""
    r, m = sp.symbols("r m", positive=True)
    lap = lambda f: sp.diff(r**2 * sp.diff(f, r), r) / r**2
    assert sp.simplify(lap(1 / r)) == 0
    assert sp.simplify(lap(sp.exp(-m * r) / r) - m**2 * sp.exp(-m * r) / r) == 0
    assert sp.limit((1 / r) / sp.exp(-r), r, sp.oo) == sp.oo


def gauss():
    """C10: Gauss's law div E = rho ties the field to the charge, so E = (x, 0, 0) with rho = 0 is not allowed."""
    x, y, z = sp.symbols("x y z")
    assert sum(sp.diff(c, q) for c, q in zip((x, 0, 0), (x, y, z))) == 1


def two_systems():
    """A count-preserving cycle and a never-decreasing function live side by side on two systems."""
    cycle, growth, entropy = {0: 1, 1: 2, 2: 0}, {0: 1, 1: 2, 2: 2}, (0, 1, 2)
    assert len(set(cycle.values())) == 3
    assert all(entropy[growth[i]] >= entropy[i] for i in growth)


def main():
    dispersion()
    chsh()
    incompressible()
    newton()
    recurrence()
    long_range()
    gauss()
    two_systems()
    print("PASS F02")


if __name__ == "__main__":
    main()
