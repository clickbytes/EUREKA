"""Run exact arm checks with assertions enabled."""
from pathlib import Path
import subprocess
import sys

if sys.flags.optimize:
    raise RuntimeError("Enable assertions")
for arm in ("recovery","parity","kernel","moment"):
    subprocess.run([sys.executable, Path(__file__).with_name(arm+".py")],check=True)
