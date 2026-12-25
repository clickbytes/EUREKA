"""R498 driver: PRyMordial (unmodified on disk) with v changed by u(T), Lambda_QCD, alpha, M_Planck fixed.
usage: python -B bbn.py JOBFILE.json OUTFILE.json   (run with cwd = PRyMordial directory)
All changes are made by replacing attributes of the imported modules at run time."""
import sys, os, json
import numpy as np
from scipy.interpolate import interp1d, CubicSpline

job = json.load(open(sys.argv[1]))
sys.path.insert(0, os.getcwd())
import PRyM.PRyM_init as ini

ini.nacreii_flag = job.get("rates", "primat") == "nacre"
ini.ReloadKeyRates()
ini.Omegabh2 = job.get("ombh2", 0.02230)
ini.eta0b = ini.Omegabh2_to_eta0b * ini.Omegabh2
ini.tau_n = job.get("tau0", 878.4)
for k, v in job.get("p", {}).items():          # nuclear rate shifts in published 1-sigma units
    setattr(ini, "p_" + k, v)

mew, meb, gf = job.get("mew", 0), job.get("meb", 0), job.get("gf", 0)
qs = job.get("qslope", 0.0)                    # d(mn - mp)/d ln v in MeV
nuc = job.get("nuc")                           # nuclear response group
ME0, MN0 = ini.me, ini.mn

# ---- dv(T), T in MeV -------------------------------------------------------------------------------
frozen = job.get("dv", 0.0)
if job.get("ratio"):
    tab = json.load(open(job["ratio"]))
    lnT = np.log(tab["T"][::-1]); rr = np.array(tab["r"][::-1])
    def dv(T):
        return frozen * np.interp(np.log(T), lnT, rr, left=1.0, right=rr[-1])
else:
    def dv(T):
        return frozen

# ---- plasma: ideal-gas and tabulated QED terms scale exactly with s = me(T)/me(0) -----------------
import PRyM.PRyM_thermo as th
if meb:
    def s(T): return 1.0 + dv(T)
    def wrap1(f, power):
        return lambda T: s(T)**power * f(T / s(T))
    for name, power in (("rho_e", 4), ("p_e", 4), ("drho_e_dT", 3)):
        setattr(th, name, wrap1(getattr(th, name), power))
    if job.get("dmdt"):                         # T ds = (d rho/dT) dT + (d rho/dm + d p/dm) dm, ideal e+- gas;
        c0, re, pe = th.drho_e_dT, th.rho_e, th.p_e   # by homogeneity m d(rho + p)/dm = 3 (rho + p) - T d rho/dT
        def drho_eff(T):
            h = 1e-4 * T
            dls = (np.log(s(T + h)) - np.log(s(T - h))) / (2 * h)
            return c0(T) + (3 * (re(T) + pe(T)) - T * c0(T)) * dls
        th.drho_e_dT = drho_eff
    for name, power in (("PofT", 4), ("dPdT", 3), ("d2PdT2", 2)):
        setattr(th, name, wrap1(getattr(th, name), power))
    if job.get("dmdt"):                         # same term for the tabulated QED pressure P: rho + p = T dP/dT
        c1, dP, d2P = th.drho_e_dT, th.dPdT, th.d2PdT2
        def drho_eff_qed(T):
            h = 1e-4 * T
            dls = (np.log(s(T + h)) - np.log(s(T - h))) / (2 * h)
            return c1(T) + (3 * T * dP(T) - T * T * d2P(T)) * dls
        th.drho_e_dT = drho_eff_qed             # main adds drho_e_dT and T d2PdT2 in one denominator
    for name in ("fnu_e_scat", "fnu_mu_scat", "fnu_e_ann", "fnu_mu_ann"):
        setattr(th, name, wrap1(getattr(th, name), 0))
if gf:                                          # neutrino collision terms scale as G_F^2 ~ v^-4
    for name in ("delta_rho_nue", "delta_rho_numu"):
        f = getattr(th, name)
        setattr(th, name, (lambda f: lambda Tg, a, b: f(Tg, a, b) * (1.0 + dv(Tg))**-4)(f))

