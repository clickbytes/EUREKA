"""R469: kick of the quadratic field at mass thresholds. Pure Python.
phi'' + (1 + S/2) phi' + 3 C Sq phi = 0 in N = ln a; S = (rho-3p)/rho_tot summed over species, Sq its q-weighted sum.
Ideal gases, entropy conserved, three neutrinos decoupled at 2 MeV. Units of T and m: GeV."""
from math import sqrt, exp, log, pi
from bisect import bisect_left

# ---- thermal integrals, x = m/T: (rho/T^4, (rho-3p)/T^4) per degree of freedom ----
X0, X1, NX = 1e-3, 80.0, 240
XS = [exp(log(X0) + i * log(X1 / X0) / NX) for i in range(NX + 1)]


def integrals(x, eta):  # eta = +1 fermion, -1 boson
    h, r, t = 0.05, 0.0, 0.0
    for j in range(1, 1800):
        y = j * h
        E = sqrt(y * y + x * x)
        if E > 200:
            break
        f = y * y / (exp(E) + eta)
        r += f * E
        t += f / E
    return r * h / (2 * pi * pi), x * x * t * h / (2 * pi * pi)


TAB = {eta: [integrals(x, eta) for x in XS] for eta in (1, -1)}


def therm(x, eta):
    if x >= X1:
        return 0.0, 0.0
    if x <= X0:
        r, t = TAB[eta][0]
        return r, t * (x / X0) ** 2
    u = log(x / X0) / log(X1 / X0) * NX
    i = min(int(u), NX - 1)
    w = u - i
    a, b = TAB[eta][i], TAB[eta][i + 1]
    return a[0] + w * (b[0] - a[0]), a[1] + w * (b[1] - a[1])


# ---- species: name, mass, g, eta, q as function of c ----
v_mass = lambda c: 1 + c
ELECTRON = [("e", 0.000511, 4, 1, v_mass)]
HEAVY = [("mu", 0.10566, 4, 1, v_mass), ("tau", 1.777, 4, 1, v_mass), ("c", 1.27, 12, 1, v_mass),
         ("b", 4.18, 12, 1, v_mass), ("t", 172.7, 12, 1, v_mass), ("W", 80.4, 6, -1, v_mass),
         ("Z", 91.2, 3, -1, v_mass), ("h", 125.2, 1, -1, v_mass)]
EW = {"t", "W", "Z", "h"}
TC, TDEC, TEW = 0.155, 0.002, 160.0
# lattice 2+1 flavour interaction measure (rho-3p)/T^4: FROM MEMORY, rough
LAT_T = [0.155, 0.18, 0.2, 0.25, 0.3, 0.4, 0.5, 0.7, 1.0, 2.0, 3.0]
LAT_D = [2.3, 3.5, 3.9, 3.0, 2.2, 1.5, 1.1, 0.7, 0.45, 0.25, 0.0]


def lattice(T):
    if T < LAT_T[0] or T >= LAT_T[-1]:
        return 0.0
    i = max(bisect_left(LAT_T, T), 1)
    w = log(T / LAT_T[i - 1]) / log(LAT_T[i] / LAT_T[i - 1])
    return LAT_D[i - 1] + w * (LAT_D[i] - LAT_D[i - 1])


def table(species, full, T_hi, T_lo, n, ew_off=False, qcd=False):
    """rows (N, T, {name: S_name}, S_total). full=False: only photons, neutrinos and the listed species."""
    rows = []
    s0 = None
    for i in range(n + 1):
        T = T_hi * (T_lo / T_hi) ** (i / n)
        lst = [("gam", 0.0, 2, -1, None)] + list(species)
        if full:
            if T > TC:
                lst += [("glue", 0.0, 16, -1, None), ("ud", 0.0, 24, 1, None), ("s", 0.093, 12, 1, v_mass)]
            else:
                lst += [("pi", 0.138, 3, -1, lambda c: c + 0.5)]
        coupled_nu = T > TDEC
        if coupled_nu:
            lst.append(("nu", 0.0, 6, 1, None))
        rho = sd = 0.0
        tr = {}
        for name, m, g, eta, q in lst:
            if ew_off and name in EW and T > TEW:
                m_eff = 0.0
            else:
                m_eff = m
            r, t = therm(m_eff / T, eta) if m_eff > 0 else (TAB[eta][0][0], 0.0)
            rho += g * r
            sd += g * (4 * r - t) / 3          # s/T^3 = (rho + p)/T^4
            if t:
                tr[name] = g * t
        s = sd * T ** 3
        # neutrino temperature: equals T before decoupling, ~ 1/a afterwards
        if s0 is None:
            s0 = sd
        if coupled_nu:
            N = -log(s) / 3
            off = N + log(T)                   # ln(a T) at the last coupled point
        else:
            N = -log(s) / 3 + shift
            Tnu = exp(off - N)
            rho += 6 * TAB[1][0][0] * (Tnu / T) ** 4
        if coupled_nu:
            # entropy of e, photon alone, to keep N continuous at decoupling
            sn = 6 * TAB[1][0][0] * 4 / 3
            shift = N + log((sd - sn) * T ** 3) / 3
        if qcd and full:
            d = lattice(T)
            if d:
                tr["qcd"] = d
        S = {k: v / rho for k, v in tr.items()}
        stot = sum(v for k, v in S.items())
        rows.append((N, T, S, stot))
    return rows


def q_of(name, c, species, full):
    if name == "qcd":
        return c
    if name == "pi":
        return c + 0.5
    return 1 + c


