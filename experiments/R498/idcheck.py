"""T d/dT of the plasma's own entropy s(T, m(T)) against the denominator the driver uses (e+- and QED parts)."""
import os, sys, json, re
import numpy as np
sys.path.insert(0, os.getcwd())
ROOT = os.environ["R498_WORK"]
src = open(ROOT + "/drv/bbn.py").read()
src = src.split("# ---- weak rates")[0]
sys.argv = ["x", ROOT + "/idjob.json", "-"]
json.dump(dict(meb=1, dmdt=1, dv=0.01, ratio=ROOT + "/ratio_c0_1.16.json"), open(sys.argv[1], "w"))
exec(src)
ent = lambda T: (th.rho_e(T) + th.p_e(T)) / T + th.dPdT(T)
for T in (1.0, 0.5, 0.2, 0.1, 0.05):
    h = 2e-3 * T
    lhs = T * (ent(T + h) - ent(T - h)) / (2 * h)
    used = th.drho_e_dT(T) + T * th.d2PdT2(T)
    s_ = lambda x: 1 + dv(x)
    frozen_m = s_(T)**3
    print("T=%.2f  total T ds/dT %.6e  driver %.6e  ratio %.5f" % (T, lhs, used, used / lhs))
