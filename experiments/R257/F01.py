"""R257/F01: the substitution graph and exact algebra for the new substitutions and refutations."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from subs import P, LAWS, USED, SUB, GRAPH, KEPT, ROOT, REJECTED, acyclic, roots, used_in


def graph_checks():
    for case in LAWS.values():
        for key, (_, evidence) in case["verdicts"].items():
            assert key in P and (ROOT / evidence).is_file(), (key, evidence)
    assert len(LAWS) == 36 and len(P) == 230 and len(USED) == 219
    assert set(SUB) <= USED
    for k, v in GRAPH.items():
        assert all(p in USED for p in v.split()), k
    acyclic(GRAPH)
    for k in SUB:
        assert roots(k, GRAPH) <= KEPT, k
    # FLX is kept on purpose (FR34 uses it outside the weak-field domain)
    assert "FLX" in KEPT and "ATT" in KEPT and "BOR" in KEPT and "SHW" in KEPT and "TRV" in KEPT
    assert set(REJECTED) <= KEPT and {"GIT", "CUR"} <= KEPT
    # FR16 concludes D = 3: nothing it rests on may assume DIM
    fr16 = lambda g: set().union(*[roots(k, g) for k in used_in(["FR16"])])
    assert "DIM" not in fr16(GRAPH)
    # control: with WAV resting on DIM, FR16 would assume its conclusion through KRE
    assert "DIM" in fr16({**GRAPH, "WAV": GRAPH["WAV"].replace("DGE2", "DIM")})
    # control: a loop is noticed
    try:
        acyclic({"A": "B", "B": "A"})
        raise AssertionError("control: a loop went unnoticed")
    except ValueError:
        pass


def main():
    graph_checks()
    t = sp.symbols("t")
    m1, m2, v1, v2, a, b, u = sp.symbols("m1 m2 v1 v2 a b u")

    # CON from one translation-invariant action: Noether identity for two bodies with V(x1-x2)
    x1, x2 = sp.Function("x1")(t), sp.Function("x2")(t)
    V = sp.Function("V")
    r = sp.Symbol("r")
    L = m1 * x1.diff(t) ** 2 / 2 + m2 * x2.diff(t) ** 2 / 2 - V(x1 - x2)
    EL = [sp.diff(L.diff(x.diff(t)), t) - L.diff(x) for x in (x1, x2)]
    Ptot = m1 * x1.diff(t) + m2 * x2.diff(t)
    H = m1 * x1.diff(t) ** 2 / 2 + m2 * x2.diff(t) ** 2 / 2 + V(x1 - x2)
    assert sp.simplify(Ptot.diff(t) - EL[0] - EL[1]) == 0
    assert sp.simplify((H.diff(t) - x1.diff(t) * EL[0] - x2.diff(t) * EL[1]).doit()) == 0
    # control (WHL removed): a contact law with Galilean symmetry that does not conserve momentum
    w1, w2 = v1 + a * (v2 - v1), v2 + b * (v2 - v1)
    assert sp.expand(w1.subs({v1: v1 + u, v2: v2 + u}, simultaneous=True) - w1 - u) == 0
    dP = sp.expand(m1 * w1 + m2 * w2 - m1 * v1 - m2 * v2)
    assert sp.factor(dP - (m1 * a + m2 * b) * (v2 - v1)) == 0 and dP.subs({a: 1, b: 0}) != 0

    # EAF: local Noether identity in 1+1 for L(phi_t, phi_x, phi)
    x = sp.symbols("x")
    f = sp.Function("f")(t, x)
    U = sp.Function("U")
    ft, fx = f.diff(t), f.diff(x)
    e = ft**2 / 2 + fx**2 / 2 + U(f)
    s = -ft * fx
    el = ft.diff(t) - fx.diff(x) + U(f).diff(f)
    assert sp.simplify((e.diff(t) + s.diff(x) - ft * el).doit()) == 0

    # KRE: the free relativistic body from the strict first-order action
    m, K, v = sp.symbols("m K v", positive=True)
    Lf = -(m / K) * sp.sqrt(1 - K * v**2)
    p = sp.diff(Lf, v)
    E = sp.simplify(p * v - Lf)
    assert sp.simplify(E**2 - p**2 / K - m**2 / K**2) == 0
    # EJO: action of a linear mode, J = area / 2 pi = E / omega
    En, om = sp.symbols("E omega", positive=True)
    assert sp.simplify(sp.pi * sp.sqrt(2 * En) * sp.sqrt(2 * En / om**2) / (2 * sp.pi) - En / om) == 0
    # REW: E = lam w, p = lam k on the mass shell gives the wave relation; lam fixes the constant
    lam, c, k, mc = sp.symbols("lam c k mc", positive=True)
    w = sp.sqrt(c**2 * (lam * k) ** 2 + mc**2 * c**4) / lam
    assert sp.simplify(w**2 - c**2 * k**2 - (mc * c**2 / lam) ** 2) == 0
    assert sp.diff((mc / lam) ** 2, lam) != 0  # control: species-dependent steps give other relations

    # QKE: the width bound for a Gaussian wave saturates 1/2
    y, sig = sp.symbols("y sigma", positive=True)
    X = sp.symbols("X", real=True)
    psi = (2 * sp.pi * sig**2) ** sp.Rational(-1, 4) * sp.exp(-X**2 / (4 * sig**2))
    dx2 = sp.integrate(X**2 * psi**2, (X, -sp.oo, sp.oo))
    dk2 = sp.integrate(sp.diff(psi, X) ** 2, (X, -sp.oo, sp.oo))
    assert sp.simplify(dx2 * dk2 - sp.Rational(1, 4)) == 0

    # XCL: a fermion mode squared vanishes; two spin modes hold at most two electrons per orbital
    c1 = sp.Matrix([[0, 1], [0, 0]])
    Z = sp.diag(1, -1)
    up = sp.kronecker_product(c1, sp.eye(2))
    dn = sp.kronecker_product(Z, c1)
    ad, bd = up.T, dn.T
    assert ad * ad == sp.zeros(4) and bd * bd == sp.zeros(4) and ad * bd + bd * ad == sp.zeros(4)
    assert max((ad.T * ad + bd.T * bd).eigenvals()) == 2

    # AMS: trace-reversed Einstein equation for a fluid at rest, signature (-+++)
    rho, pr, G = sp.symbols("rho p G")
    cc = sp.symbols("c", positive=True)
    eta = sp.diag(-1, 1, 1, 1)
    T = sp.diag(rho * cc**2, pr, pr, pr)
    trace = sum((eta.inv() * T)[i, i] for i in range(4))
    R00 = 8 * sp.pi * G / cc**4 * (T[0, 0] - eta[0, 0] * trace / 2)
    assert sp.simplify(R00 - 4 * sp.pi * G * (rho + 3 * pr / cc**2) / cc**2) == 0
    # control for SRM: for radiation (p = rho c^2/3) the source is twice rho, not rho
    assert sp.simplify(R00.subs(pr, rho * cc**2 / 3) - 8 * sp.pi * G * rho / cc**2) == 0

    # EBL: the two Friedmann equations imply the energy balance
    A = sp.Function("A")(t)
    R = sp.Function("R")(t)
    Q = sp.Function("Q")(t)
    kap, Lam = sp.symbols("kappa Lambda")
    H2 = 8 * sp.pi * G * R / 3 - kap / A**2 + Lam / 3
    acc = -4 * sp.pi * G * (R + 3 * Q) / 3 + Lam / 3  # Q = p/c^2
    Hd = A.diff(t) / A
    addot = acc * A
    lhs = 2 * (A.diff(t) / A) * (addot / A - Hd**2)
    rhs = (8 * sp.pi * G * R.diff(t) / 3 + 2 * kap * A.diff(t) / A**3)
    sol = sp.solve((lhs - rhs).subs(kap, A**2 * (8 * sp.pi * G * R / 3 + Lam / 3 - Hd**2)), R.diff(t))[0]
    assert sp.simplify(sol + 3 * Hd * (R + Q)) == 0

    # CHS: the lepton mass term and the four anomaly conditions fix the charges up to u <-> d
    yq, yu, yd, yl, ye, yh, d = sp.symbols("yq yu yd yl ye yh d")
    lin = [2 * yq - yu - yd, 3 * yq + yl, ye - yl + yh]  # [SU3]^2 U1, [SU2]^2 U1, lepton mass
    grav = 6 * yq + 2 * yl - 3 * yu - 3 * yd - ye
    s0 = sp.solve(lin + [grav], [yu, yl, ye, yh], dict=True)[0]
    cubic = 6 * yq**3 + 2 * yl**3 - 3 * yu**3 - 3 * yd**3 - ye**3
    cub = sp.factor(cubic.subs(s0).subs(yd, yq + d))
    assert set(sp.solve(cub, d)) == {3 * yq, -3 * yq}
    yqn = sp.Rational(1, 6)
    val = {k: sp.sympify(v).subs({yd: yq + d}).subs(d, -3 * yq).subs(yq, yqn) for k, v in s0.items()}
    ydn, half = (yqn - 3 * yqn), sp.Rational(1, 2)
    charges = [yqn + half, yqn - half, val[yl] + half, val[yl] - half, val[yu], ydn, val[ye]]
    assert set(charges) == {sp.Rational(2, 3), sp.Rational(-1, 3), 0, -1}, charges
    assert all((3 * q).is_integer for q in charges)

    # EQW: a measure uniform on an invariant shell stays uniform under a bijection ...
    shell = range(4)
    step = {0: 1, 1: 2, 2: 3, 3: 0}
    push = lambda mu, f: {j: sum(mu[i] for i in mu if f[i] == j) for j in shell}
    uni = {i: sp.Rational(1, 4) for i in shell}
    assert push(uni, step) == uni
    # CEL on a shell is EQW itself: uniform stays uniform, so no coarse state on it can spread (SPR)
    assert all(push(uni, dict(enumerate(f))) == uni for f in __import__("itertools").permutations(shell))
    # ... and measure preservation alone allows unequal weights (two cycles on one shell)
    two = {0: 1, 1: 0, 2: 3, 3: 2}
    skew = {0: sp.Rational(3, 8), 1: sp.Rational(3, 8), 2: sp.Rational(1, 8), 3: sp.Rational(1, 8)}
    assert push(skew, two) == skew and skew != uni
    # control (MES dropped as a premise): a map that is not a bijection does not keep the uniform measure
    assert push(uni, {0: 0, 1: 0, 2: 1, 3: 1}) != uni
    # SLL not implied: coarse entropy of the 4-cycle rises from 0 and returns
    cells = [{0}, {1, 2, 3}]
    ent = lambda state: sp.log(len(next(C for C in cells if state in C)))
    path = [0, step[0], step[step[0]], step[step[step[0]]], 0]
    vals = [ent(state) for state in path]
    assert vals[0] == 0 and vals[1] == sp.log(3) and vals[-1] == 0

    # CSB: a bath with ln Omega linear in energy gives exactly the Boltzmann weight
    beta, Et, e1 = sp.symbols("beta E e1")
    assert sp.simplify(sp.exp(beta * (Et - e1)) / sp.exp(beta * Et) - sp.exp(-beta * e1)) == 0

    # DEN: the Galilean boost of a solution of the free equation carries |psi|^2 along
    vv = sp.symbols("v", real=True)
    xx, tt = sp.symbols("x t", real=True)
    wave = sp.exp(sp.I * (k * xx - k**2 * tt / (2 * sp.Symbol("M", positive=True))))
    M = sp.Symbol("M", positive=True)
    bw = sp.exp(sp.I * M * (vv * xx - vv**2 * tt / 2)) * wave.subs(xx, xx - vv * tt)
    assert sp.simplify((sp.I * bw.diff(tt) + bw.diff(xx, 2) / (2 * M)) / bw) == 0
    assert sp.simplify(bw * sp.conjugate(bw) - 1) == 0

    # CNH / ONE: one boost cannot keep two cones
    Kp = sp.symbols("Kp", positive=True)
    B = sp.Matrix([[1, -K * v], [-v, 1]]) / sp.sqrt(1 - K * v**2)
    form = B.T * sp.diag(-1, Kp) * B
    assert sp.factor(form[0, 1] * (1 - K * v**2) - v * (K - Kp)) == 0

    # MCP not from IDN: a Pauli term built from F is unchanged by A -> A + d chi
    y0, y1 = sp.symbols("y0 y1")
    A0, A1, chi = (sp.Function(n)(y0, y1) for n in ("A0", "A1", "chi"))
    F01 = A1.diff(y0) - A0.diff(y1)
    F01g = (A1 + chi.diff(y1)).diff(y0) - (A0 + chi.diff(y0)).diff(y1)
    assert sp.simplify(F01g - F01) == 0

    # CTL: Galilean boosts keep no cone -t^2 + K x^2 (removing FIN by mistake is caught)
    gal = sp.Matrix([[1, 0], [-v, 1]])
    assert sp.simplify(gal.T * sp.diag(-1, K) * gal - sp.diag(-1, K)) != sp.zeros(2)
    print("PASS F01")


if __name__ == "__main__":
    main()
