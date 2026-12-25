"""R479: does the INPOP19a dilaton fit (arXiv:2301.01186) limit x = d_h - d_g? Pure Python."""
import math

# eqs. 33a, 33b with d_e = 0, d_mhat = d_dm = d_me = d_h
cT = -1.2e-2 + 4.3e-5 + 2.7e-4
cG = -5.1e-2 - 1.5e-3 + 5.1e-4
c0 = 9.3e-2 - 1.4e-4                      # eq. 15: alpha_0 = d_g + c0*x (f constant)

# Table V at 99.5 %: |centre| + half-width
max0 = (1.01 + 23.7)*1e-5
maxT = 24.5e-6
maxG = (1.46 + 12.0)*1e-5

# beta = 0.02 per reduced Planck mass; choose d_g so that the gaseous bodies (Sun) are uncharged
x = 0.02*math.sqrt(2)
aT, aG = cT*x, cG*x
a0 = -aG
dg = a0 - c0*x

# eq. 28: (1+delta_A)(1+delta_T+delta_AT) with alpha_total = a0 + alpha_body
def factor(bodyT, sourceA):
    aTt = {"tel": aT, "gas": aG}[bodyT]
    aAs = {"tel": aT, "gas": aG}[sourceA]
    d = lambda u: a0*u/(1+a0**2)
    return (1+a0**2)*(1+d(aAs))*(1+d(aTt)+aAs*aTt/(1+a0**2))

sun = [factor(t, "gas") for t in ("tel", "gas")]
split = abs(sun[0]-sun[1])
gm1 = -2*a0**2/(1+a0**2)
tt = factor("tel", "tel") - 1
print("x=%.4f d_g=%.3e alpha0=%.3e alphaT=%.3e alphaG=%.3e" % (x, dg, a0, aT, aG))
print("Sun pull, rocky minus gaseous: %.1e; gamma-1 = %.1e (Cassini (2.1+-2.3)e-5)" % (split, gm1))
print("rocky-rocky excess %.1e, times Earth/Sun mass %.1e" % (tt, tt*3e-6))
print("over the Table V marginals: alpha0 x%.0f, alphaT x%.0f, alphaG x%.0f" % (a0/max0, abs(aT)/maxT, abs(aG)/maxG))
assert split < 1e-11 and abs(gm1) < 2.3e-5
assert a0/max0 > 5 and abs(aT)/maxT > 10 and abs(aG)/maxG > 10
# gamma alone (2 sigma, lower side) on this line: alpha0 = -cG*x
xmax = math.sqrt((2*2.3e-5-2.1e-5)/2)/abs(cG)
print("gamma-only limit on this line: x <= %.3f, beta <= %.3f" % (xmax, xmax/math.sqrt(2)))
assert xmax/math.sqrt(2) > 0.02
# the note's arithmetic (correct as arithmetic, not as a limit)
for a, c in ((maxT, cT), (maxG, cG)):
    print("marginal/coefficient: x %.2e, beta %.2e" % (a/abs(c), a/abs(c)/math.sqrt(2)))
# normalisation: phi_DD = sqrt(4 pi G) phi_can, M = 1/sqrt(8 pi G)
assert abs(math.sqrt(4*math.pi)/math.sqrt(8*math.pi) - 1/math.sqrt(2)) < 1e-12
print("PASS R479")
