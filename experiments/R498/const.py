"""Constant shifts: derivatives per response, and finite shifts."""
import json, math
from pool import run, ROOT
ALL = dict(mew=1, meb=1, gf=1, qslope=2.05)
RESP = {"np_q187": dict(qslope=1.87), "np_q205": dict(qslope=2.05), "np_q249": dict(qslope=2.49),
        "me_weak": dict(mew=1), "me_plasma": dict(meb=1), "gf": dict(gf=1),
        "weak_all_q187": dict(ALL, qslope=1.87), "weak_all_q205": ALL, "weak_all_q249": dict(ALL, qslope=2.49),
        "weak_all_taufix": dict(ALL, taufix=1)}
for g in ("FW", "CH", "LQ"):
    for o in ("bd", "as", "other"):
        if g == "FW" and o == "as": continue
        if g == "LQ" and o == "other": continue
        RESP["%s_%s" % (g, o)] = dict(nuc=g, only=o)
    RESP[g + "_nuc"] = dict(nuc=g)
    for q in (187, 205, 249):
        RESP["total_%s_q%d" % (g, q)] = dict(ALL, qslope=q / 100, nuc=g)
jobs = {}
for rates in ("primat", "nacre"):
    jobs["std_%s" % rates] = dict(rates=rates)
    for name, spec in RESP.items():
        if rates == "nacre" and not name.startswith("total"): continue
        for s, d in (("p", 0.01), ("m", -0.01)):
            jobs["%s_%s_%s" % (name, rates, s)] = dict(spec, dv=d, rates=rates)
res = run(jobs, "const")
out = {"std": {r: {k: res["std_" + r][k] for k in ("Yp", "DH", "Neff")} for r in ("primat", "nacre")}, "slopes": {}}
for rates in ("primat", "nacre"):
    for name in RESP:
        if name + "_%s_p" % rates not in res: continue
        p, m = res["%s_%s_p" % (name, rates)], res["%s_%s_m" % (name, rates)]
        dl = math.log(1.01 / 0.99)
        e = {"Yp": math.log(p["Yp"] / m["Yp"]) / dl, "DH": math.log(p["DH"] / m["DH"]) / dl}
        if p.get("tau_n"): e["tau"] = math.log(p["tau_n"] / m["tau_n"]) / dl
        out["slopes"][name if rates == "primat" else name + "_nacre"] = e
json.dump(out, open(ROOT + "/const.json", "w"), indent=1)
print(json.dumps(out["std"]))
for k, v in out["slopes"].items():
    print("%-24s " % k + " ".join("%s=%+.3f" % i for i in v.items()))
