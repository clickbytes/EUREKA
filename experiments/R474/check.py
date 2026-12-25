"""R474: unit conversions of published limits. Pure Python. beta = d ln(v/Lambda) / d(phi/M) = (d_h - d_g)/sqrt(2)."""
import math

# DD arXiv:1007.2792 eqs. 3-7: varphi = kappa*phi_can, kappa = sqrt(4 pi G); M = 1/sqrt(8 pi G).
G = 1.0
kappa, M = math.sqrt(4*math.pi*G), 1/math.sqrt(8*math.pi*G)
assert abs(kappa*M - 1/math.sqrt(2)) < 1e-12
beta = lambda dq: dq*kappa*M
dq_n4 = 0.02*math.sqrt(2)                      # same convention as R468 check.py
assert abs(beta(dq_n4) - 0.02) < 1e-12

# Bernus et al. arXiv:2301.01186: eqs. 33a, 33b (all d equal, d_e = 0), Table V at 99.5 %
cT = -1.2e-2 + 4.3e-5 + 2.7e-4
cG = -5.1e-2 - 1.5e-3 + 5.1e-4
aT, aG = 0.00 + 24.5e-6, 1.46e-5 + 12.0e-5     # |centre| + half-width
for name, a, c in (("alpha_T", aT, cT), ("alpha_G", aG, cG)):
    dq = a/abs(c)
    print("Bernus %s: coefficient %.4f, |d_h-d_g| <= %.2e, beta <= %.2e, 0.02 over by %.0f"
          % (name, c, dq, beta(dq), 0.02/beta(dq)))
    assert beta(dq) < 0.02

# Wagner 2012 sec. 4.1: D_mhat = d_g*(d_mhat-d_g) = (-0.3 +- 3.2)e-10; only if d_g = 0, so d_g* = 0.093 d
d = math.sqrt(3.5e-10/0.093)
print("Wagner D_mhat, special case d_g=0: d <= %.1e, beta <= %.1e" % (d, beta(d)))
# Hees 2018 Fig. 3, MICROSCOPE curve read by eye: log10|d_mhat-d_g| ~ -4.9 (one at a time)
h = 10**-4.9
print("Hees fig. 3: |d_mhat-d_g| ~ %.1e, beta ~ %.1e" % (h, beta(h)))
# cross-check of that reading: MICROSCOPE 2017, |eta| <= 2.7e-14, d_g=0, Q_E=0.081, dQ=0.0859-0.0826
h2 = math.sqrt(2.7e-14/(0.081*(0.0859-0.0826)))
assert abs(math.log10(h2/h)) < 0.2

# Clock couplings to the Sun potential: |k| = d_q*|alpha_Sun|, alpha_Sun = d_q*(Q_Sun-Q_E) when alpha_E = 0
dQ = 0.0810 - 0.0533                           # R468 charges (not from the clock papers)
for name, c, s in (("Peil 2013 k_q", 3.8e-6, 4.9e-6), ("Lange 2021 X_q", -21e-7, 23e-7)):
    dq = math.sqrt((abs(c)+2*s)/dQ)
    print("%s: |d_h-d_g| <= %.1e, beta <= %.1e" % (name, dq, beta(dq)))
    assert beta(dq) < 0.02

# R468 quantity at finite range: Sun-source force factor (1+r/lambda) exp(-r/lambda) at lambda = 1 au
f = 2*math.exp(-1)
print("factor at lambda=1 au: %.3f; beta limit weakens by %.2f; 5.6e-5 -> %.1e" % (f, f**-0.5, 5.6e-5*f**-0.5))
print("R468 beta 6e-5 = d_h-d_g %.1e" % (6e-5*math.sqrt(2)))
print("PASS R474")
