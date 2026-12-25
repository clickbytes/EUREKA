"""Hostile review of R481 and R482: independent recomputation. Pure Python."""
import itertools, math

EL = {"H": (1.0078, 1), "He": (4.0026, 2), "Be": (9.012, 4), "O": (15.999, 8), "Mg": (24.305, 12),
      "Al": (26.98, 13), "Si": (28.085, 14), "S": (32.06, 16), "Ca": (40.08, 20), "Ti": (47.87, 22),
      "Fe": (55.845, 26), "Ni": (58.69, 28)}
EARTH = {"Fe": 31.2, "O": 30.8, "Si": 16.0, "Mg": 15.1, "Ni": 1.77, "Ca": 1.67, "Al": 1.54, "S": 0.61}
LT, LL = 3.1e-13 + 2*4.7e-13, 0.8e-13 + 2*1.3e-13

def bodies(s=0.048, lv=1.0, ls=1.0, sH=None, X=0.7121, Z=0.0154, metal="O", dfe=0.0,
           fm=0.075, sil="SiO2", hb=None, lo=None):
    """lv scales the volume binding, ls the surface term, lo (default lv) asymmetry and Coulomb."""
    lo = lv if lo is None else lo
    def bind(e):
        A, Zn = EL[e]
        return (lv*0.045 - ls*0.036*A**(-1/3)
                - lo*(0.020*((A-2*Zn)/A)**2 + 1.4e-4*Zn*(Zn-1)/A**(4/3)))
    def rest(e):
        A, Zn = EL[e]
        return 0.0017*(A-2*Zn)/A + 5.5e-4*Zn/A
    q = {e: s + bind(e) + rest(e) for e in EL}
    sl = s if sH is None else sH
    q["H"] = sl - 0.0017 + 5.5e-4
    q["He"] = sl + rest("He") + (bind("He") if hb is None else hb)
    E = dict(EARTH, Fe=EARTH["Fe"] + dfe)
    qE = sum(w*q[e] for e, w in E.items())/sum(E.values())
    m = {"SiO2": {"Si": 28.085, "O": 31.998}, "MgO": {"Mg": 24.305, "O": 15.999}}[sil]
    qM = fm*q["Fe"] + (1-fm)*sum(w*q[e] for e, w in m.items())/sum(m.values())
    qS = X*q["H"] + (1-X-Z)*q["He"] + Z*q[metal]
    return q, qS, qE, qM

def fac(b, beta=0.02):
    q, S, E, M = b
    d = 2*beta**2
    return {"Be-Ti": abs(d*(S-E)*(q["Be"]-q["Ti"]))/LT, "LLR-W": abs(d*(S-E)*(M-E))/LL}

c = bodies()
print("Q:", {e: round(c[0][e], 5) for e in ("H", "He", "Be", "O", "Mg", "Si", "Ti", "Fe")})
print("Sun %.5f Earth %.5f Moon %.5f" % c[1:], {k: "%.3g" % v for k, v in fac(c).items()})

K = [-k*28.296/3727.38 for k in (-0.13, -0.32, -0.55, -0.97)]
base = dict(X=(0.65, 0.668, 0.7121, 0.75), Z=(0.0139, 0.021), metal=("O", "Fe"), dfe=(-2, 0, 2),
            fm=(0.05, 0.075, 0.12), sil=("SiO2", "MgO"), hb=(None, 0.0, *K))
def scan(**kw):
    g = dict(base, **kw)
    mt, ms, ml, sign = 1e99, 1e99, 1e99, set()
    for v in itertools.product(*g.values()):
        b = bodies(**dict(zip(g, v)))
        f = fac(b)
        mt, ms = min(mt, f["Be-Ti"]), min(ms, max(f.values()))
        ml = min(ml, f["LLR-W"])
        sign.add(b[1] > b[2])
    return mt, ms, ml, len(sign) == 2

lam = (0.5, 0.71, 1.0, 1.29, 1.7)
tied = [scan(s=(0.035, 0.048, 0.065), lv=(l,), ls=(l,)) for l in lam]
tmin = min(t[0] for t in tied); lmin = min(t[2] for t in tied)
print("A tied lambda: Be-Ti min %.3g, LLR-W min %.3g" % (tmin, lmin))
assert 2.9e4 < tmin < 3.1e4 and 1.1e4 < lmin < 1.3e4

# split with the heavy-nucleus total s + volume held at 0.093
for s in (0.035, 0.048, 0.065):
    r = scan(s=(s,), lv=((0.093-s)/0.045,), ls=(1.0,), lo=(1.0,))
    print("A anchored 0.093, s=%.3f: Be-Ti min %.3g strongest %.3g" % (s, r[0], r[1]))
    assert r[0] > 1e4
# surface term varied apart from the volume term
for lv, ls in ((0.71, 1.0), (0.71, 1.3), (0.71, 1.69), (0.5, 1.3), (0.5, 1.7), (0.5, 2.0)):
    r = scan(s=(0.048,), lv=(lv,), ls=(ls,), lo=(1.0,))
    print("A volume %.2f surface %.2f: Be-Ti min %.3g strongest %.3g sign change %s" % (lv, ls, r[0], r[1], r[3]))
# split variant: Q_Sun - Q_E passes through zero, so the grid minimum 1.7 is not a minimum
kw = dict(lv=0.5, ls=0.5, X=0.65, Z=0.021, metal="Fe", dfe=-2.0)
d = lambda sH: (lambda b: b[1]-b[2])(bodies(sH=sH, **kw))
lo_, hi_ = 0.048, 0.065
assert d(lo_) < 0 < d(hi_)
for _ in range(60):
    mid = (lo_+hi_)/2
    lo_, hi_ = (mid, hi_) if d(mid) < 0 else (lo_, mid)
print("A split variant: Q_Sun = Q_E at sH = %.4f, Be-Ti factor %.2g" % (lo_, fac(bodies(sH=lo_, **kw))["Be-Ti"]))
# strange-quark estimate (surface +25 %): effect on each factor
p = bodies(ls=1.25)
r1 = (p[1]-p[2])/(c[1]-c[2]); r2 = (p[0]["Be"]-p[0]["Ti"])/(c[0]["Be"]-c[0]["Ti"])
print("A surface x1.25: source diff x%.3f, Be-Ti diff x%.3f, LLR x%.3f" % (r1, r2, fac(p)["LLR-W"]/fac(c)["LLR-W"]))
assert r1 < 1 < r2

# B
assert abs((3*2/27)/(1-3*2/27) - 2/7) < 1e-15
N2, H0, N5, f = 2.5e-12, 7.159e-11, 1.04e-16, 0.081
for name, cc in (("V0", 0.0), ("V1", 2/7)):
    b = math.sqrt(N2/(2*(cc+f)))
    print("B %s beta_max %.3g N4 %.3g eta %.3g ceiling %.3g" % (name, b, .02/b, (.02/b)**2, b*H0*math.sqrt(3)))
kv = (7/9)*(2/9 + (7/9)*f)
for n2 in (2.5e-12, 2.47e-12):
    print("B L15 M*: trace-only %.3g, thresholds %.3g" % (math.sqrt(2*f/n2), math.sqrt(2*kv/n2)))
assert 4.15e5 < math.sqrt(2*kv/N2) < 4.3e5
ks = 5e-5*H0*math.sqrt(3)
print("B V3 ceiling %.3g, /N5 at Omega(1+w)=0.7: %.1f" % (ks, ks*math.sqrt(.7)/N5))
print("B ceiling at Omega=0.7, 1+w=2: V0 %.3g" % (4.87e-16*math.sqrt(1.4)))
print("PASS R482 review")
