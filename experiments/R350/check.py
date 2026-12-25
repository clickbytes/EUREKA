"""R350: both patches apply to the reduced STO copy, and the numbers in the new text follow."""
import io, math, pathlib, re, subprocess, sys, tarfile, tempfile

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STO = ROOT / "related" / "SPECIAL-THEORY-OF-OBJECTIVITY"
PIN = "27f8d868ed16cc121bd908dd641cb5859611d6a4"
R347 = ROOT / "experiments" / "R347"
BASE = [R347 / "common.patch", R347 / "local.patch"]
C5, CH = HERE / "c5.patch", HERE / "choices.patch"


def run(*args, cwd, ok=True):
    p = subprocess.run(args, cwd=cwd, capture_output=True)
    assert (p.returncode == 0) == ok, (args, p.stderr.decode()[:500])
    return p.stdout


files = sorted({f for p in BASE + [C5, CH] for f in re.findall(r"^\+\+\+ b/(.+)$", p.read_text(), re.M)})
blob = run("git", "archive", "--format=tar", PIN, "--", *files, "proofs", cwd=STO)

with tempfile.TemporaryDirectory(prefix="r350-") as tmp:
    def tree(name, patches):
        d = pathlib.Path(tmp) / name
        d.mkdir()
        with tarfile.open(fileobj=io.BytesIO(blob)) as t:
            t.extractall(d, filter="data")
        run("git", "init", "-q", cwd=d)
        for p in BASE + patches:
            run("git", "apply", str(p), cwd=d)
        return d

    base = tree("base", [])
    one = tree("one", [CH, C5])
    tree("two", [C5, CH])                                   # either order
    run("git", "apply", "--check", str(C5), cwd=one, ok=False)   # negative control: not twice

    read = lambda d, f: (d / f).read_text()
    for f, old in (("docs/theory.md", "4 × 10⁻⁸"), ("docs/summary.md", "4 × 10⁻⁸"),
                   ("docs/bridges.md", "1.2 × 10⁻¹⁰"), ("proofs/core_numbers.py", "about 4e-8")):
        assert old in read(base, f) and old not in read(one, f), (f, old)

    sys.path.insert(0, str(one / "proofs"))
    import core_numbers as cn

    D, _ = cn.n2_bound_on_Dq()
    g, c = cn.n4_tuning(0.02, 1.0)
    assert f"{g:.1e}" == "8.7e-11" and f"{c:.1e}" == "3.3e-08"
    assert f"{cn.n4_tuning(0.02, 0.1)[1]:.1e}" == "3.3e-10"
    dmin = cn.n10_min_coupling()
    assert f"{cn.n4_tuning(1e-2, 1e-2 / dmin)[1]:.0e}" == "2e-08"
    # negative control: without the sqrt 2 the old printed numbers come back
    old = D / 0.02, D / 0.02 / (0.093 * 0.02)
    assert f"{old[0]:.1e}" == "1.2e-10" and round(old[1] * 1e8) == 7
    # DD's unit: kappa^2 = 4 pi G and M^2 = 1/(8 pi G), so 1/kappa = sqrt 2 M
    G = 1.0
    assert math.isclose(1 / math.sqrt(4 * math.pi * G), math.sqrt(2) / math.sqrt(8 * math.pi * G))

    # C8: the lunar figure halved; C11: 0.24 % per ln(v/Lambda) is N1's 0.19 % per ln v
    assert (-5.0 / 2, 9.6 / 2) == (-2.5, 4.8)
    assert round(0.0024 * 7 / 9, 4) == 0.0019

    # C6 against N9: at the Oklo epoch (z about 0.14) the longest-lived field is below 4e-9
    om = cn.OMEGA_M
    age = lambda z: 2 / (3 * math.sqrt(1 - om)) * math.asinh(math.sqrt((1 - om) / om) * (1 + z) ** -1.5)
    hubble_years = 9.78e9 / 0.674                          # flat LCDM, h = 0.674
    lookback = (age(0) - age(0.14)) * hubble_years
    assert 1.6e9 < lookback < 2.0e9
    amp = 1e-2 * (1.14 / (1 + cn.Z_REC)) ** 1.5 * math.exp(-age(0.14) * hubble_years / 8.3e8 / 2)
    assert amp < 4e-9 / 10, amp

print("PASS R350")
