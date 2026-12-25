"""Three-way merge by words. Usage: wordmerge.py REPO BASE THEIRS (ours = work tree). Stops on any conflict."""
import re, subprocess, sys, tempfile
from pathlib import Path
repo, base, theirs = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
git = lambda *a: subprocess.check_output(["git", "-C", str(repo), *a])
def tok(s): return "\n".join(t.replace("\n", "\x01") for t in re.findall(r"\n|[^\S\n]+|\w+|[^\w\s]", s)) + "\n"
def untok(s): return s[:-1].replace("\n", "").replace("\x01", "\n")
for f in git("diff", "--name-only", base, theirs).decode().split():
    texts = [(repo/f).read_text("utf-8"), git("show", f"{base}:{f}").decode(), git("show", f"{theirs}:{f}").decode()]
    assert all(untok(tok(t)) == t for t in texts), f
    with tempfile.TemporaryDirectory() as d:
        ps = [Path(d)/n for n in "oba"]
        for p, t in zip(ps, texts): p.write_text(tok(t), "utf-8")
        r = subprocess.run(["git", "merge-file", "-p", *map(str, ps)], capture_output=True)
    if r.returncode: sys.exit(f"CONFLICT {f}: {r.returncode}\n" + r.stdout.decode()[:0])
    (repo/f).write_text(untok(r.stdout.decode()), "utf-8")
print("merged")
