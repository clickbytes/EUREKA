"""R190. Exact controls on prescribed paths, with no numerical quadrature."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left - right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. x = theta/theta_ref, a,b,c are calibrated reference frequencies.
x, x0, x1, scale, a, b, c, T = sp.symbols("x x0 x1 scale a b c T", positive=True)
i, j, k = sp.symbols("i j k", real=True)
A, B, C = a*x**i, b*x**j, c*x**k
rate = A/B
equal(rate.subs(x, x1)/rate.subs(x, x0), (x1/x0)**(i-j))
equal(x*rate.diff(x)/rate, i-j)
equal(rate.subs(i, j), a/b)
equal((A/B)/(C/B), A/C)
equal((a*scale**i)*(x/scale)**i, A)  # change reference temperature
alpha, E0, h = sp.symbols("alpha E0 h", positive=True)  # 0 < alpha <= 1
qA, qB = sp.symbols("qA qB", positive=True)
energy = E0*x**(8*alpha/(2*alpha-3))  # R189 balanced endpoints only
equal((qA*energy/h)/(qB*energy/h), qA/qB)
equal(x*energy.diff(x)/energy, 8*alpha/(2*alpha-3))

# F02. Integrate with s=tau/T on [0,1]. Counts, complete cycles and
# angular phase modulo 2*pi are different ideal records.
s, d = sp.symbols("s d", real=True)


def mean(expr):
    return sp.integrate(sp.expand(expr), (s, 0, 1))


profile = 1+d*s*(1-s)
equal(profile.subs(s, 0), 1)
equal(profile.subs(s, 1), 1)
equal(T*mean(A)/(T*mean(B)), rate)  # uniform temperature
equal(2*sp.pi*T*mean(A), 2*sp.pi*T*A)
pulse = profile.subs(d, 1)
NA, NB, NC = T*a*mean(pulse**2), T*b*mean(pulse), T*c*mean(pulse**3)
equal(NA, T*a*41/30)
equal(NB, T*b*7/6)
equal(NC, T*c*45/28)
R = (b/a)*NA/NB
Z = (b/c)*NC/NB
equal(R, sp.Rational(41, 35))
equal(R, mean(pulse*(pulse/mean(pulse))))  # positive B weighting
equal(R-mean(pulse), sp.Rational(1, 210))
# Unit reference rates, T=1 second. Both counters complete one cycle.
equal(sp.floor(NA.subs({a: 1, T: 1})), 1)
equal(sp.floor(NB.subs({b: 1, T: 1})), 1)
equal(sp.Mod(2*sp.pi*sp.Rational(41, 30), 2*sp.pi), 2*sp.pi*sp.Rational(11, 30))

# F03. Matching ramp integrals cancel when only the plateau times change.
t, gamma, F, low, high = sp.symbols("t gamma F low high", positive=True)
count = F+t*low+(T/2-t)*high  # F includes all three ramps
equal(count.subs(t, 3*T/8)-count.subs(t, T/8), T*(low-high)/4)
equal(count.subs(low, high).diff(t), 0)
# Constant path gamma >= 1. Lab limits and the integration measure both change.
lab = sp.symbols("lab", real=True)
equal(sp.integrate(a*pulse.subs(s, lab/(gamma*T))**2/gamma,
                   (lab, 0, gamma*T)), NA)

# For x=1+s, gamma=1+x varies. Treating proper rates as lab rates
# weights the k_A=1, k_B=0 ratio by gamma instead of cancelling it.
ramp = 1+s
lab_weight = 1+ramp
equal(mean(ramp), sp.Rational(3, 2))
equal(mean(ramp*lab_weight)/mean(lab_weight), sp.Rational(23, 15))
equal(mean((ramp/lab_weight)*lab_weight), mean(ramp))

# F04. Hold each of the three smooth ramp shapes fixed, each of duration eps.
eps, ra, rb, L, H, l, u = sp.symbols("eps ra rb L H l u", positive=True)
# L,H are B rates at the two band edges; l,u are local A/B ratios.
nA = eps*ra+t*L*l+(T-3*eps-t)*H*u
nB = eps*rb+t*L+(T-3*eps-t)*H
ratio = nA/nB
equal(ratio.diff(t), (L*(l-ratio)-H*(u-ratio))/nB)
equal(sp.limit(ratio.subs(t, T-3*eps), eps, 0, dir="+"), l)
equal(sp.limit(ratio.subs(t, 0), eps, 0, dir="+"), u)
equal(ratio.subs({u: l, ra: l*rb}), l)  # singleton band or equal exponents
# Monotone profiles with the same endpoints still have different timings.
equal(mean(1+s), sp.Rational(3, 2))
equal(mean(1+s**2), sp.Rational(4, 3))

# F05. For (i,j,k)=(2,1,3) the Jensen gap is a B-weighted variance.
equal(Z, sp.Rational(135, 98))
equal(Z-R**2, mean(pulse*(pulse-R)**2)/mean(pulse))
equal(Z-R**2, sp.Rational(13, 2450))
Y = sp.symbols("Y", positive=True)
equal((Y**k).diff(Y, 2), k*(k-1)*Y**(k-2))
equal((x**(i-j))**((k-j)/(i-j)), x**(k-j))  # i != j
equal(mean(x**3)/mean(x)-(mean(x**2)/mean(x))**2, 0)  # uniform
# With only two exponents the pulse ratios coincide with those of x=R.
for exponents in [(2, 1, 1), (2, 1, 2), (1, 1, 2), (2, 2, 2)]:
    first, ref, third = exponents
    for degree in (first, third):
        equal(mean(pulse**degree)/mean(pulse**ref), R**(degree-ref))
# An affine law can hide a nonconstant history even with known endpoints.
# |s(1-s)(2s-1)| <= 1/4, so all three normalized rates stay positive.
swing = 1+s*(1-s)*(2*s-1)
for law in (x, (1+x)/2, (1+2*x)/3):
    sampled = law.subs(x, swing)
    equal(sampled.subs(s, 0), 1)
    equal(sampled.subs(s, 1), 1)
    equal(mean(sampled), 1)
require(swing.subs(s, sp.Rational(3, 4)) > 1)
# Visual control. For |d| <= 4/5 the sinusoidal profile is positive.
# A,B,C exponents 0,1,2 versus an alternative affine C response.
wave = 1+d*sp.sin(2*sp.pi*s)
X_wave = mean(sp.S.One)/mean(wave)
Y_wave = mean(wave**2)/mean(wave)
Y_affine = mean((1+wave)/2)/mean(wave)
equal(X_wave, 1)
equal(Y_wave, 1+d**2/2)
equal(Y_affine, 1)
equal(X_wave.subs(d, sp.S.Half), 1)
equal(Y_wave.subs(d, sp.S.Half), sp.Rational(9, 8))
equal(Y_affine.subs(d, sp.S.Half), 1)

print("R190 F01–F05: calibration, counts, dwell bounds, power test and affine ambiguity PASS")
