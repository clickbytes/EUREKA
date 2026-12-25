"""R352: exact bookkeeping of ratio sensitivities, predicted drifts, break-even, consistency.
Inputs are quoted numbers (see sources.md). The check tests arithmetic and algebra, not the physics."""
from fractions import Fraction as F
from math import sqrt

s = F(48, 1000)          # quark part of the proton mass (R346)
kCs = F(2, 1000)         # Cs quark coefficient (R346)
KSr = F(6, 100)          # Flambaum-Dzuba 0805.0462: 2q/omega0
KCs = F(283, 100)        # as used in R346

# exponents (Lambda, m_q, m_e, alpha) of each frequency; each must have mass dimension 1
def nuc(Kq, Ka):  return (1 - Kq, Kq, F(0), Ka)                  # f_Th, strange term set to 0
Sr  = (F(0), F(0), F(1), 2 + KSr)
# proton mass ~ Lambda^(1-s) m_q^s
Cs  = (-(1 - s) - kCs, -s + kCs, F(2), 2 + KCs)
vib = (-(1 - s) / 2, -s / 2, F(3, 2), F(2))                      # m_e alpha^2 sqrt(m_e/M)
def drift(num, den):      # coefficients of (u, a) in d ln(num/den); Yukawas fixed: m_q, m_e follow v
    e = [x - y for x, y in zip(num, den)]
    assert e[0] + e[1] + e[2] == 0      # dimensionless
    return (e[1] + e[2], e[3])          # u = d ln(v/Lambda)
for x in (Sr, Cs, vib, nuc(F(8600), F(5900))):
    assert x[0] + x[1] + x[2] == 1
assert drift(Cs, Sr) == (1 - s + kCs, KCs - KSr) == (F(954, 1000), F(277, 100))
assert drift(vib, Sr) == ((1 - s) / 2, -KSr)
Kq, Ka = F(8600), F(5900)
assert drift(nuc(Kq, Ka), Sr) == (Kq - 1, Ka - 2 - KSr)          # the -1 is the electron mass
assert drift(nuc(F(1), Ka), Sr)[0] == 0                          # cancellation: blind to u
assert drift(Sr, Sr) == (0, 0)                                   # optical/optical: m_e cancels
ratio = drift(Cs, Sr)[0] / drift(vib, Sr)[0]
assert ratio == 2 * (1 + kCs / (1 - s))                          # no nuclear-clock input

# negative control: forgetting the electron mass would not let K_q = 1 cancel
def wrong(Kq): return Kq
assert wrong(F(1)) != drift(nuc(F(1), Ka), Sr)[0]
# negative control: the Lambda coefficient -7 K with m_q coefficient +1.5 K is not dimensionally consistent
assert F(-7) + F(3, 2) != 1          # coefficients of Lambda and m_q must add to 1
assert F(79, 10) - F(3, 2) != 1      # same for their eq. (30)

# K_q from the relation K_q = 1.45 (K_alpha - 1)
rel = lambda ka: F(145, 100) * (ka - 1)
kq_new, kq_old = rel(F(5900)), rel(F(-8200))
assert kq_new > 0 > kq_old and abs(kq_old + 11890) < 2

# F02 largest drifts at the present bound
cases = {"alpha fixed": (1.04e-16, 0.0), "Higgs portal": (1.02e-16, 0.00238), "gluon": (1.07e-16, -0.0031)}
print("F02 per year")
for name, (u, c) in cases.items():
    out = []
    for lab, K, A in (("Th K=8.6e3", float(kq_new), 5900), ("Th K=-1.19e4", float(kq_old), -8200),
                      ("Th K=1.5e5", 1.5e5, 5900)):
        out.append((lab, abs((K - 1) + (A - 2.06) * c) * u))
    out.append(("Cs/Sr", abs(0.954 + 2.77 * c) * u))
    out.append(("vib/Sr", abs(0.476 - 0.06 * c) * u))
    print(name, {k: f"{v:.3g}" for k, v in out})

# F03 break-even (central value zero, 2 sigma)
ub = 1.04e-16
print("F03: |K|, sigma_D per yr, years for two points of 1.4e-13 each")
for K in (1, 100, 8600, 11890, 1.5e5):
    sd = K * ub / 2
    print(K, f"{sd:.3g}", f"{sqrt(2) * 1.4e-13 / sd:.3g}")
slope = (abs(2e-14) + 2 * 4e-14) * 365.25          # Th/Yb+ 23 h slope, per year
for K in (1e4, 1.5e5):
    print("23 h slope gives u <", f"{slope / K:.2g}", "at K", K)

