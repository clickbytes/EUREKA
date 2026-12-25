"""R507 check. Pure Python; reads results.json and analyze.py beside it. Re-runs the analysis on the stored
abundances, compares it with the stored analysis and tests the inputs and shortcuts."""
import json, os, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from analyze import analyse, PAIR
R = json.load(open(os.path.join(H, "results.json")))

def same(a, b, path=""):
    if isinstance(a, dict):
        assert a.keys() == b.keys(), path
        for k in a: same(a[k], b[k], path + "/" + k)
    elif isinstance(a, list):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)): same(x, y, path + "/%d" % i)
    elif isinstance(a, float):
        assert abs(a - b) <= 2e-6 + 1e-9 * abs(a), (path, a, b)
    else:
        assert a == b, (path, a, b)

new = json.loads(json.dumps(analyse(R)))
same(new, R["analysis"])
assert abs(R["standard"]["primat"]["Yp"] - 0.24689) < 3e-5 and abs(R["standard"]["primat"]["DH"] - 2.456) < 4e-3
# 1301.1738 eqs. 5.1, 5.2 reproduce eq. 5.3 and give the values used
K3 = lambda kd, ka: 0.12 * ka + 1.41 * kd
K4 = lambda kd, ka: 0.037 * ka + 0.74 * kd
assert abs(K3(-0.86, 2.3) + 0.94) < 0.01 and abs(K4(-0.86, 2.3) + 0.55) < 0.01
for n, three, four in (("W", -2.81, -1.39), ("KSW", -1.91, -0.82)):
    assert abs(K3(*PAIR[n]) - three) < 0.01 and abs(K4(*PAIR[n]) - four) < 0.01
e = new["shortcut_errors_max_Yp_DH_n"]
assert e["grid_vs_direct"][0] < 3e-4 and e["grid_vs_direct"][1] < 0.02
assert e["additivity_vs_direct"][0] < 6e-4 and e["additivity_vs_direct"][1] < 0.06 and e["additivity_vs_direct"][2] > 0
print("shortcut errors (Yp, D/H 1e-5, n):", e)
print("PASS R507")
