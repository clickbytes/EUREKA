"""R482: arithmetic behind the variant table. Pure Python. STO quotes are checked through `git show` only."""
import math, os, subprocess

def near(a, b, rel=0.03):
    assert abs(a - b) <= rel * abs(b), (a, b)

f_E, f_Sun, f_b = 0.081, 0.0533, 0.048          # R468, R463
N2, H0, N5 = 2.5e-12, 7.159e-11, 1.04e-16        # R448, R454
C = {"V0": 0.0, "V1": 2 / 7}

# portal: d ln Lambda = (2/9) d ln v, u = ln(v/Lambda)
near((2 / 9) / (1 - 2 / 9), 2 / 7, 1e-12)

beta = {k: math.sqrt(N2 / (2 * (c + f_E))) for k, c in C.items()}
near(beta["V0"], 3.93e-6); near(beta["V1"], 1.85e-6)

# drift ceiling |du/dt| <= K sqrt(Omega (1+w))  (R448 after review)
for k, K0, x0, th0 in (("V0", 4.87e-16, 4.07e-16, 0.065), ("V1", 2.29e-16, 1.91e-16, 0.30)):
    K = H0 * math.sqrt(3 * N2 / (2 * (C[k] + f_E)))
    near(K, K0); near(K * math.sqrt(0.7), x0); near((N5 / (K * math.sqrt(0.7))) ** 2, th0)
near((1e-16 / 4.07e-16) ** 2, 0.060); near((1e-16 / 1.91e-16) ** 2, 0.27)

# N4: beta = 0.02; N10 floor d > 0.026
near(0.02 / beta["V0"], 5.1e3); near(0.02 / beta["V1"], 1.08e4)
near((0.02 / beta["V0"]) ** 2, 2.6e7); near((0.02 / beta["V1"]) ** 2, 1.17e8)
near(0.026 / beta["V0"], 6.6e3); near(0.026 / beta["V1"], 1.4e4)
near(0.01 / beta["V0"], 2.5e3); near(0.01 / beta["V1"], 5.4e3)

# tuned point V3 (R475 review limits: 5e-5 hard, 3e-5 joint)
c3 = -f_E
near(f_Sun - f_E, -0.028, 0.02)
near(0.02 / 5e-5, 400); near(0.02 / 3e-5, 667); near(0.026 / 5e-5, 520)
Ks = 5e-5 * H0 * math.sqrt(3)
near(Ks, 6.2e-15); near(Ks * math.sqrt(0.7) / N5, 50); near((N5 / (Ks * math.sqrt(0.7))) ** 2, 4.0e-4)
# N12 at the lower edge, C = 0.25: peak coupling from R454 (u_pk = 2 * 1.49e-10)
b12 = math.sqrt(2 * 0.25 * 2 * 1.49e-10)
near(b12, 1.22e-5); assert b12 < 3e-5
near(6.62 * beta["V1"], b12); near(3.11 * beta["V0"], b12)
for k, lo, hi in (("V0", 9.7, 0.25), ("V1", 44, 1.14)):   # eta of amplitude over N2
    near((b12 / beta[k]) ** 2, lo)
near(0.50 ** 2, 0.25); near(1.07 ** 2, 1.14)

# induced mass coefficient mu = 3 C q Omega / Omega_m (R463)
Ob, Od, Om = 0.049, 0.266, 0.315
mu = lambda qb, qd, Cc=0.25: 3 * Cc * (qb * Ob + qd * Od) / Om
near(mu(f_b, 0), 0.006, 0.07); near(mu(2 / 7 + f_b, 0), 0.039); near(mu(2 / 7 + f_b, 2 / 7), 0.22)
assert -0.006 < mu(c3 + f_b, 0) < 0

# source charges relative to Earth (test by a second source)
near((0 + f_Sun) / f_E, 0.66); near((2 / 7 + f_Sun) / (2 / 7 + f_E), 0.92)
# G-dot reach (th:59: +-4.8e-15 per year)
near((0 + f_b) * N5, 5.0e-18); near((2 / 7 + f_b) * N5, 3.5e-17)

# L15 under thresholds (this note): d_g = (2/9) d_h
K_sto = f_E
K_v1 = (7 / 9) * (2 / 9 + (7 / 9) * f_E)
near(K_v1, 0.222)
near(math.sqrt(2 * K_sto / N2), 2.5e5); near(2.5e5 * math.sqrt(K_v1 / K_sto), 4.14e5)

# BBN factor over the recombination value (R469 / R463 column a)
near(1.32 / 0.985, 1.34); near(1.11 / 0.985, 1.13)
near(1.44 / 0.935, 1.54); near(1.15 / 0.935, 1.23)

repo = "/tmp/claude-1000/s/026766386837/scratchpad/stob"
H = "2fd8b9ec75b564a3c081f1747592bdf3994fca7c"
quotes = [
    ("docs/theory.md", 59, "It is the known limit on G in other words"),
    ("docs/theory.md", 128, "A consistent Higgs-only coupling gives d·Q_E"),
    ("docs/theory.md", 150, "At fixed high-energy couplings α would itself move"),
    ("docs/theory.md", 159, "That is the full price of a percent-level shift"),
    ("docs/theory.md", 169, "universal coupling tuned to about 3 × 10⁻⁸ (N4)"),
    ("docs/theory.md", 183, "universal coupling cancelled to about 2 × 10⁻⁸"),
    ("docs/bridges.md", 36, "d_g must cancel −0.093 (d_h − d_g)"),
    ("docs/bridges.md", 47, "G_N Λ²"),
    ("docs/bridges.md", 52, "treats v and Λ as independent"),
    ("proofs/quadratic_field.py", 17, "(Lambda_QCD fixed)"),
    ("proofs/trace_coupling.py", 29, "Higgs-only coupling d_g = 0"),
]
if os.path.isdir(repo):
    for path, line, text in quotes:
        body = subprocess.run(["git", "-C", repo, "show", f"{H}:{path}"], capture_output=True,
                              text=True, check=True).stdout.split("\n")
        assert text in body[line - 1], (path, line, text)
else:
    print("note: STO clone absent, quotes not rechecked")
print("PASS R482")
