"""R190. Exact controls on prescribed paths, with no numerical quadrature."""

from itertools import permutations

import sympy as sp


def equal(left, right):
    error = sp.simplify(left - right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. x = theta/theta_ref, nuA, nuB and nuC denote reference frequencies.
x, x0, x1, scale, nuA, nuB, nuC, T = sp.symbols("x x0 x1 scale nuA nuB nuC T", positive=True)
i, j, k = sp.symbols("i j k", real=True)
A, B, C = nuA*x**i, nuB*x**j, nuC*x**k
rate = A/B
equal(rate.subs(x, x1)/rate.subs(x, x0), (x1/x0)**(i-j))
equal(x*rate.diff(x)/rate, i-j)
equal(rate.subs(i, j), nuA/nuB)
equal((A/B)/(C/B), A/C)
equal((nuA*scale**i)*(x/scale)**i, A)  # change reference temperature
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
NA, NB, NC = T*nuA*mean(pulse**2), T*nuB*mean(pulse), T*nuC*mean(pulse**3)
equal(NA, T*nuA*41/30)
equal(NB, T*nuB*7/6)
equal(NC, T*nuC*45/28)
X = (nuB/nuA)*NA/NB
Y = (nuB/nuC)*NC/NB
equal(X, sp.Rational(41, 35))
equal(X, mean(pulse*(pulse/mean(pulse))))  # positive B weighting
equal(X-mean(pulse), sp.Rational(1, 210))
# Unit reference rates, T=1 second. Both counters complete one cycle.
cycles_A = NA.subs({nuA: 1, T: 1})
cycles_B = NB.subs({nuB: 1, T: 1})
equal(sp.floor(cycles_A), 1)
equal(sp.floor(cycles_B), 1)
# Positive-going crossings on (0,T] at an initial phase of 3/4 cycle.
start = sp.Rational(3, 4)
equal(sp.floor(start+cycles_A)-sp.floor(start), 2)
equal(sp.floor(start+cycles_B)-sp.floor(start), 1)
equal(sp.Mod(2*sp.pi*cycles_A, 2*sp.pi), 2*sp.pi*sp.Rational(11, 30))
equal(sp.Mod(2*sp.pi*sp.Rational(5, 4), 2*sp.pi), sp.pi/2)
equal(sp.floor(cycles_B/2), 0)  # half the duration with the same profile in s

# F03. Matching ramp integrals cancel when only the plateau times change.
t, gamma, F, low, high = sp.symbols("t gamma F low high", positive=True)
count = F+t*low+(T/2-t)*high  # F includes all three ramps
equal(count.subs(t, 3*T/8)-count.subs(t, T/8), T*(low-high)/4)
equal(count.subs(low, high).diff(t), 0)
# Constant path gamma >= 1. Lab limits and the integration measure both change.
lab = sp.symbols("lab", real=True)
equal(sp.integrate(nuA*pulse.subs(s, lab/(gamma*T))**2/gamma,
                   (lab, 0, gamma*T)), NA)

# For x=1+s, gamma=1+x varies. Treating proper rates as lab rates
# weights the k_A=1, k_B=0 ratio by gamma instead of cancelling it.
ramp = 1+s
lab_weight = 1+ramp
equal(mean(lab_weight), sp.Rational(5, 2))
equal(mean(ramp), sp.Rational(3, 2))
equal(mean(ramp*lab_weight)/mean(lab_weight), sp.Rational(23, 15))
equal(mean((ramp/lab_weight)*lab_weight), mean(ramp))

# F04. Hold each of the three smooth ramp shapes fixed, each of duration eps.
eps, ra, rb, L, H, rl, ru = sp.symbols("eps ra rb L H rl ru", positive=True)
# L,H are B rates at the two band edges; rl,ru are local A/B ratios.
nA = eps*ra+t*L*rl+(T-3*eps-t)*H*ru
nB = eps*rb+t*L+(T-3*eps-t)*H
ratio = nA/nB
equal(ratio.diff(t), (L*(rl-ratio)-H*(ru-ratio))/nB)
equal(sp.limit(ratio.subs(t, T-3*eps), eps, 0, dir="+"), rl)
equal(sp.limit(ratio.subs(t, 0), eps, 0, dir="+"), ru)
equal(ratio.subs({ru: rl, ra: rl*rb}), rl)  # singleton band or equal exponents
# Constructive inverse. J is the signed time integral on the ramps.
# Lower/upper signed residuals are -low_gap, +high_gap for either sign of a.
low_gap, high_gap, m, bound = sp.symbols("low_gap high_gap m bound", positive=True)
J = sp.Symbol("J", real=True)
S = T-3*eps
lower_wait = (S*high_gap+J)/(low_gap+high_gap)
equal(J-lower_wait*low_gap+(S-lower_wait)*high_gap, 0)
equal(S-lower_wait, (S*low_gap-J)/(low_gap+high_gap))
# m is the smaller edge gap. If eps is smaller, 3 eps bound < S m.
equal((S*m-3*eps*bound).subs(eps, T*m/(3*(bound+m))), 0)

# Negative exponent challenge. x_i = x_f = 1, band [1,2], a = -1.
# Three symmetric step averages are 1, 3/2, 3/2 for the respective ramps.
ramp_time = T/12
wait_low = lower_wait.subs({eps: ramp_time, J: -ramp_time/3,
                            low_gap: sp.S.One/3, high_gap: sp.S.One/3})
wait_high = T-3*ramp_time-wait_low
equal(wait_low, T/3)
equal(wait_high, 5*T/12)
equal(T/(4*ramp_time + wait_low + 2*wait_high), sp.Rational(2, 3))

# Strictly monotone profiles with the same endpoints can give different X.
for path, uniform, weighted in [(1+s, sp.Rational(3, 2), sp.Rational(14, 9)),
                                (1+s**2, sp.Rational(4, 3), sp.Rational(7, 5))]:
    equal(mean(path), uniform)
    equal(mean(path**2)/mean(path), weighted)
    equal(mean(path)/mean(path**2), 1/weighted)  # reversed reference, a < 0

# Smooth timing map for unknown monotone paths. q > 0 and 0 < s < 1.
q = sp.symbols("q", positive=True)
timing = s/(s+q*(1-s))
equal(timing.subs(s, 0), 0)
equal(timing.subs(s, 1), 1)
equal(timing.diff(s), q/(s+q*(1-s))**2)
equal(sp.limit(timing, q, 0, dir="+"), 1)
equal(sp.limit(timing, q, sp.oo), 0)

# F05. For (i,j,k)=(2,1,3) the Jensen gap is a B-weighted variance.
equal(Y, sp.Rational(135, 98))
equal(Y-X**2, mean(pulse*(pulse-X)**2)/mean(pulse))
equal(Y-X**2, sp.Rational(13, 2450))
y = sp.symbols("y", positive=True)
equal((y**k).diff(y, 2), k*(k-1)*y**(k-2))
equal((x**(i-j))**((k-j)/(i-j)), x**(k-j))  # i != j
equal(mean(x**3)/mean(x)-(mean(x**2)/mean(x))**2, 0)  # uniform
# Permuting the same three readings changes curvature, never the verdict.
moments = {1: mean(pulse), 2: mean(pulse**2), 3: mean(pulse**3)}
for ka, kb, kc in permutations(moments):
    U, V = moments[ka]/moments[kb], moments[kc]/moments[kb]
    p = sp.Rational(kc-kb, ka-kb)
    require(sp.sign(p*(p-1)*(V-U**p)) == 1)
equal(X**2-Y, -sp.Rational(13, 2450))  # concave after exchanging A and C
equal(Y/X**2-1, sp.Rational(13, 3362))  # reciprocal after exchanging A and B

# Coefficients of the three log moments give a symmetric divided difference.
f1, f2, f3 = sp.symbols("f1 f2 f3", real=True)
a, b = i-j, k-j
score = ((f3-f2)-(b/a)*(f1-f2))/(b*(b-a))
equal(score, f1/((i-j)*(i-k))+f2/((j-i)*(j-k))+f3/((k-i)*(k-j)))
equal(score.subs({f1: i, f2: j, f3: k}), 0)  # calibration shift
require(sp.Rational(2, 3)*sp.Rational(4, 3) < 1)  # forbidden reciprocal pair

# Independent log-moment proof. Differentiation under the integral is
# justified in the paper by boundedness, separate from this identity.
moment = sp.Function("M", positive=True)(k)
equal(sp.log(moment).diff(k, 2),
      moment.diff(k, 2)/moment-(moment.diff(k)/moment)**2)

# With only two exponents the pulse ratios coincide with those of x=X.
for exponents in [(2, 1, 1), (2, 1, 2), (1, 1, 2), (2, 2, 2)]:
    first, ref, third = exponents
    for degree in (first, third):
        equal(mean(pulse**degree)/mean(pulse**ref), X**(degree-ref))
# Repeated exponents (2,1,1) and identical endpoints. Absolute counts differ.
duplicate = (13+sp.cos(2*sp.pi*s)+5*sp.sin(2*sp.pi*s))/14
equal(duplicate.subs(s, 0), 1)
equal(duplicate.subs(s, 1), 1)
require(13-sp.sqrt(26) > 7)
require(13+sp.sqrt(26) < 21)
equal(mean(duplicate), sp.Rational(13, 14))
equal(mean(duplicate**2), mean(duplicate))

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
