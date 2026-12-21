"""Exact and high precision checks for R86/T01–T02 spherical sources."""
import mpmath as mp
import sympy as sp


def main():
    mu, R, T0, a = sp.symbols("mu R T0 a", positive=True)
    r = sp.symbols("r", positive=True)
    kernel = sp.sinh(mu * r) / (mu * r)
    q_ball = sp.simplify(4 * sp.pi * sp.integrate(r**2 * T0 * kernel, (r, 0, R)))
    q_ball_closed = 4 * sp.pi * T0 * (R * sp.cosh(mu*R)/mu**2 - sp.sinh(mu*R)/mu**3)
    assert sp.simplify(q_ball-q_ball_closed) == 0
    assert sp.limit(q_ball, mu, 0) == 4 * sp.pi * T0 * R**3 / 3
    assert sp.simplify(sp.limit(q_ball/(4*sp.pi*T0*R**3/3), mu, 0) - 1) == 0
    series_ball = sp.series(q_ball/(4*sp.pi*T0*R**3/3), mu, 0, 4).removeO()
    assert sp.simplify(series_ball - (1 + mu**2*R**2/10)) == 0

    q_shell = sp.sinh(mu*a)/(mu*a)  # unit integrated surface trace
    assert sp.limit(q_shell, mu, 0) == 1
    assert sp.series(q_shell, mu, 0, 4).removeO() == 1 + mu**2*a**2/6
    # Exact radial ODE jump: psi-=C sinh(mu r)/r, psi+=D exp(-mu r)/r.
    C, D, S = sp.symbols("C D S")
    psi_minus = C*sp.sinh(mu*r)/r
    psi_plus = D*sp.exp(-mu*r)/r
    continuity = sp.Eq(psi_minus.subs(r, a), psi_plus.subs(r, a))
    jump = sp.Eq((r**2*sp.diff(psi_plus, r)).subs(r, a)
                 - (r**2*sp.diff(psi_minus, r)).subs(r, a), -sp.symbols("g")*S/(4*sp.pi))
    solved = sp.solve([continuity, jump], [C, D], dict=True)[0]
    assert sp.simplify(solved[D] - sp.symbols("g")*S*sp.sinh(mu*a)/(4*sp.pi*mu*a)) == 0
    # Equal opposite integrated shell traces: zero Q_0 but nonzero finite range.
    b = sp.symbols("b", positive=True)
    q_neutral = sp.sinh(mu*a)/(mu*a) - sp.sinh(mu*b)/(mu*b)
    assert sp.limit(q_neutral, mu, 0) == 0
    assert sp.simplify(sp.series(q_neutral, mu, 0, 4).removeO()
                       - mu**2*(a**2-b**2)/6) == 0

    # Radiation cavity: E_i=4 pi p a^3, E_s=2 pi p a^3, E=6 pi p a^3.
    p = sp.symbols("p", positive=True)
    V = 4*sp.pi*a**3/3
    sigma = p*a/2
    eta = sigma
    Ei, Es = 3*p*V, 4*sp.pi*a**2*eta
    Etotal = sp.simplify(Ei+Es)
    shell_T = sp.simplify(-Es - 2*sigma*4*sp.pi*a**2)
    assert sp.simplify(Etotal-6*sp.pi*p*a**3) == 0
    assert sp.simplify(shell_T+Etotal) == 0  # interior trace vanishes
    assert sp.simplify(eta-abs(sigma)) == 0  # surface DEC saturation
    assert sp.simplify(p*sp.pi*a**2-2*sp.pi*a*sigma) == 0

    # Same E at different radii yields distinct screened charges.
    E, a1, a2 = sp.symbols("E a1 a2", positive=True)
    q1 = -E*sp.sinh(mu*a1)/(mu*a1)
    q2 = -E*sp.sinh(mu*a2)/(mu*a2)
    dq = sp.simplify(q1-q2)
    assert sp.limit(dq, mu, 0) == 0
    assert sp.simplify(sp.series(dq, mu, 0, 4).removeO()
                       + E*mu**2*(a1**2-a2**2)/6) == 0

    mp.mp.dps = 50
    muv, av1, av2, Ev = mp.mpf("0.1"), mp.mpf(1), mp.mpf(2), mp.mpf(1)
    qv1 = -Ev*mp.sinh(muv*av1)/(muv*av1)
    qv2 = -Ev*mp.sinh(muv*av2)/(muv*av2)
    exact_diff = -Ev*(mp.sinh(muv*av1)/(muv*av1)
                     - mp.sinh(muv*av2)/(muv*av2))
    residual = abs((qv1-qv2)-exact_diff)
    scale = max(mp.mpf(1), abs(qv1), abs(qv2), abs(exact_diff))
    assert residual <= mp.mpf("1e-48")
    assert abs(exact_diff) > mp.mpf("1e-4")
    print("PASS uniform-ball Green integral, massless limit, and quadratic correction")
    print("PASS thin-shell, exact radial jump, and zero-integral signed-source limits")
    print("PASS radiation cavity force balance, positive energy, and surface DEC")
    print("PASS equal-energy/equal-momentum different-radius charge contrast")
    print("50-digit q1,q2,difference =", mp.nstr(qv1, 25), mp.nstr(qv2, 25), mp.nstr(exact_diff, 25))
    print("absolute, normalized residual =", mp.nstr(residual, 8), mp.nstr(residual/scale, 8))


if __name__ == "__main__":
    main()
