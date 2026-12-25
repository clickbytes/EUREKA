"""R505: independent review of R503. Pure Python, stored numbers only (no PRyMordial needed). Prints PASS R505.
PAPER: values read here from the vector figures of arXiv:2402.08626v1 and v2, order +-0.01, +-0.02, +-0.1 (+ then -).
RUNS: PRyMordial runs of this review, {shift: [Yp, D/H x 1e5]}."""
import json, os
PAPER = {"v1": {"YP": [0.2524, 0.24103, 0.25788, 0.23512, 0.29726, 0.18207], "DoverH": [2.48212, 2.42995, 2.5114, 2.40132, 2.70391, 2.16231]}, "v2": {"YP": [0.24057, 0.25446, 0.2338, 0.26158, 0.18205, 0.32024], "DoverH": [2.41047, 2.50726, 2.36377, 2.55046, 2.06886, 2.98015]}}
RUNS = {
 "K0.1": {"0.01": [0.24006, 2.4056], "-0.01": [0.25379, 2.5147]},
 "K1": {"0.01": [0.24163, 2.3271], "-0.01": [0.25231, 2.598]},
 "Kneg": {"0.01": [0.22773, 3.0356], "-0.01": [0.26358, 1.9795]},
 "Ku": {"0.01": [0.24997, 1.9315], "-0.01": [0.24319, 3.125]},
 "all": {"0.01": [0.25033, 1.9159], "-0.01": [0.24267, 3.1562], "-0.02": [0.23766, 4.0685], "0.02": [0.25323, 1.478]},
 "all_nomass": {"0.01": [0.25033, 1.915], "-0.01": [0.24267, 3.1562]},
 "fwd2.5": {"0.01": [0.24005, 2.3486], "-0.01": [0.25375, 2.6064]},
 "nacre_std": {"-0.01": [0.25386, 2.5627], "0.01": [0.23979, 2.4709]},
 "np": {"0.01": [0.25032, 1.9143], "-0.01": [0.24268, 3.1563]},
 "old_all": {"0.01": [0.25033, 1.9159], "-0.01": [0.24267, 3.1562]},
 "old_std": {"0.01": [0.23987, 2.4133], "-0.01": [0.25395, 2.504]},
 "others": {"0.01": [0.23988, 2.4133], "-0.01": [0.25396, 2.5061]},
 "small_all": {"0.01": [0.25031, 1.9106], "-0.01": [0.24267, 3.1587]},
 "small_std": {"0.01": [0.23987, 2.4129], "-0.01": [0.25394, 2.5024]},
 "std_mass": {"0.01": [0.23988, 2.4134], "-0.01": [0.25396, 2.506]},
 "std_nomass": {"0.01": [0.23987, 2.4133], "-0.01": [0.25395, 2.504], "0.02": [0.23293, 2.3724], "0.1": [0.17994, 2.0659], "-0.02": [0.26107, 2.5526], "-0.1": [0.31971, 2.9813]},
 "v1_held": {"0.01": [0.25252, 2.4856], "-0.01": [0.24112, 2.4327], "0.02": [0.25798, 2.5123], "-0.02": [0.23522, 2.4036], "-0.1": [0.18217, 2.1603], "0.1": [0.29741, 2.7135]},
 "v1_held_all": {"0.01": [0.26273, 1.9733], "-0.01": [0.22962, 3.0727]},
 "zero_old": {"0": [0.24689, 2.4545]},
}
S0 = (0.24689, 2.4545)
def slope_run(t, i): return (RUNS[t]["0.01"][i] - RUNS[t]["-0.01"][i]) / .02 / S0[i]
def slope_paper(v, q, i): return (PAPER[v][q][0] - PAPER[v][q][1]) / .02 / S0[i]
def worst(t, v, q, i):
    keys = ("0.01", "-0.01", "0.02", "-0.02", "0.1", "-0.1")
    return max(abs(RUNS[t][k][i] - p) for k, p in zip(keys, PAPER[v][q]))

# v2: reverse rate at 2.22 MeV fits all six points; changed reverse does not
assert worst("std_nomass", "v2", "YP", 0) < .0023 and worst("std_nomass", "v2", "DoverH", 1) < .01
for t in ("std_nomass", "std_mass", "others", "nacre_std", "small_std", "old_std"):
    assert abs(slope_run(t, 0) - slope_paper("v2", "YP", 0)) < .1, t
    assert abs(slope_run(t, 1) - slope_paper("v2", "DoverH", 1)) < .16, t
for t in ("all", "all_nomass", "np", "Ku", "Kneg", "small_all", "old_all", "v1_held_all"):
    assert abs(slope_run(t, 1) - slope_paper("v2", "DoverH", 1)) > 19, t
    assert abs(slope_run(t, 0) - slope_paper("v2", "YP", 0)) > 4, t
# effective d ln B_D / d ln v in the reverse rate allowed by the D/H slope (B_D figure: 6.4)
k0, k1 = slope_run("std_mass", 1), slope_run("K0.1", 1)
keff = (slope_paper("v2", "DoverH", 1) - k0) / (k1 - k0) * .1
assert -.05 < keff < .1, keff
# B_D in the forward n+p rate (as B_D^2.5) does not fit either
assert abs(slope_run("fwd2.5", 1) - slope_paper("v2", "DoverH", 1)) > 3
# v1: reproduced by a held lifetime and the unchanged reverse rate
assert worst("v1_held", "v1", "YP", 0) < .0002 and worst("v1_held", "v1", "DoverH", 1) < .01
assert abs(slope_paper("v1", "YP", 0) - 2.305) < .02 and abs(slope_paper("v1", "DoverH", 1) - 1.06) < .03

# R503 defect: its data.json "paper_v1" is a copy of "paper_v2"
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R503", "data.json")
D = json.load(open(p))
dup = D.get("paper_v1") == D["paper_v2"]
def at(k, x): return min(D["paper_v2"][k], key=lambda q: abs(q[0] - x))[1]
for i, x in enumerate((.01, .02, .1)):          # this review's v2 reading agrees with R503's
    for j, s in enumerate(("pos", "neg")):
        for q in ("YP", "DoverH"):
            assert abs(at(q + "_" + s, x) - PAPER["v2"][q][2 * i + j]) < 2e-4
print("v2 slopes (Yp, D/H): paper %.2f %.2f; unchanged %.2f %.2f; changed %.2f %.2f; K_eff %.3f"
      % (slope_paper("v2", "YP", 0), slope_paper("v2", "DoverH", 1), slope_run("std_mass", 0), k0,
         slope_run("all", 0), slope_run("all", 1), keff))
print("v1 slopes: paper %.2f %.2f; lifetime held, reverse unchanged %.2f %.2f"
      % (slope_paper("v1", "YP", 0), slope_paper("v1", "DoverH", 1), slope_run("v1_held", 0), slope_run("v1_held", 1)))
if dup: print("note: R503/data.json paper_v1 equals paper_v2")
print("PASS R505")
