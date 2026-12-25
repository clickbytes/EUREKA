"""R509 check. Pure Python: re-runs the analysis on the stored runs, checks the baseline against R507."""
import json, os, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from analyze import analyse, base_runs, QS
R = json.load(open(os.path.join(H, "results.json")))
B, sha = base_runs()
assert sha == R["baseline_sha256"], "R507 results.json changed"
new = json.loads(json.dumps(analyse(R["runs"])))
assert new == R["analysis"]
assert len(R["runs"]) == 468
# fixed-density rows reproduce the R507 pass lists and constant-shift ranges
old = {(w["c"], w["C"], w["helium"], w["rates"], w["counting"], w["he"]): [q for q in QS if w["inputs"][q]["passes"]]
       for w in B["analysis"]["quadratic"] if w["counting"] != "envelope"}
for w in new["quadratic"]:
    if w["baryon"] == "fixed":
        assert w["passing"] == old[(w["c"], w["C"], w["helium"], w["rates"], w["counting"], w["he"])], w
oc = {(w["counting"], w["he"], w["rates"], w["helium"]): w["ranges_pct"] for w in B["analysis"]["constant_shift"]
      if w["response"] == "central" and w["as_exponent"] == 2}
for w in new["constant_shift"]:
    if w["slope"] == 0:
        o = oc[(w["counting"], w["he"], w["rates"], w["helium"])]
        for k, v in w["ranges_pct"].items():
            assert v["any_input"] == o[k]["any_input"] and v["all_inputs"] == o[k]["all_inputs"]
e = new["interpolation_error_max_Yp_DH"]
assert new["interpolation_tests"] == 84 and e[0] < 5e-5 and e[1] < 0.008, e
print("interpolation error (Yp, D/H 1e-5):", e)
print("PASS R509")