if job.get("cgrav"):                            # in Lambda units d ln G_N = 2 c du (c = d ln Lambda / du)
    MPL0, rg = ini.Mpl, th.rho_g
    def rho_g_g(Tg):                            # rho_g(Tg) is the first call inside Hubble(Tg, ...)
        ini.Mpl = MPL0 * (1.0 + dv(Tg))**(-job["cgrav"])
        return rg(Tg)
    th.rho_g = rho_g_g

# ---- weak rates -------------------------------------------------------------------------------------
import PRyM.PRyM_eval_nTOp as ev
import PRyM.PRyM_nTOp as ntop
info = {}

def set_particle(d):
    ini.me = ME0 * (1 + d) if mew else ME0
    ini.mn = MN0 + qs * d

def weak_vectors(Tvec, d):
    """[T,f,b]*3 in s^-1-normalised-to-standard units, for a constant shift d."""
    set_particle(d)
    out = ev.ComputeWeakRates(Tvec)
    Fn = ev.ComputeFn()
    set_particle(0.0)
    pref = (1 + (d if mew else 0))**5 * (1 + (d if gf else 0))**-4
    out = [np.array(x) * (1.0 if i % 3 == 0 else pref) for i, x in enumerate(out)]
    return out, Fn * pref

def recompute(Tvec):
    Fn0 = ev.ComputeFn()
    if job.get("nodes"):                        # time-dependent: interpolate in the shift at each T
        z = np.load(job["nodes"])
        nodes = z["d"]
        out = []
        for i in range(9):
            if i % 3 == 0:
                out.append(z["v%d" % i][0]); continue
            T_MeV = out[i - i % 3] / ini.MeV_to_Kelvin
            spl = CubicSpline(nodes, z["v%d" % i], axis=0)
            d = np.array([dv(T) for T in T_MeV])
            assert d.max() <= nodes[-1] + 1e-12 and d.min() >= nodes[0] - 1e-12, (d.min(), d.max())
            out.append(np.array([spl(x)[k] for k, x in enumerate(d)]))
    else:
        out, Fn = weak_vectors(Tvec, frozen)
        info["tau_n"] = ini.tau_n * Fn0 / Fn
        if job.get("taufix"):
            out = [x if i % 3 == 0 else x * Fn0 / Fn for i, x in enumerate(out)]
            info["tau_n"] = ini.tau_n
        if job.get("l3"):
            out = [x if i % 3 == 0 else x * (1 + frozen)**-4 for i, x in enumerate(out)]
            info["tau_n"] = ini.tau_n * (1 + frozen)**4
        if job.get("save"):
            info["vectors"] = out
    return [interp1d(out[3 * j], out[3 * j + k], bounds_error=False, fill_value="extrapolate",
                     kind="quadratic") for j in range(3) for k in (1, 2)]
ntop.RecomputeWeakRates = recompute

# ---- nuclear responses -------------------------------------------------------------------------------
# K = d ln B / d ln m_q (m_q ~ v at fixed Lambda). Ka = d ln a_s / d ln m_q.
GROUPS = {
    # Flambaum & Wiringa, arXiv:0709.0077, table V, AV18+UIX; rate slopes k from Feng et al. 2609.18168 table I
    "FW": dict(d=-1.39, t=-1.44, h=-1.55, a=-1.08,
               np=("linear", -11.3),
               k={"dpHe3g": -4.84, "ddtp": -1.07, "He3dap": -0.597, "He3ntp": -0.326, "Li7paa": -0.152,
                  "taLi7g": -19.6, "He3aBe7g": -31.2}),
    # Berengut et al. 1301.1738 eqs. 4.1, 5.3 (no triton value printed: He3 value used)
    "CH": dict(d=-0.86, t=-0.94, h=-0.94, a=-0.55, np=("Ba", 2.3), k={}),
    # lattice pion-mass fits, Meyer & Meissner 2403.09325 eqs. 3.8, 3.9 (deuteron and singlet only)
    "LQ": dict(d=0.149 * 138.03 / 2 / 2.2245, t=0.0, h=0.0, a=0.0,
               np=("Ba", 3.762e-3 * 23.7 * 138.03 / 2), k={}),
}
B = dict(d=2.2246, t=8.482, h=7.718, a=28.296)
QDEF = {"npdg": ("d",), "dpHe3g": ("h", "-d"), "ddHe3n": ("h", "-d", "-d"), "ddtp": ("t", "-d", "-d"),
        "tpag": ("a", "-t"), "tdan": ("a", "-t", "-d"), "He3ntp": ("t", "-h"), "He3dap": ("a", "-h", "-d")}
