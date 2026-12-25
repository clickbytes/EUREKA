"""u(T)/u(after e+- annihilation) from experiments/R486 (imported read-only)."""
import os, sys, json
sys.path.insert(0, os.environ.get("R486_DIR", "experiments/R486"))
from quadratic_medium import annihilation_ratio
from pool import ROOT
T = [30 * (0.005 / 30)**(i / 300) for i in range(301)]
for c, tag in ((0.0, "c0"), (2 / 7, "c27")):
    for C in (0.25, 0.3, 0.92, 1.16):
        r = annihilation_ratio(c, C, T)
        json.dump(dict(T=T, r=r), open(ROOT + "/ratio_%s_%s.json" % (tag, C), "w"))
        at = lambda x: r[min(range(301), key=lambda i: abs(T[i] - x))]
        print(tag, C, "max %.2f" % max(r), "min %.2f" % min(r), " ".join("%g:%.3f" % (x, at(x)) for x in (10, 1, 0.8, 0.1, 0.07, 0.03, 0.01, 0.005)))
