"""R481: charges of Sun, Earth, Moon from sourced compositions, and the R468 exclusion over ranges.
Damour-Donoghue (arXiv:1007.2792) eqs. 64, 73-75 with the two numbers inside 0.093 separated:
0.048 = light-quark share of the nucleon mass (s), 0.045 = volume binding. lam scales all binding terms."""
import itertools, math

def bind(A, Z):   # eq. 73 minus the rest-mass 0.048
    return 0.045 - 0.036*A**(-1/3) - 0.020*((A-2*Z)/A)**2 - 1.4e-4*Z*(Z-1)/A**(4/3)
def rest(A, Z):   # eqs. 74, 75
    return 0.0017*(A-2*Z)/A + 5.5e-4*Z/A
def Q(A, Z, s, lam): return s + lam*bind(A, Z) + rest(A, Z)

EL = {"H": (1.0078, 1), "He": (4.0026, 2), "Be": (9.012, 4), "O": (15.999, 8), "Mg": (24.305, 12),
      "Al": (26.98, 13), "Si": (28.085, 14), "S": (32.06, 16), "Ca": (40.08, 20), "Ti": (47.87, 22),
      "Fe": (55.845, 26), "Ni": (58.69, 28), "Pt": (195.08, 78)}
# He-4 binding charge from arXiv:1301.1738 eq. 5.3: K = -0.55 +- 0.42 (lattice -0.32); Q = -K B/m
B_HE, M_HE = 28.296, 3727.38
HE_K = [-K*B_HE/M_HE for K in (-0.13, -0.32, -0.55, -0.97)]

# Earth: Wang, Lineweaver, Ireland (arXiv:1708.08718) table 1, bulk Earth, wt% (Fe varied by +-1 sigma x2)
EARTH = {"Fe": 31.2, "O": 30.8, "Si": 16.0, "Mg": 15.1, "Ni": 1.77, "Ca": 1.67, "Al": 1.54, "S": 0.61}
def mix(comp, q): return sum(w*q[e] for e, w in comp.items())/sum(comp.values())

def bodies(s, lam, heb, X, Z, metal, dfe, fmoon, silicate, sH=None):
    """s: share used for nuclei; sH: share for H and He (None = same nucleon, same share)."""
    q = {e: Q(*v, s, lam) for e, v in EL.items()}
    sl = s if sH is None else sH
    q["H"] = sl - 0.0017 + 5.5e-4                        # eq. 64, no binding
    he_formula = lam*bind(*EL["He"])
    hb = {"none": 0.0, "formula": he_formula}.get(heb, heb)
    q["He"] = sl + rest(*EL["He"]) + hb
    sun = X*q["H"] + (1-X-Z)*q["He"] + Z*q[metal]
    earth = mix(dict(EARTH, Fe=EARTH["Fe"]+dfe), q)
    sil = {"SiO2": {"Si": 28.085, "O": 31.998}, "MgO": {"Mg": 24.305, "O": 15.999}}[silicate]
    moon = fmoon*q["Fe"] + (1-fmoon)*mix(sil, q)
    return q, sun, earth, moon

def grid(lams, hebs=("none", "formula", *HE_K), ss=(0.035, 0.048, 0.065), sHs=(None,), X=(0.65, 0.668, 0.7121, 0.75)):
    return itertools.product(ss, lams, hebs, X, (0.0139, 0.021), ("O", "Fe"),
                             (-2.0, 0.0, 2.0), (0.05, 0.075, 0.12), ("SiO2", "MgO"), sHs)

dq = math.sqrt(2)*0.02
L = lambda c, e: abs(c) + 2*e
LIM = {"Be-Ti": L(-3.1e-13, 4.7e-13), "Be-Al": L(-5.2e-13, 4.0e-13),
       "LLR-W": L(-0.8e-13, 1.3e-13), "LLR-V": L(-3.8e-14, 7.1e-14)}
