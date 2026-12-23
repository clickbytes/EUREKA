"""Replay the five source and kinematics review targets."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
for target in range(1, 6):
    subprocess.run([sys.executable, str(Path(__file__).with_name(f'F{target:02d}.py'))], check=True, cwd=ROOT)
print('PASS R204 five source and kinematics targets')
