"""R470: independent recomputation of R468. Charges: Damour-Donoghue 1007.2792 eqs. 64, 73-75 (F_A=1)."""
import math

def rest(A, Z):   # eq. 64 / 74 / 75
    return 0.048 + 0.0017*(A-2*Z)/A + 5.5e-4*Z/A
def bind(A, Z):   # eq. 58 (= eq. 73 minus 0.048)
    return 0.045 - 0.036/A**(1/3) - 0.020*((A-2*Z)/A)**2 - 1.4e-4*Z*(Z-1)/A**(4/3)

M = dict(H=(1.00794, 1), He=(4.0026, 2), Be=(9.012, 4), O=(16.0, 8), Al=(26.98, 13),
         Si=(28.09, 14), Ti=(47.87, 22), Fe=(55.85, 26), Pt=(195.08, 78))

def charges(k=1.0, he_bind=True):
    q = {n: rest(*v) + (0 if n == "H" else k*bind(*v)) for n, v in M.items()}
    if not he_bind:
        q["He"] = rest(*M["He"])
    sio2 = (28.09*q["Si"] + 32.0*q["O"])/60.09
    q["Earth"] = 0.32*q["Fe"] + 0.68*sio2
    q["Moon"] = sio2
    q["Sun"] = 0.735*q["H"] + 0.25*q["He"] + 0.015*q["O"]
    return q

q = charges()
for n in ("H", "He", "Be", "Al", "Ti", "Fe", "Pt", "Earth", "Moon", "Sun"):
    print("Q %-5s %.4f" % (n, q[n]))

beta = 0.02
dq = math.sqrt(2)*beta
lim = lambda c, s: abs(c) + 2*s
MIC = lim(1.5e-15, math.hypot(2.3e-15, 1.5e-15))
BT, BA = lim(3.1e-13, 4.7e-13), lim(5.2e-13, 4.0e-13)
W, V = lim(0.8e-13, 1.3e-13), lim(3.8e-14, 7.1e-14)

# the text's N4 number
D = MIC/abs(q["Ti"]-q["Pt"])
print("N4 bound %.2e" % (D/dq))
assert abs(D/dq/8.7e-11 - 1) < 0.02

# reading A
qp = q["Earth"] - 0.093
etaA = abs(dq*qp*dq*(q["Ti"]-q["Pt"]))
print("Q'_E %.4f; literal reading over MICROSCOPE %.2e" % (qp, etaA/MIC))

def factors(q, dq):
    aS = dq*(q["Sun"]-q["Earth"])
    aM = dq*(q["Moon"]-q["Earth"])
    return {"Be-Ti": abs(aS*dq*(q["Be"]-q["Ti"]))/BT,
            "Be-Al": abs(aS*dq*(q["Be"]-q["Al"]))/BA,
            "LLR W": abs(aS*aM)/W,
            "LLR V": abs(aS*aM)/V}

for name, f in factors(q, dq).items():
    print("%-6s over in eta %.2e; beta_max %.1e" % (name, f, beta/math.sqrt(f)))
    assert f > 1e4
print("Delta_phi=0.1:", "%.1e" % factors(q, 10*dq)["Be-Ti"])
print("N10 floor beta=0.026: Be-Ti over %.1e" % factors(q, math.sqrt(2)*0.026)["Be-Ti"])

# robustness: helium without binding; binding sensitivity scaled by k (k=0: none at all)
print("He unbound:", "%.2e" % factors(charges(he_bind=False), dq)["Be-Ti"])
for k in (0.0, 0.3, 1.0, 2.0):
    f = factors(charges(k), dq)
    print("binding x %.1f: " % k + ", ".join("%s %.1e" % i for i in f.items()))
    assert f["Be-Ti"] > 10
# Q_Sun - Q_Earth wrong by a factor: eta is linear in it
print("factor needed to rescue Be-Ti: %.0f" % factors(q, dq)["Be-Ti"])
print("range 1 au <-> %.2e eV; range for m=3e-29 eV: %.1e au" % (1.973e-7/1.496e11, 1.973e-7/3e-29/1.496e11))
print("PASS R470")