def factors(b):
    q, S, E, M = b
    aS, aM = dq*(S-E), dq*(M-E)
    eta = {"Be-Ti": aS*dq*(q["Be"]-q["Ti"]), "Be-Al": aS*dq*(q["Be"]-q["Al"]),
           "LLR-W": aS*aM, "LLR-V": aS*aM}
    return {k: abs(v)/LIM[k] for k, v in eta.items()}

def scan(name, **kw):
    R = {k: [] for k in ("QS", "QE", "QM", "dSE")}
    worst = {}
    best, bmax = (1e99, None), 0.0
    for p in grid(**kw):
        b = bodies(*p)
        _, S, E, M = b
        for k, v in zip(R, (S, E, M, S-E)): R[k].append(v)
        f = factors(b)
        for k, v in f.items():
            if k not in worst or v < worst[k][0]: worst[k] = (v, p)
        top = max(f.values())              # the strongest test at this point excludes
        bmax = max(bmax, top)
        if top < best[0]: best = (top, p, max(f, key=f.get))
    r = {k: (min(v), max(v)) for k, v in R.items()}
    print("\n== " + name)
    for k, v in r.items(): print("  %-4s %+.5f .. %+.5f" % (k, *v))
    for k, (v, p) in worst.items(): print("  smallest %-6s factor %.3g  at %s" % (k, v, p))
    print("  strongest test, min over grid: %.3g (%s) at %s" % (best[0], best[2], best[1]))
    print("  strongest test, max over grid: %.3g" % bmax)
    print("  beta_max per reduced Planck mass: %.2g .. %.2g" % (.02/math.sqrt(bmax), .02/math.sqrt(best[0])))
    return r, worst, best, bmax

# printed charges, element by element, central values
print("Q at s=0.048, lam=1 (eq. 73+74+75); H from eq. 64")
q0 = bodies(0.048, 1, "formula", 0.7121, 0.0154, "O", 0, 0.075, "SiO2")[0]
for e in ("H", "He", "Be", "O", "Mg", "Al", "Si", "Ti", "Fe", "Pt"): print("  %-3s %.5f" % (e, q0[e]))
for k in HE_K: print("  He binding charge %.4f" % k)
# gate: Wagner et al. table 1 (Q_mhat only)
for e, ref in (("Be", .07526), ("Ti", .08267), ("Al", .08076), ("Pt", .08526)):
    assert abs(0.048+bind(*EL[e])-ref) < 2e-4

c = bodies(0.048, 1, "formula", 0.7121, 0.0154, "O", 0, 0.075, "SiO2")
print("central: Sun %.4f Earth %.4f Moon %.4f; factors %s" % (c[1], c[2], c[3],
      {k: "%.3g" % v for k, v in factors(c).items()}))

# sourced: DD error on eq. 49 is +-29 %; DD appendix allows +20..30 % from the strange quark (either sign taken)
main = scan("sourced ranges, lam 0.5..1.7, one share s for every nucleon", lams=(0.5, 0.71, 1.0, 1.29, 1.7))
nob = scan("no nuclear binding at all (lam = 0)", lams=(0.0,), hebs=("none",))
split = scan("inconsistent split: H,He share free of the nuclei's 0.048", lams=(0.5, 1.0, 1.7),
             ss=(0.048,), sHs=(0.035, 0.048, 0.065))

# strange share w of the free nucleon adds to every body: differences unchanged
for w in (0.044, 0.048):
    _, S, E, M = c
    assert abs(((S+w)-(E+w))-(S-E)) < 1e-15 and abs(((M+w)-(E+w))-(M-E)) < 1e-15

r, worst, best, bmax = main
assert r["dSE"][1] < -0.008
assert best[0] > 1e4 and min(v for v, _ in worst.values()) > 1e3
assert nob[2][0] > 10
assert split[2][0] < 10   # recorded: the inconsistent variant does go below 10
# how close Sun and Earth charges would have to be for the strongest test to fall below 10
need = abs(c[1]-c[2])*math.sqrt(10/max(factors(c).values()))
print("\n|Q_Sun-Q_E| and |Q_A-Q_B| both shrunk by sqrt: |Q_Sun-Q_E| ~ %.1e for factor 10" % need)
print("PASS R481")
