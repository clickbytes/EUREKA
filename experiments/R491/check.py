#!/usr/bin/env python3
"""R491: distance of a +1 % shift from published values; helium-only arithmetic. Inputs are typed in from the papers."""

# name: (shift in %, +err, -err), 68 %
rec = {
    "ACT DR6 P-ACT, CMB only": (-14.4, 6.0, 7.3),
    "ACT DR6 P-ACT-LB": (0.96, 0.60, 0.60),
    "ACT DR6 P-ACT-LBS": (0.63, 0.56, 0.56),
    "ACT DR6 P-ACT-LB, curvature": (2.2, 1.6, 1.6),
    "ACT DR6 P-ACT-LBS, curvature": (0.4, 1.3, 1.3),
    "SV P18+DESI DR1": (1.21, 0.63, 0.63),
    "SV P18+DESI+PanPlus, curvature": (1.88, 0.52, 0.52),
    "SV P18+PanPlus, no BAO": (-1.00, 1.09, 1.04),
    "Toda-Seto ACT+LB2S": (1.74, 0.65, 0.65),
    "Toda-Seto P-ACT+LB2S": (0.78, 0.47, 0.47),
    "SPT CMB-SPA+DESI DR2, curvature": (1.9, 1.0, 1.0),
    "Smith CMB-A+DESI+PP, CPL": (0.68, 0.70, 0.70),
    "Smith CMB-A+SDSS+PP, CPL": (-0.27, 0.91, 1.0),
    "World cup II CMB+BAO+SN": (0.56, 0.48, 0.48),
    "World cup II, curvature": (0.08, 0.72, 0.72),
    "World cup II, w0wa": (0.08, 0.69, 0.75),
    "World cup II, no ACT": (1.05, 0.61, 0.61),
    "BSW Planck+DES5YR, scalar": (-1.62, 1.0, 0.99),
    "BSW Planck+Union3, scalar": (-2.0, 1.4, 1.4),
}

def pull(value, up, down, target):
    """Signed distance of target from the value, in units of the error on that side."""
    return (target - value) / (up if target > value else down)

out = []
for name, (v, up, down) in rec.items():
    p1, p0 = pull(v, up, down, 1.0), pull(v, up, down, 0.0)
    out.append(name)
    print(f"{name:34s} +1%: {p1:+5.2f} sigma   zero: {p0:+5.2f} sigma")
above = {n for n, (v, u, d) in rec.items() if abs(pull(v, u, d, 1.0)) > 1.96}
assert above == {"ACT DR6 P-ACT, CMB only", "BSW Planck+DES5YR, scalar", "BSW Planck+Union3, scalar"}, above

# Feng et al. Table II: 1.0019 +- 0.0067
assert abs(0.19 - 0.67 + 0.48) < 1e-9 and abs(0.19 + 0.67 - 0.86) < 1e-9

# Helium only, linear: Yp(u) = Yp0 (1 + S u)
YP0 = 0.2467                                   # LBT paper V, standard BBN
slopes = {"Feng": (0.2243 - 0.2528) / 0.04 / 0.2462,  # read from their Fig. 4
          "Burns": (0.2405 / 0.247 - 1) / 0.01,       # read from their Fig. 3
          "Meyer-Meissner": -1.20}                    # their eq. (6.1)
data = {"Aver 2015": (0.2449, 0.0040), "LBT 2026": (0.2458, 0.0013), "EMPRESS XV": (0.2402, 0.0040)}
for sname, S in slopes.items():
    for dname, (y, e) in data.items():
        c = 100 * (y / YP0 - 1) / S
        s = 100 * e / YP0 / abs(S)
        t = "  ".join(f"{x}%:{(x - c) / s:+.1f}s" for x in (1.0, 1.13, 1.34))
        print(f"{sname:15s} S={S:5.2f} {dname:11s} shift {c:+.2f} +- {s:.2f} %  95% [{c-1.96*s:+.2f},{c+1.96*s:+.2f}]  {t}")

S = slopes["Feng"]
c, s = 100 * (0.2458 / YP0 - 1) / S, 100 * 0.0013 / YP0 / abs(S)
assert 4.5 < (1.0 - c) / s < 5.1
S = -1.20
c, s = 100 * (0.2458 / YP0 - 1) / S, 100 * 0.0013 / YP0 / abs(S)
assert 1.4 < (1.0 - c) / s < 1.8
print("PASS R491")
