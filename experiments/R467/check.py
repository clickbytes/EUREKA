import pathlib, re
r = pathlib.Path(__file__).resolve().parents[2]
ids = set(re.findall(r"E-(\d{3})", r.joinpath("experiments/R467/SUMMARY-PL.md").read_text()))
ev = r.joinpath("FINDINGS/EVIDENCE.md").read_text()
missing = [i for i in ids if "E-" + i not in ev]
assert not missing, missing
print("PASS R467", len(ids), "evidence IDs cited")
