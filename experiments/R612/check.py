"""R612 arithmetic. Pure Python, no network. Inputs are printed values (sources in NOTES.md)."""
import math
import sys

fails = 0


def check(name, ok, detail=""):
    global fails
    fails += 0 if ok else 1
    print(f"{'ok  ' if ok else 'FAIL'} {name} {detail}".rstrip())


# u* from the text's row H8: 0.42 % at Omega_K >= -0.0031; Omega_Lambda of Planck 2018 + BAO.
OL = 0.6889
lower = 0.0007 - 2 * 0.0019
check("H8 2-sigma lower limit", round(lower, 4) == -0.0031, f"{lower:+.4f}")
USTAR = 0.0042 * OL / 0.0031
check("u* recovered", abs(USTAR - 0.938) < 0.01, f"u*={USTAR:.3f} (row H3: 0.938)")
USTAR = 0.938
h8 = USTAR * 0.0031 / OL
check("H8 0.42 % reproduced", round(100 * h8, 2) == 0.42, f"{100 * h8:.3f} %")

# id, class, 1000*Omega_K, +err, -err, Omega_m (None: Omega_DE = 0.69 assumed),
# expected distance toward open space in standard errors, expected H8 bound in % (None: no closed value at 2 sigma)
ROWS = [
    ("Planck18+BAO",        "LCDM",  0.7, 1.9, 1.9, None,   0.37, 0.42),
    ("DESI-DR2 CMB only",   "LCDM", -10.7, 6.4, 5.3, 0.354, -1.67, 3.04),
    ("P-ACT-LB",            "LCDM",  1.9, 1.5, 1.5, None,   1.27, 0.15),
    ("SPT-3G+DESI",         "LCDM",  4.0, 2.0, 2.0, None,   2.00, None),
    ("SPT+ACT+DESI",        "LCDM",  5.1, 1.7, 1.7, None,   3.00, None),
    ("CMB-SPA+DESI",        "LCDM",  2.7, 1.2, 1.2, None,   2.25, None),
    ("DESI+CMB",            "LCDM",  2.3, 1.1, 1.1, 0.3034, 2.09, None),
    ("DESI+CMB+Dovekie",    "LCDM",  2.2, 1.0, 1.0, 0.3050, 2.20, None),
    ("DESI Lya+CMB",        "LCDM",  2.1, 1.1, 1.1, 0.3038, 1.91, 0.01),
    ("DESI alone",          "w0wa", -2.0, 56., 56., 0.357,  -0.04, 16.58),
    ("DESI+CMB+Pantheon+",  "w0wa",  1.1, 1.3, 1.3, 0.3117, 0.85, 0.20),
    ("DESI+CMB+Union3",     "w0wa",  0.6, 1.3, 1.3, 0.3273, 0.46, 0.28),
    ("DESI+CMB+DESY5",      "w0wa",  0.8, 1.3, 1.3, 0.3193, 0.62, 0.25),
    ("DESI1.5+CMB",         "w0wa",  0.1, 1.5, 1.7, None,   0.06, 0.45),
    ("thawing field (conv)", "thaw", 3.29, 1.35, 1.53, None,  2.15, None),   # corrected after review: was 3.4 +1.8/-1.6
    ("P-ACT-LB",            "me",   -3.1, 3.7, 3.7, None,  -0.84, 1.43),
    ("P-ACT-LBS",           "me",    0.8, 3.2, 3.6, None,   0.22, 0.87),
    ("SPT-3G+DESI",         "me",    0.4, 3.1, 3.1, None,   0.13, 0.79),
    ("CMB-SPA+DESI",        "me",   -1.8, 2.5, 2.5, None,  -0.72, 0.92),
    ("CMB+DESI",            "me",   -1.3, 2.9, 2.9, None,  -0.45, 0.97),
    ("SPA+DESI",            "me",   -1.7, 2.8, 2.8, None,  -0.61, 0.99),
    ("CMB+DESI+Dovekie",    "me",    1.5, 2.5, 2.5, None,   0.60, 0.48),
    ("SPA+DESI+Dovekie",    "me",    1.1, 2.6, 2.6, None,   0.42, 0.56),
]

