"""R471: independent check of R469. Pure Python. T and m in GeV.
Own method: a(T) from entropy conservation, N=ln a as variable, thermal integrals by Simpson in p/T.
phi_NN + (1 + S_tot/2) phi_N + 3 C (sum q_i S_i) phi = 0,  S = (rho-3p)/rho_tot."""
from math import sqrt, exp, log, pi
from bisect import bisect_left

# per degree of freedom: (rho/T^4, (rho-3p)/T^4) on a grid in x=m/T
def quad(x, eta, n=600, ymax=40.0):
    h = ymax / n
    r = t = 0.0
    for j in range(1, n + 1):
        y = j * h
        E = sqrt(y * y + x * x)
        if E > 600: break
        w = 4 if j % 2 else (1 if j == n else 2)
        f = w * y * y / (exp(E) + eta)
        r += f * E
        t += f / E
    k = h / 3 / (2 * pi * pi)
    return r * k, x * x * t * k

LX0, LX1, NX = log(2e-3), log(60.0), 260
TAB = {e: [quad(exp(LX0 + i * (LX1 - LX0) / NX), e) for i in range(NX + 1)] for e in (1, -1)}
R0 = {1: 7 * pi**2 / 240, -1: pi**2 / 30}

def th(x, eta):
    if x <= 0: return R0[eta], 0.0
    l = log(x)
    if l >= LX1: return 0.0, 0.0
    if l <= LX0:
        return TAB[eta][0][0], TAB[eta][0][1] * (x / exp(LX0))**2
    u = (l - LX0) / (LX1 - LX0) * NX
    i = min(int(u), NX - 1); w = u - i
    a, b = TAB[eta][i], TAB[eta][i + 1]
    return a[0] + w * (b[0] - a[0]), a[1] + w * (b[1] - a[1])

LAT = [(.155,2.3),(.18,3.5),(.2,3.9),(.25,3.0),(.3,2.2),(.4,1.5),(.5,1.1),(.7,.7),(1,.45),(2,.25),(3,0)]  # R469's curve (from memory there)
def lattice(T):
    if T < .155 or T >= 3: return 0.0
    for (a, da), (b, db) in zip(LAT, LAT[1:]):
        if a <= T <= b: return da + (db - da) * log(T / a) / log(b / a)
    return 0.0

L = [("e",.000511,4,1)]
H = [("mu",.10566,4,1),("tau",1.77686,4,1),("c",1.27,12,1),("b",4.18,12,1),("t",172.6,12,1),
     ("W",80.37,6,-1),("Z",91.19,3,-1),("h",125.2,1,-1)]

def state(T, species, full, nu_coupled):
    lst = [("gam",0,2,-1)] + species
    if full:
        lst += [("glue",0,16,-1),("ud",0,24,1),("s",.093,12,1)] if T > .155 else [("pi",.138,3,-1)]
    if nu_coupled: lst = lst + [("nu",0,6,1)]
    rho = s = 0.0; tr = {}
    for n, m, g, eta in lst:
        r, t = th(m / T if m else 0, eta)
        rho += g * r; s += g * (4 * r - t) / 3
        if t: tr[n] = g * t
    return rho, s * T**3, tr

def table(species, full, Thi, Tlo, n, mode="std", Tdec=.002, anomaly=True):
    """mode: std (nu T ~ 1/a after Tdec), shared (nu always at photon T), none (no nu)."""
    rows = []; N = 0.0; prevS = None; prevT = None; off = None
    for i in range(n + 1):
        T = Thi * (Tlo / Thi)**(i / n)
        coupled = mode == "shared" or (mode == "std" and T > Tdec)
        rho, s, tr = state(T, species, full, coupled)
        if prevT is not None:
            # entropy of the fluid with the same content at both ends of the step
            s_prev = state(prevT, species, full, coupled)[1]
            s_now = s
            # threshold switch gluon->pion keeps the content of the new T (small matching jump ignored)
            N += -log(s_now / s_prev) / 3
        if mode == "std":
            if coupled: off = N + log(T)
            else:
                Tn = exp(off - N)
                rho += 6 * R0[1] * (Tn / T)**4
        if full and anomaly and lattice(T): tr["qcd"] = lattice(T)
        rows.append((N, T, {k: v / rho for k, v in tr.items()}))
        prevT = T
    return rows

def integ(rows, key):
    return sum((b[0]-a[0]) * (a[2].get(key,0) + b[2].get(key,0)) / 2 for a, b in zip(rows, rows[1:]))

def q(k, c):
    return c if k == "qcd" else c + .5 if k == "pi" else 1 + c

