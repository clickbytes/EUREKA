"""Entry point for the complete R81/P034 local verification suite."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
result = subprocess.run([sys.executable, str(ROOT / "papers/P034/check.py")], cwd=ROOT)
raise SystemExit(result.returncode)
