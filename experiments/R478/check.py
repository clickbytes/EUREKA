"""R478: independent redo of R473's (d_g, d_h) fit and range/energy/decay numbers. Pure Python.
Coordinates x = alpha_E*q, y = alpha_Sun*q (q = d_h - d_g): every eta is linear in one of them and
q^2 = (y - x)/(Q_Sun - Q_Earth)."""
import math

def Q(A, Z):  # DD eqs 73-75 with all mass couplings equal
    return (0.093 - 0.036/A**(1/3) - 0.020*((A-2*Z)/A)**2 - 1.4e-4*Z*(Z-1)/A**(4/3)
            + 0.0017*(A-2*Z)/A + 5.5e-4*Z/A)
Be, Al, Ti, Pt = Q(9.012, 4), Q(26.98, 13), Q(47.87, 22), Q(195.08, 78)
sil = (28.09*Q(28.09, 14) + 32*Q(16, 8))/60.09
QE, QM = 0.32*Q(55.85, 26) + 0.68*sil, sil
QS = 0.735*(0.048 - 0.0017 + 5.5e-4) + 0.25*Q(4.0026, 2) + 0.015*Q(16, 8)
D = QS - QE

# (central, sigma, dQ)
mic = (-1.5e-15, math.hypot(2.3e-15, 1.5e-15), Ti-Pt)
beti, beal = (-3.1e-13, 4.7e-13, Be-Ti), (-5.2e-13, 4.0e-13, Be-Al)
llrv, llrw = (-3.8e-14, 7.1e-14, QE-QM), (-0.8e-13, 1.3e-13, QE-QM)

def gauss(data):  # weighted mean and error of alpha*q
    w = sum((d[2]/d[1])**2 for d in data)
    return sum(d[0]*d[2]/d[1]**2 for d in data)/w, 1/math.sqrt(w)

def qmax(sun, dchi2=4.0):
    (x, sx), (y, sy) = gauss([mic]), gauss(sun)
    # u = q^2 = (y-x)/D is Gaussian; physical region u >= 0
    u, su = (y-x)/D, math.hypot(sx, sy)/abs(D)
    base = (min(u, 0.0)/su)**2 if u < 0 else 0.0
    return math.sqrt(u + su*math.sqrt(dchi2 + base)), u, su, x, y

res = {}
for name, sun in (("all V", [beti, beal, llrv]), ("all W", [beti, beal, llrw]),
                  ("MIC+BeTi", [beti]), ("MIC+LLR", [llrv])):
    q, u, su, x, y = qmax(sun)
    res[name] = q
    print("%-9s q^2 best=%+.2e +- %.2e  |d_q|max=%.3e  beta=%.3e" % (name, u, su, q, q/math.sqrt(2)))

# brute-force grid cross-check of "all V" in (d_g, q)
def chi2(g, q):
    s = ((g*q*mic[2]-mic[0])/mic[1])**2
    return s + sum((((g+q*D)*q*d[2]-d[0])/d[1])**2 for d in (beti, beal, llrv))
pts = []
for i in range(1, 801):
    q = i*1e-7
    # minimise over g on a fine grid around alpha_E*q = MICROSCOPE value
    c = min((chi2((mic[0]/mic[2] + k*0.02*mic[1]/abs(mic[2]))/q, q), k) for k in range(-200, 201))
    pts.append((q, c[0]))
best = min(c for _, c in pts + [(0, chi2(0, 0))])
grid = max(q for q, c in pts if c - best <= 4)
print("grid all V |d_q|max=%.3e" % grid)
assert abs(grid/res["all V"] - 1) < 0.01

lim = lambda d: (abs(d[0]) + 2*d[1])/abs(d[2])
box = math.sqrt((lim(mic) + min(map(lim, (beti, beal, llrv))))/abs(D))
print("hard limits |d_q|max=%.3e beta=%.3e" % (box, box/math.sqrt(2)))
assert abs(box/math.sqrt(2) - 5.4e-5) < 1e-6 and abs(res["all V"]/math.sqrt(2) - 3.1e-5) < 1e-6
# degenerate line: q = 0 is allowed for any d_g
print("chi2 on q=0 (any d_g): %.2f" % chi2(1.0, 0.0))

# range and decay width
HBARC, HBAR, YR, AU, C = 1.97327e-7, 6.582e-16, 3.156e7, 1.496e11, 2.998e8
q1 = HBARC/AU
hrec = 67.4/977.8e9*math.sqrt(0.315*1101**3 + 9.1e-5*1101**4)*HBAR/YR
print("hbar c/AU=%.3e eV; H_rec=%.2e eV, range %.1e AU; top mass range %.1e AU" % (q1, hrec, q1/hrec, q1/(0.1*HBAR/YR)))
for t in (3.7e5, 8.2e8):
    print("tau=%.1e yr: Gamma*AU/c=%.1e" % (t, AU/C/(t*YR)))

# N10 floor scales with the shift: d > k*Delta
k = 1/math.sqrt(6*(0.315*1101**3/(0.315*1101**3+9.1e-5*1101**4))*(0.315-0.0493)/0.315*0.038)
for b in (box/math.sqrt(2), res["all V"]/math.sqrt(2)):
    print("beta=%.2e: max shift %.2e (x%.1f of N7 2.3e-6)" % (b, b/k, b/k/2.3e-6))

# decay-product bath for R473's own toy L=(mu/2) phi chi^2 (order of magnitude, perturbative)
rho_dm0, m = 9.8e-12, hrec
for tau, a in ((3.7e5, 1/1101), (8.2e8, 1/8)):
    mu2 = 32*math.pi*m*HBAR/(tau*YR)
    p, rho = m/2*a, 0.038*rho_dm0*a     # decay at scale factor a, then radiation
    Pi = mu2*(rho/p)/p/q1**2            # |Pi| = mu^2 n/(E q^2) for q >> p
    phi = 0.01*2.435e27/0.026
    print("tau=%.1e: |Pi_medium|/q^2=%.0e; mu*phi_rec/m^2=%.0e; occupation n/p^3=%.0e"
          % (tau, Pi/q1**2, math.sqrt(mu2)*phi/m**2, rho/p/p**3))
    assert Pi/q1**2 > 1
print("PASS R478")
