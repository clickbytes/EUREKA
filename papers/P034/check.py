"""Run the R81 algebra and numerical controls used by P034."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
CHECKS = [
    ROOT / "experiments/R81/average_check.py",
    ROOT / "experiments/R81/average_rules_check.py",
    ROOT / "experiments/R81/sign_check.py",
]


def main():
    registry = json.loads((Path(__file__).parent / "registry.json").read_text())
    assert registry["paper"] == "P034" and len(registry["equations"]) == 5
    for script in CHECKS:
        result = subprocess.run([sys.executable, str(script)], cwd=ROOT, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(f"$ {sys.executable} {script.relative_to(ROOT)}")
        print(result.stdout, end="")
        if result.returncode:
            raise SystemExit(result.returncode)
    print("P034 registry: valid JSON; five final equations present")
    print("PASS P034 controls")


if __name__ == "__main__":
    main()
