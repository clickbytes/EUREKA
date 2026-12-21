"""Time separate CLI processes with identical frozen input and compare answers."""
import json
import platform
import subprocess
import sys
import tempfile
import time
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def invoke(db, *args):
    return subprocess.check_output(
        [sys.executable, "tools/batch.py", "--db", db, *args], cwd=ROOT, text=True)


def measure(db, name, workers, hits):
    invoke(db, "create", name, "B01", "P001/F02", "--expand")
    start = time.perf_counter()
    output = invoke(db, "run", name, "--workers", str(workers))
    elapsed = time.perf_counter() - start
    counts = json.loads(output.splitlines()[0])
    if counts != {"computed": 5 - hits, "cached": hits}:
        raise AssertionError(counts)
    report = json.loads(invoke(db, "export", name))
    print(name, round(elapsed, 4), "seconds", counts, report["inputs"]["plan_sha"])
    if len(report["jobs"]) != 5 or any(j["state"] != "review" for j in report["jobs"]):
        raise AssertionError("Incomplete batch")
    return {j["operation"]: j["history"][-1]["payload"] for j in report["jobs"]}


if __name__ == "__main__":
    print(platform.python_version(), "SymPy", version("sympy"), platform.machine())
    with tempfile.TemporaryDirectory() as folder:
        serial = measure(Path(folder) / "one.db", "serial", 1, 0)
        shared = Path(folder) / "three.db"
        parallel = measure(shared, "parallel", 3, 0)
        cached = measure(shared, "replay", 3, 5)
        if serial != parallel or parallel != cached:
            raise AssertionError("Results diverged")
        print("PASS identical answers")
