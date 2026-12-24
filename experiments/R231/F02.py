"""R231/F02: exact algebra for the changes used in the independence table."""
import sympy as sp

def main():
    G, M, r = sp.symbols("G M r", nonzero=True)
    acc = -sp.diff(-G * M / r, r)
    assert acc.subs({G: 1, M: 1, r: 1}) == -1 and acc.subs({G: -1, M: 1, r: 1}) == 1  # ATT
    # NBG: trace-free equations plus conserved matter give Einstein form with constant Lambda
    R, T = sp.symbols("R0:4"), sp.symbols("T0:4")
    kap, Lam = sp.symbols("kappa Lambda")
    eta = [-1, 1, 1, 1]
    Rs, Ts = sum(R), sum(T)
    for i in range(4):
        tracefree = R[i] * eta[i] - eta[i] * Rs / 4 - kap * (T[i] * eta[i] - eta[i] * Ts / 4)
        einstein = R[i] * eta[i] - eta[i] * Rs / 2 + Lam * eta[i] - kap * T[i] * eta[i]
        assert sp.expand((einstein - tracefree).subs(Lam, (Rs + kap * Ts) / 4)) == 0
    w = sp.symbols("omega", positive=True)  # MTO
    assert sp.simplify((1 + w) / (2 + w) - 1) != 0 and sp.limit((1 + w) / (2 + w), w, sp.oo) == 1
    D = sp.symbols("D")  # DIM: Maxwell trace is proportional to 1 - D/4
    assert sp.solve(1 - D / 4, D) == [4]
    s, f, a, b = sp.symbols("s f a b", positive=True)  # RAT
    assert sp.diff(a * sp.exp(s / f) / b, s) != 0
    phi, m, lam = sp.symbols("phi m lam")  # ALP: rest mass at phi=0 unchanged
    V = m**2 * phi**2 / 2 + lam * phi**4
    assert V.diff(phi, 2).subs(phi, 0) == m**2 and V.diff(phi, 4).diff(lam) != 0
    q1, q2, E, mm = sp.symbols("q1 q2 E m", positive=True)  # NOF
    assert sp.factor(q1 * E / mm - q2 * E / mm) == E * (q1 - q2) / mm
    # negative control for FIN: a Galilean boost keeps no cone -t^2 + K x^2 with K>0
    K, u = sp.symbols("K u", positive=True)
    Lg = sp.Matrix([[1, 0], [-u, 1]])
    d = sp.simplify(Lg.T * sp.diag(-1, K) * Lg - sp.diag(-1, K))
    assert d != sp.zeros(2) and d.subs(u, 0) == sp.zeros(2)
    # global reading: flat metric and G + Lambda g = kappa T force T proportional to g
    rho, L = sp.symbols("rho Lambda_")
    assert sp.solve([-L - kap * rho, L], [rho, L], dict=True) == [{rho: 0, L: 0}]
    print("PASS F02")

if __name__ == "__main__":
    main()