KB_MEV_PER_GK = 0.08617333

if nuc == "K":                                  # scan of the deuteron response alone (R499)
    GROUPS["K"] = dict(d=job["KD"], t=0.0, h=0.0, a=0.0, k={},
                       np=("Ba", job.get("ka", 0.0)) if job.get("npmode", "b52") == "b52" else ("linear", 0.0))
if "bd" in job:                                 # B_D(v)/B_D from a table, at constant shift
    KD = (job["bd"] / 2.2246 - 1) / frozen
    GROUPS["T"] = dict(d=KD, t=0.0, h=0.0, a=0.0, k={}, np=("linear", 0.0))
    nuc = "T"
if nuc:
    g = GROUPS[nuc]
    only = job.get("only")                      # "bd", "as", "other"
    use_d = only in (None, "bd")
    use_o = only in (None, "other")
    use_a = only in (None, "as")

    def dq(name, d):                            # change of Q value in MeV
        tot = 0.0
        for x in QDEF.get(name, ()):
            sign, key = (-1, x[1:]) if x[0] == "-" else (1, x)
            if (key == "d" and use_d) or (key != "d" and use_o):
                tot += sign * B[key] * g[key] * d
        return tot

    def fac(name, d):                           # change of the forward rate
        if name == "npdg":
            kind, val = g["np"]
            if kind == "linear":
                return 1 + val * d if use_d else 1.0
            return ((1 + g["d"] * d if use_d else 1.0)**2.5) * ((1 + val * d)**2 if use_a else 1.0)
        return 1 + g["k"].get(name, 0.0) * d if use_o else 1.0

    def common(name, d):                        # Lambda_QCD ~ v^x on thermonuclear rates
        if name == "npdg" and job.get("npfix"):
            return 1.0
        return (1 + d)**job.get("x", 0.0)

    def dv_T9(T):
        return dv(T * 1e-9 * KB_MEV_PER_GK)

    import PRyM.PRyM_nuclear_net63 as net63
    cls = net63.UpdateNuclearRates
    extra = {"He3aBe7g", "Be7nLi7p", "Li7paa", "taLi7g"}
    for name in set(QDEF) | set(g["k"]) | extra:
        f0, b0 = getattr(cls, name + "_frwrd"), getattr(cls, name + "_bkwrd")
        def make(name=name, f0=f0, b0=b0):
            def fw(self, T):
                return f0(self, T) * fac(name, dv_T9(T)) * common(name, dv_T9(T))
            def bw(self, T):
                d = dv_T9(T)
                mode = job.get("rev", "all")
                q = dq(name, d) if (mode == "all" or (mode == "npdg" and name == "npdg") or
                                    (mode == "others" and name != "npdg")) else 0.0
                return b0(self, T) * fac(name, d) * common(name, d) * np.exp(-q / (KB_MEV_PER_GK * T * 1e-9))
            return fw, bw
        fw, bw = make()
        setattr(cls, name + "_frwrd", fw); setattr(cls, name + "_bkwrd", bw)
    # initial equilibrium abundances at T = 1 MeV
    d1 = dv(1.0)
    for key, iso in (("d", "d"), ("t", "t"), ("h", "He3"), ("a", "a")):
        if (key == "d" and use_d) or (key != "d" and use_o):
            ini.NuclExcessMass[iso] -= 1000.0 * B[key] * g[key] * d1

import PRyM.PRyM_main as main
r = main.PRyMclass()
res = dict(job=job, Yp=float(r.YPBBN()), DH=float(r.DoH() * 1e5), Neff=float(r.Neff()),
           tau_n=info.get("tau_n"))
if "vectors" in info:
    np.savez(job["save"], **{"v%d" % i: x for i, x in enumerate(info["vectors"])})
json.dump(res, open(sys.argv[2], "w"))
