"""R347 F01-F03: the patches apply to the pinned STO commit and the quoted old text is there."""
import io, json, math, pathlib, re, subprocess, sys, tarfile, tempfile

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
STO = HERE.parents[1] / "related" / "SPECIAL-THEORY-OF-OBJECTIVITY"
PIN = "27f8d868ed16cc121bd908dd641cb5859611d6a4"


def run(*args, cwd, ok=True):
    p = subprocess.run(args, cwd=cwd, capture_output=True)
    assert (p.returncode == 0) == ok, (args, p.stderr.decode()[:500])
    return p.stdout


def touched(patch):
    return re.findall(r"^\+\+\+ b/(.+)$", (HERE / patch).read_text(), re.M)


files = sorted({f for p in ("common.patch", "global.patch", "local.patch") for f in touched(p)})
# never the whole tree: only the patched files, proofs and tests
blob = run("git", "archive", "--format=tar", PIN, "--", *files, "proofs", "tests", cwd=STO)

with tempfile.TemporaryDirectory(prefix="r347-") as tmp:
    trees = {}
    for name in ("pinned", "global", "local"):
        d = pathlib.Path(tmp) / name
        d.mkdir()
        with tarfile.open(fileobj=io.BytesIO(blob)) as t:
            t.extractall(d, filter="data")
        run("git", "init", "-q", cwd=d)
        trees[name] = d

    listing = (HERE / "LIST.md").read_text()
    place, count, pairs = None, 0, []
    for line in listing.splitlines():
        m = re.match(r"- At `(.+):(\d+)`", line)
        if m:
            place = m.group(1), int(m.group(2))
        m = re.match(r"  - (Old|New): (\".*\")$", line)
        if not m:
            continue
        text = json.loads(m.group(2))
        if m.group(1) == "New":
            pairs.append((place[0], text))
            continue
        src = (trees["pinned"] / place[0]).read_text()
        assert text in src, (place, text[:60])
        starts = [src[:i.start()].count("\n") + 1 for i in re.finditer(re.escape(text), src)]
        assert place[1] in starts, (place, starts)
        count += 1
    assert count > 90, count

    for form in ("global", "local"):
        d = trees[form]
        for patch in ("common.patch", form + ".patch"):
            run("git", "apply", "--check", str(HERE / patch), cwd=d)
            run("git", "apply", str(HERE / patch), cwd=d)
        # negative control: a patch that is already applied must not apply again
        run("git", "apply", "--check", str(HERE / "common.patch"), cwd=d, ok=False)

    # every new sentence listed is in at least one patched tree
    for f, new in pairs:
        if new.startswith("CLOCK_E3"):
            new = "CLOCK_E3_CS_DRIFT = (-3.1e-17, 3.4e-17)"
        assert any(new in (trees[k] / f).read_text() for k in trees if k != "pinned"), (f, new[:60])

    # numbers, with the patched STO programs (need sympy only)
    sys.path.insert(0, str(trees["global"] / "proofs"))
    import core_numbers as cn
    import quadratic_field as qf

    x = cn.drift_bound()
    assert math.isclose(x, (3.1 + 2 * 3.4) * 1e-17 / 0.954) and round(x * 1e16, 2) == 1.04
    assert round((8 + 2 * 36) * 1e-18 / 0.952 * 1e17, 1) == 8.4          # control: the old input gives the old number
    eps = cn.n6_ratio_precision()
    assert round(cn.n6_drift_bound(eps, 1.0) / x, 1) == 2.4
    assert round(x / cn.n6_alpha_floor()) == 47
    assert round(cn.n7_max_shift(x, cn.n7_h_rec()) * 1e6, 1) == 2.3
    assert round(cn.n8_required_decay_index(1e-2, x), 2) == 1.26
    lo, hi = qf.window(qf.XI_FREE)
    assert round(lo * 1e30, 1) == 7.4 and round(hi * 1e29, 1) == 5.1
    assert qf.window(8.5) is not None and qf.window(8.6) is None
    assert math.log10(qf.window(1.0)[1] / qf.window(1.0)[0]) > 1            # the prediction that now fails at xi = 1

    # no superseded phrase or number is left in the patched files
    old_all = ["38 times below", "2.9 and 1.3 times", "3.9 times weaker", 'about 3 years', "8 to 15 months",
               "9.3·10⁻³⁰", "9·10⁻³⁰", "none for ξ ≥ 7", "ends O6 as stated", "rule out O6", "falsifier in one table",
               "What is refutable", "- Fluids give a negative", " Fluids give a negative residual (Avelino", "negative for fluids (",
               "open spatial geometry", "Ω_K ≥ 0", "every clock ratio", "all clock ratios", "seen only where",
               "has a refutable form", "has its refutable form", "recorded as open", "for any matter: by an identity",
               "With the 1.04e-16 bound it holds", "factor 197", "0.22 of the bound", "p ≥ 1.29", "2.4 × 10⁻⁴"]
    old_docs = ["8.4 × 10⁻¹⁷", "about 2 × 10⁻⁶ since", "above about 2 × 10⁻⁶"]
    old_form = ["open choice", "one open", "form is **open**", "holds is **open**", "open (the author's choice)", "Until it is made",
                "remains the author's", "The decision is the author's", "not decided", "not adopted", "belongs to the author",
                "until the author chooses"]
    for form in ("global", "local"):
        for f in files:
            text = (trees[form] / f).read_text()
            bad = list(old_all)
            if f.endswith(".md"):
                bad += old_docs
                if f != "docs/bridges.md":
                    bad += old_form
            for phrase in bad:
                assert phrase not in text, (form, f, phrase)
    assert "8.4 × 10⁻¹⁷" in (trees["pinned"] / "docs/theory.md").read_text()      # control: the scan can fail

    # the identity behind the closed-space sentence: a^3 R = 6 d(a^2 a')/dt + 6 a (k - a'^2)
    import sympy as sp
    t, k = sp.symbols("t k")
    a = sp.Function("a")(t)
    R = 6 * (a.diff(t, 2) / a + a.diff(t) ** 2 / a ** 2 + k / a ** 2)
    assert sp.simplify(a ** 3 * R - 6 * sp.diff(a ** 2 * a.diff(t), t) - 6 * a * (k - a.diff(t) ** 2)) == 0

print("quotations checked:", count)
print("PASS R347")
