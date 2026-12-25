"""R484: both question files exist, match in length, and say nothing was sent."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "correspondence"
FILES = {
    "QUESTIONS-FOR-LATER.md": "nothing has been sent",
    "PYTANIA-NA-POZNIEJ.md": "nic nie zostało wysłane",
}

counts = []
for name, statement in FILES.items():
    path = ROOT / name
    assert path.is_file(), name
    text = path.read_text(encoding="utf-8")
    assert statement in text.lower(), f"{name}: status missing"
    assert "@" not in text, f"{name}: contains @"
    numbers = [int(n) for n in re.findall(r"^## (\d+)\. ", text, re.M)]
    assert numbers == list(range(1, len(numbers) + 1)), f"{name}: numbering"
    assert 1 <= len(numbers) <= 7, f"{name}: {len(numbers)} questions"
    for link in re.findall(r"\]\(([^)#]+)\)", text):
        assert (ROOT / link).exists(), f"{name}: broken link {link}"
    counts.append(len(numbers))
assert counts[0] == counts[1], counts
print("PASS R484")