res = {}
for name, cls, c, ep, em, om, exp_d, exp_b in ROWS:
    d = c / (em if c > 0 else ep)
    lo = (c - 2 * em) / 1000
    ode = 0.69 if om is None else 1 - om - c / 1000
    if name == "Planck18+BAO":
        ode = OL
    bound = 100 * USTAR * (-lo) / ode if lo < 0 else None
    res[(name, cls)] = (d, bound)
    ok = abs(d - exp_d) < 0.006 and (
        (bound is None) == (exp_b is None) and (bound is None or abs(bound - exp_b) < 0.006))
    btxt = "none closed at 2 sigma" if bound is None else f"{bound:.3f} %"
    check(f"[{cls}] {name}:", ok, f"distance {d:+.2f} SE, H8 bound {btxt}")

fading = [v[0] for k, v in res.items() if k[1] in ("w0wa", "thaw")]
check("K1 no fading-dark-energy fit reaches 3 SE", max(fading) < 3, f"max {max(fading):.2f}")
best = max(v[0] for v in res.values())
check("K1 only constant-Lambda fit reaches 3 SE", round(best, 2) == 3.00, f"max {best:.2f}")

# Thawing conversion: Omega_K0 = (Omega_Ki/Omega_ri) Omega_r0 (1+z_i)^2; z_i=1100 is assumed.
h = 0.6785
or0 = 4.18e-5 / h**2
for x, exp in ((7.3, 3.29), (3.0, 1.35), (3.4, 1.53)):
    v = x * 1e-6 / 0.2440 * or0 * 1101**2 * 1000
    check("thawing conversion", abs(v - exp) < 0.01, f"1e6*Omega_Ki={x} -> 1e3*Omega_K0={v:.2f}")
# Review M1: the input text's upper error +3.9 is not what the source prints (+3.0); it converts to 1.76, the old "+1.8".
v39 = 3.9e-6 / 0.2440 * or0 * 1101**2 * 1000
check("misquoted upper error +3.9 would convert to 1.76 (source prints +3.0 -> 1.35)", abs(v39 - 1.76) < 0.01, f"{v39:.2f}")
# The conversion depends on the assumed initial redshift through Omega_m0 (review): centre 3.09 / 3.30 / 3.51.
for om0, zi1, exp in ((0.30, 1066, 3.09), (0.31, 1102, 3.30), (0.32, 1137, 3.51)):
    v = 7.3e-6 / 0.2440 * or0 * zi1**2 * 1000
    check(f"conversion at 1+z_i={zi1} (Omega_m0={om0})", abs(v - exp) < 0.03, f"{v:.2f}; the ratio to its error does not move")

# K2: chi^2 penalty of thawing (never below -1) against w0wa, flat space, DESI table III.
thaw, cpl = (-2.9, -6.9, -13.2), (-10.7, -17.4, -21.0)
pen = [round(a - b, 1) for a, b in zip(thaw, cpl)]
check("K2 thawing penalty (flat)", pen == [7.8, 10.5, 7.8], f"delta chi2 {pen}; not nested, no sigma")

# K1 future data: DESI 2016 forecast errors (1e-3) against today's central values.
for sig in (1.1, 0.9, 0.7):
    a, b = 3.29 / sig, 1.1 / sig
    reaches = a >= 3
    check(f"forecast sigma={sig}", (reaches == (sig < 1.1)) and b < 3,
          f"need 1e3*Omega_K>={3 * sig:.1f}; thawing-proxy centre gives {a:.2f} SE ({'reaches' if reaches else 'just below'} 3), w0wa centre {b:.1f} SE")

# Cosmic-variance floor.
# Corrected after review: 1.5e-5 is the one-sigma cosmic-variance noise; the source adopts about 1e-4 as the floor.
noise, floor = 1.5e-5, 1.0e-4
fb = 100 * USTAR * floor / 0.69
check("floor: H8 value at |Omega_K|=1e-4", abs(fb - 0.0136) < 0.0005, f"{fb:.4f} %")
check("floor is about seven times the one-sigma noise", 6 < floor / noise < 7, f"{floor / noise:.1f}")
check("floor below best forecast", floor < 0.7e-3, f"best forecast error is {0.7e-3 / floor:.0f} times the floor")

# Negative control: the text's central error instead of its 2-sigma limit must not return u*.
bad = 0.0042 * OL / 0.0019
check("negative control rejects 1-sigma input", abs(bad - 0.938) > 0.1, f"u*={bad:.3f}")

print("PASS R612" if fails == 0 else f"FAILED R612 ({fails})")
sys.exit(1 if fails else 0)
