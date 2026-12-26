"""Independent arithmetic for the restricted N1–N3 design audit."""
from math import exp, hypot, isclose


def charge(a, z):
    asym = (a - 2*z)/a
    return (.093 - .036/a**(1/3) - .020*asym**2
            - .00014*z*(z-1)/a**(4/3) + .0017*asym + .00055*z/a)


ti, pt = charge(47.9, 22), charge(195.1, 78)
eta = (1.5 + 2*hypot(2.3, 1.5))*1e-15
d = eta / abs(ti - pt)
surface = d * 6.96e-10
assert isclose(d, 2.5e-12, rel_tol=.025)
assert surface/2 < 9e-22 and 1e-8/(surface/2) > 1e13
print("N1 elemental Ti-Pt, envelope, slope, surface", ti-pt, eta, d, surface)
print("Grid amplitude <, design floor factor >", surface/2, 1e-8/(surface/2))
print("Unit gain one cm scale, 2.6e-19 printed cost factor",
      d*1.09e-18, 2.6e-19/(d*1.09e-18))
# Translate the orbital slope only after fixing the exterior shape.
for u in (0, 1, 2):
    # At r = r_orbit, u = r_orbit/lambda. Pure inverse at u = 0.
    assert (1+u)*exp(-u) <= 1
print("Conditional transfer arithmetic only. No fitted clock sensitivity.")

# Independent mass-fraction calculation at the nominal A values of review-source.
outer = .90*ti + .06*charge(27, 13) + .04*charge(50.9, 23)
inner = .90*pt + .10*charge(102.9, 45)
alloy = eta/abs(outer-inner)
x = 7090/6371
finite = alloy*6.96e-10/2 * exp(x)/(1+x)
assert isclose(outer-inner, -.00285078033412, rel_tol=1e-10)
assert 1.22925e-21 < finite < 1.229257e-21
print("Alloy proxy difference, price, inverse grid, nominal finite grid",
      outer-inner, alloy, alloy*6.96e-10/2, finite)
assert surface/8 < 2.147e-22
print("Necessary unit log-gain cost for guaranteed two-box separation <", surface/8)