def evolve(rows, c, C, h=0.02):
    """RK4 in N; returns final phi/phi_ini and [(T, phi)]."""
    Ns = [r[0] for r in rows]
    Sq = [sum(q_of(k, c, None, None) * v for k, v in r[2].items()) for r in rows]
    St = [r[3] for r in rows]

    def interp(N):
        i = min(max(bisect_left(Ns, N), 1), len(Ns) - 1)
        w = (N - Ns[i - 1]) / (Ns[i] - Ns[i - 1])
        w = min(max(w, 0.0), 1.0)
        return Sq[i - 1] + w * (Sq[i] - Sq[i - 1]), St[i - 1] + w * (St[i] - St[i - 1])

    def rhs(N, y, p):
        sq, st = interp(N)
        return p, -(1 + st / 2) * p - 3 * C * sq * y

    N, y, p = Ns[0], 1.0, 0.0
    hist = [(N, y, p)]
    n = int((Ns[-1] - Ns[0]) / h) + 1
    h = (Ns[-1] - Ns[0]) / n
    for _ in range(n):
        k1 = rhs(N, y, p)
        k2 = rhs(N + h / 2, y + h / 2 * k1[0], p + h / 2 * k1[1])
        k3 = rhs(N + h / 2, y + h / 2 * k2[0], p + h / 2 * k2[1])
        k4 = rhs(N + h, y + h * k3[0], p + h * k3[1])
        y += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        p += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        N += h
        hist.append((N, y, p))
    return y + p, hist, interp


def integral(rows, key):
    return sum((rows[i + 1][0] - rows[i][0]) * (rows[i][2].get(key, 0) + rows[i + 1][2].get(key, 0)) / 2
               for i in range(len(rows) - 1))


def phi_at(rows, hist, T):
    for i in range(len(rows) - 1):
        if rows[i][1] >= T >= rows[i + 1][1]:
            w = log(rows[i][1] / T) / log(rows[i][1] / rows[i + 1][1])
            N = rows[i][0] + w * (rows[i + 1][0] - rows[i][0])
            h = hist[1][0] - hist[0][0]
            j = min(int((N - hist[0][0]) / h), len(hist) - 2)
            v = (N - hist[j][0]) / h
            return hist[j][1] + v * (hist[j + 1][1] - hist[j][1])
    raise ValueError(T)


if __name__ == "__main__":
    re_ = table(ELECTRON, False, 0.05, 5e-6, 2000)
    Ie = integral(re_, "e")
    print(f"I_e = {Ie:.4f}   peak S_e = {max(r[3] for r in re_):.4f}; a-growth of T: N-span {re_[-1][0]-re_[0][0]:.3f}")
    assert abs(Ie - 0.187) < 0.002
    # constant g* identity: int S dN = g_eff/(3 g*)
    r1 = sum(therm(x, 1)[1] * log(XS[1] / XS[0]) for x in XS) * 4
    assert abs(r1 / (pi ** 2 / 30) - 3.5 / 3) < 0.01

    print("\n-- e+- only: du/u (full ODE) | first order | u(T)/u_final")
    Ts = (0.002, 0.001, 0.0008, 0.0003, 0.0001, 0.00007, 0.00003)
    print("T/MeV:", [t * 1e3 for t in Ts])
    res = {}
    for c in (0.0, 2 / 7):
        for C in (0.25, 1, 3, 10):
            f, hist, _ = evolve(re_, c, C)
            du = f * f - 1
            res[(round(c, 3), C)] = du
            ratios = [(phi_at(re_, hist, T) / f) ** 2 for T in Ts]
            print(f"c={c:.3f} C={C:5}: du/u={du:+.4f} 1st={-6*(1+c)*C*Ie:+.3f} u_bef/u_aft={1/(1+du):.3g} | "
                  + " ".join(f"{r:.3g}" for r in ratios))
    want = {(0.0, .25): -0.2462, (0.0, 1): -0.7244, (0.0, 3): -0.9946, (0.0, 10): -0.9330,
            (0.286, .25): -0.3074, (0.286, 1): -0.8292, (0.286, 3): -0.9521, (0.286, 10): -0.9968}
    for k, w in want.items():
        assert abs(res[k] - w) < 0.004, (k, res[k], w)

    print("\n-- negative C (e+- only): |u_after/u_before|")
    for C in (-0.25, -1, -3):
        for c in (0.0, 2 / 7):
            f, _, _ = evolve(re_, c, C)
            print(f"c={c:.3f} C={C}: {f*f:.3g}")

    print("\n-- thresholds, ideal gas, 2 TeV to 5 keV (rough)")
    for ew_off in (False, True):
        rs = table(ELECTRON + HEAVY, True, 2000.0, 5e-6, 3000, ew_off=ew_off, qcd=True)
        names = ["t", "h", "Z", "W", "b", "tau", "c", "qcd", "s", "pi", "mu", "e"]
        I = {k: integral(rs, k) for k in names}
        print(("EW masses off above 160 GeV: " if ew_off else "vacuum masses always:       ")
              + " ".join(f"{k}={I[k]:.4f}" for k in names))
        for c in (0.0, 2 / 7):
            tot = sum(q_of(k, c, None, None) * I[k] for k in names)
            print(f"  c={c:.3f}: sum q I = {tot:.3f}")
            for C in (0.25, 1):
                f, hist, _ = evolve(rs, c, C)
                at = {lab: (phi_at(rs, hist, T)) ** 2 for lab, T in (("1MeV", 1e-3), ("0.07MeV", 7e-5))}
                print(f"    C={C}: u_final/u_ini={f*f:.3g}  u(1MeV)/u_ini={at['1MeV']:.3g}  "
                      f"u(0.07MeV)/u_ini={at['0.07MeV']:.3g}")
                assert f * f < 0.6
    print("PASS R469")