# F04
assert 5900 / 2300 < 3                             # K_alpha alone: below 3 sigma even with perfect data
u0, su0 = 3.2e-17, 3.5e-17                          # u from E3/Cs (R348, alpha fixed)
def need(n, f, s1=0.0):
    """One formula, as in NOTES: |D/K - u0| > n sqrt(su0^2 + f^2 u0^2 + s1^2); s1 = sigma_D/|K|."""
    w = n * sqrt(su0**2 + (f * u0) ** 2 + s1**2)
    return (u0 - w, u0 + w)
for n, f in ((3, 0.0), (5, 0.0), (3, 0.39), (5, 0.15)):
    print("F04 n,f", n, f, ["%.3g" % x for x in need(n, f)])
lo, hi = need(3, 0.39)
assert abs(lo + 8.0e-17) < 2e-18 and abs(hi - 1.44e-16) < 2e-18
# null thorium against a nonzero u: possible only if n f < 1
null = lambda n, f, u: u > n * abs(f * u)
assert null(2, 0.39, 1e-16) and not null(3, 0.39, 1e-16)
lo, hi = need(3, 0.0)
print("D_Th window at K=8600, 3 sigma:", f"{8599*lo:.3g}", f"{8599*hi:.3g}")
# molecules: KRb 1 sigma on d ln mu is 1.0e-14; in u divide by 1 - s
short = (1.0e-14 / float(1 - s)) / (ub / 5)
assert 450 < short < 550
# N6 alpha floor = |K_alpha| a / |K_q|
floor = lambda ka, kq: abs(ka) * 3.2e-18 / abs(kq)
assert abs(floor(8200, 11900) - 2.2e-18) < 1e-19 and floor(5900, 11900) < floor(8200, 11900)
assert abs(floor(5900, float(kq_new)) - 2.2e-18) < 1e-19
assert 2.01 < 2 * (1 + F(9, 1000) / (1 - s)) < 2.03
print("molecular sigma for 5 sigma at the bound:", f"{0.476*ub/5:.3g}")
# A26: every "Old" passage occurs exactly once in STO (skipped if the submodule is absent)
from pathlib import Path
here = Path(__file__).resolve().parent
sto = here.parents[1] / "related/SPECIAL-THEORY-OF-OBJECTIVITY/docs"
part = (here / "NOTES.md").read_text().split("## Proposed correction A26")[1].split("### Other places")[0]
if sto.is_dir():
    n_old = 0
    for sec in part.split("\n### ")[1:]:
        text = (sto / sec.split(",")[0].split("/")[1]).read_text()
        for chunk in sec.split("Old:\n> ")[1:]:
            old = chunk.split("\n")[0]
            assert text.count(old) == 1, old
            n_old += 1
    assert n_old == 9
    print("A26 old passages found:", n_old)
# A26 patches: exist, apply where stated, and their old lines occur in the text they are meant for
import io, re, subprocess, tarfile, tempfile
exp = here.parent
git_dir = sto.parent
if sto.is_dir():
    stack = [exp / "R347/common.patch", exp / "R347/local.patch", exp / "R350/c5.patch", exp / "R350/choices.patch"]
    full, alone = here / "a26.patch", here / "a26-common.patch"
    files = sorted({f for p in stack + [full, alone] for f in re.findall(r"^\+\+\+ b/(.+)$", p.read_text(), re.M)})
    blob = subprocess.run(["git", "archive", "--format=tar", "27f8d868", "--", *files],
                          cwd=git_dir, check=True, capture_output=True).stdout
    with tempfile.TemporaryDirectory(prefix="r352-") as tmp:
        with tarfile.open(fileobj=io.BytesIO(blob)) as t:
            t.extractall(tmp, filter="data")
        git = lambda *a: subprocess.run(["git", *a], cwd=tmp, capture_output=True).returncode
        assert git("init", "-q") == 0

        def old_lines_present(patch):
            cur, n = None, 0
            for line in patch.read_text().split("\n"):
                if line.startswith("--- a/"):
                    cur = (Path(tmp) / line[6:]).read_text().split("\n")
                elif line.startswith("-") and not line.startswith("---"):
                    assert line[1:] in cur, (patch.name, line[:80])
                    n += 1
            return n

        assert git("apply", str(stack[0])) == 0
        assert old_lines_present(alone) > 0 and git("apply", "--check", str(alone)) == 0
        assert git("apply", "--check", str(full)) != 0          # negative control: needs c5.patch first
        for p in stack[1:]:
            assert git("apply", str(p)) == 0
        assert old_lines_present(full) > 0 and git("apply", str(full)) == 0
    print("A26 patches apply")
print("PASS R352")
