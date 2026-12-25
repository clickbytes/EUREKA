"""R468: arithmetic for N4 against free fall toward the Sun. Pure Python; linear, massless, unscreened field.
Charges: Damour-Donoghue (arXiv:1007.2792) eqs. 64, 73-75; alpha_X = d_g + d_q Q_X with d_q = d_h - d_g."""
import math

def Qm(A, Z):  # eq. 73, F_A = 1
    return 0.093 - 0.036*A**(-1/3) - 0.020*((A-2*Z)/A)**2 - 1.4e-4*Z*(Z-1)/A**(4/3)
def Q(A, Z):   # eqs. 73+74+75: all fermion masses follow v
    return Qm(A, Z) + 0.0017*(A-2*Z)/A + 5.5e-4*Z/A
def mix(parts): return sum(w*q for w, q in parts)

# gate: Wagner et al. 2012 table 1 (Qm only)
for (A, Z), ref in (((9.012, 4), .07526), ((47.87, 22), .08267), ((26.98, 13), .08076), ((195.08, 78), .08526)):
    assert abs(Qm(A, Z)-ref) < 2e-4, (A, Z, Qm(A, Z), ref)

H = 0.048 - 0.0017 + 5.5e-4          # eq. 64: free proton + electron, no binding
He_lo, He_hi = 0.048 + 5.5e-4/2, Q(4.0026, 2)
el = {"Be": (9.012, 4), "Al": (26.98, 13), "Ti": (47.87, 22), "Fe": (55.85, 26), "Pt": (195.08, 78),
      "O": (16.0, 8), "Mg": (24.31, 12), "Si": (28.09, 14)}
q = {k: Q(*v) for k, v in el.items()}
q["SiO2"] = mix([(28.09/60.09, q["Si"]), (32.0/60.09, q["O"])])
q["MgO"] = mix([(24.31/40.31, q["Mg"]), (16.0/40.31, q["O"])])
q["H"], q["He"] = H, He_hi
q["Sun"] = mix([(.735, H), (.25, He_hi), (.015, q["O"])])
sun_lo = mix([(.735, H), (.25, He_lo), (.015, q["O"])])
q["Earth"] = mix([(.32, q["Fe"]), (.68, q["SiO2"])])
earth_mgo = mix([(.32, q["Fe"]), (.68, q["MgO"])])
q["Moon"] = q["SiO2"]
print("charges Q (dQ/d d_q):")
for k in ("H", "He", "Be", "Al", "Ti", "Fe", "Pt", "SiO2", "MgO", "Earth", "Moon", "Sun"):
    print("  %-6s %.5f" % (k, q[k]))
print("  Sun with He=%.4f: %.5f; Earth with MgO mantle: %.5f" % (He_lo, sun_lo, earth_mgo))

QE, QS = q["Earth"], q["Sun"]
beta, dq = 0.02, math.sqrt(2)*0.02
D = (1.5e-15 + 2*math.hypot(2.3e-15, 1.5e-15))/abs(Q(*el["Ti"])-Q(*el["Pt"]))
gmax = D/dq
print("N2 D=%.3e; d_q=%.4f; N4 bound %.2e; cancellation %.2e" % (D, dq, gmax, gmax/(.093*dq)))
assert abs(gmax/8.7e-11-1) < .01

# reading A: literal, d_g = -0.093 d_q
aE = dq*(QE-0.093)
etaA = abs(aE*dq*(q["Ti"]-q["Pt"]))
micro = 1.5e-15 + 2*math.hypot(2.3e-15, 1.5e-15)
print("A: alpha_E=%.3e, eta(Ti,Pt)=%.2e, over MICROSCOPE %.1e" % (aE, etaA, etaA/micro))

# reading B: d_g = -Q_E d_q
aS, aM = dq*(QS-QE), dq*(q["Moon"]-QE)
print("B: d_g=%.4e (Q_E=%.4f); alpha_Sun=%.3e; alpha_Moon=%.3e" % (-QE*dq, QE, aS, aM))
def lim(c, s): return abs(c) + 2*s
tests = []
for name, x, y, c, s in (("Be-Ti", "Be", "Ti", -3.1e-13, 4.7e-13), ("Be-Al", "Be", "Al", -5.2e-13, 4.0e-13)):
    pred = aS*dq*(q[x]-q[y])
    tests.append((name+" toward Sun", pred, lim(c, s)))
pred = aS*(0.0 - aM)
tests.append(("LLR Williams 2012", pred, lim(-.8e-13, 1.3e-13)))
tests.append(("LLR Viswanathan 2018", pred, lim(-3.8e-14, 7.1e-14)))
# Lange et al. 2021: mu coupling to the Sun's potential
tests.append(("clocks, Sun potential", 0.952*dq*aS, lim(7e-8, 45e-8)))
for name, pred, L in tests:
    r = abs(pred)/L
    print("  %-22s predicted %+.2e  limit %.2e  over %.2e  beta_max %.2e (%.0f x below 0.02)"
          % (name, pred, L, r, beta/math.sqrt(r), math.sqrt(r)))
    assert r > 1
print("  Delta_phi needed (M) for Be-Ti: %.0f" % math.sqrt(abs(tests[0][1])/tests[0][2]))
# range of answers over He / mantle choices (Be-Ti)
for s in (sun_lo, QS):
    for e in (QE, earth_mgo):
        r = abs(dq*dq*(s-e)*(q["Be"]-q["Ti"]))/tests[0][2]
        print("  Sun %.4f Earth %.4f: eta over %.2e, coupling over %.0f" % (s, e, r, math.sqrt(r)))
print("eta Sun from Delta a: %.2e" % (-1.8e-15/5.9e-3))
print("largest mass with range >= 1 au: %.2e eV" % (1.973e-7/1.496e11))
print("PASS R468")