def solve(rows, c, C, h=.01):
    Ns = [r[0] for r in rows]
    Sq = [sum(q(k,c)*v for k, v in r[2].items()) for r in rows]
    St = [sum(r[2].values()) for r in rows]
    def at(N):
        i = min(max(bisect_left(Ns, N), 1), len(Ns)-1)
        w = min(max((N-Ns[i-1])/(Ns[i]-Ns[i-1]), 0), 1)
        return Sq[i-1]+w*(Sq[i]-Sq[i-1]), St[i-1]+w*(St[i]-St[i-1])
    def f(N, y, p):
        a, b = at(N)
        return p, -(1+b/2)*p - 3*C*a*y
    N, y, p = Ns[0], 1.0, 0.0
    hist = [(N, y, p)]
    n = int((Ns[-1]-Ns[0])/h)+1; h = (Ns[-1]-Ns[0])/n
    for _ in range(n):
        k1=f(N,y,p); k2=f(N+h/2,y+h/2*k1[0],p+h/2*k1[1]); k3=f(N+h/2,y+h/2*k2[0],p+h/2*k2[1]); k4=f(N+h,y+h*k3[0],p+h*k3[1])
        y += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); p += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); N += h
        hist.append((N,y,p))
    def u_at(T):
        for a, b in zip(rows, rows[1:]):
            if a[1] >= T >= b[1]:
                Nt = a[0] + log(a[1]/T)/log(a[1]/b[1])*(b[0]-a[0])
                hh = hist[1][0]-hist[0][0]
                j = min(int((Nt-hist[0][0])/hh), len(hist)-2)
                w = (Nt-hist[j][0])/hh
                return (hist[j][1]+w*(hist[j+1][1]-hist[j][1]))**2
    return (y+p)**2, u_at

# ---- e+- only ----
for mode, Td in (("std",.002),("std",.0015),("std",.004),("shared",0),("none",0)):
    r = table(L, False, .05, 5e-6, 2500, mode, Td)
    I = integ(r, "e"); pk = max(x[2].get("e",0) for x in r)
    u, _ = solve(r, 0, .25)
    print(f"nu={mode:6} Tdec={Td*1e3:g}MeV: I_e={I:.4f} peak={pk:.4f} du/u(c=0,C=.25)={u-1:+.4f}")
    if mode == "std" and Td == .002: re_, Ie = r, I
assert abs(Ie-.186) < .002
res = {}
for c in (0, 2/7):
    for C in (.25, 1, 3):
        u, ua = solve(re_, c, C)
        rat = [ua(T)/u for T in (.002,.001,.0008,.0001,.00007)]
        res[(c,C)] = (u-1, rat)
        print(f"c={c:.3f} C={C}: du/u={u-1:+.4f} 1st={-6*(1+c)*C*Ie:+.3f} u(2,1,.8,.1,.07MeV)/u_fin=" + " ".join(f"{x:.3f}" for x in rat))
assert abs(res[(0,.25)][0]+.246) < .003 and abs(res[(2/7,.25)][0]+.307) < .003
for C in (-.25, -1, -3):
    print(f"C={C}: |u_aft/u_bef| c=0 {solve(re_,0,C)[0]:.3g}, portal {solve(re_,2/7,C)[0]:.3g}")

# ---- BBN factor and window arithmetic (window read as 1 sigma, an inference) ----
mid, sig = (-.48+.86)/2, (.86+.48)/2
print("\nSTO: (1-mid)/sig =", round((1-mid)/sig,2), " (1-0.10)/0.27 =", round(.9/.27,2))
for a in (.985, .73):
    for T, r in zip(("1MeV", "0.07MeV"), (res[(0,.25)][1][1], res[(0,.25)][1][4])):
        d = r/a
        print(f"a={a} {T}: factor {d:.3f}; sigma {(d-mid)/sig:.2f}; vs BBN+CMB {(d-.10)/.27:.2f}; max dv_rec(0.86) {0.86/d:.2f}%; 2sigma top {(mid+2*sig)/d:.2f}%")

# ---- earlier thresholds ----
print("\nthresholds 2 TeV -> 5 keV")
for an in (True, False):
    rs = table(L+H, True, 2000, 5e-6, 3500, anomaly=an)
    keys = ["t","h","Z","W","b","tau","c","qcd","s","pi","mu","e"]
    I = {k: integ(rs,k) for k in keys}
    if an: print(" ".join(f"{k}={I[k]:.4f}" for k in keys))
    for c in (0, 2/7):
        tot = sum(q(k,c)*I[k] for k in keys)
        for C in (.25, 1):
            u, ua = solve(rs, c, C, .01)
            print(f"anomaly={an} c={c:.3f} C={C}: sum qI={tot:.3f} u_fin/u_ini={u:.3g} u1MeV={ua(.001):.3g} u.07={ua(7e-5):.3g}")
# heavy-quark convention: anomaly charge between thresholds
for nf, b in ((4, 27/25*2/9-2/25),):
    print("c_eff for Lambda_4:", round(b/(1-2/9),3), "(Lambda_3: 2/7)")

# ---- induced phi^2 coefficient of the vacuum energy, eV ----
M, v, mh, C = 2.435e27, 246.22e9, 125.2e9, .25
lam = mh**2/(2*v*v)
for name, V4 in (("Higgs tree lam v^4/4", lam*v**4/4), ("top loop 12 mt^4/64pi^2", 12*172.6e9**4/(64*pi*pi)),
                 ("pion m_pi^2 f_pi^2", (135e6*92e6)**2)):
    m2 = 4*V4*C/M**2          # |dV| = 4 V4 (dv/v), dv/v = C phi^2/2M^2, m^2 = 2 dV/phi^2
    print(f"{name}: |m^2|={m2:.2e} eV^2, |m|={sqrt(m2):.1e} eV, |m|/1e-29={sqrt(m2)/1e-29:.1e}")
print("PASS R471")
