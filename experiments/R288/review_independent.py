"""R288 reviewer checks. Exact only. Imports no author code and no live register."""
import sympy as sp

# 1. Partial-wave identity for l <= 3 with arbitrary complex S_l (direct angular integral).
u = sp.symbols('u')
k = sp.symbols('k', positive=True)
a = sp.symbols('a0:4', real=True)
b = sp.symbols('b0:4', real=True)
S = [a[l] + sp.I * b[l] for l in range(4)]
f = sum((2*l+1) * (S[l]-1) * sp.legendre(l, u) for l in range(4)) / (2*sp.I*k)
fc = sum((2*l+1) * (a[l]-sp.I*b[l]-1) * sp.legendre(l, u) for l in range(4)) / (-2*sp.I*k)
sc = 2*sp.pi*sp.integrate(sp.expand(f*fc), (u, -1, 1))
ab = sp.pi/k**2 * sum((2*l+1)*(1-a[l]**2-b[l]**2) for l in range(4))
f0 = sp.expand(f.subs(u, 1))
assert sp.simplify(sc + ab - 4*sp.pi/k*sp.im(f0)) == 0
assert sp.simplify(sc - 4*sp.pi/k*sp.im(f0)) != 0        # control: the loss matters

# 2. Cross-term current and the two poles.
r = sp.symbols('r', positive=True)
fr, fi, c = sp.symbols('fr fi c', real=True)
F = fr + sp.I*fi
pi_, ps = sp.exp(sp.I*k*r*c), F*sp.exp(sp.I*k*r)/r
pic, psc = sp.exp(-sp.I*k*r*c), (fr-sp.I*fi)*sp.exp(-sp.I*k*r)/r
# Im z = (z - z*)/2i
z = pic*ps.diff(r) + psc*(sp.I*k*c*pi_)
zc = pi_*psc.diff(r) + ps*(-sp.I*k*c*pic)
j = (z - zc)/(2*sp.I)
ph = sp.exp(sp.I*k*r*(1-c))
lead = k*(1+c)/r * (F*ph + (fr-sp.I*fi)/ph)/2
# remainder is exactly -Im(f e^{ik(r-z)})/r^2, so it is of the order r^-2
ph_c = sp.exp(-sp.I*k*r*(1-c))
rem = -(F*ph - (fr-sp.I*fi)*ph_c)/(2*sp.I*r**2)
assert sp.simplify(sp.powsimp(sp.expand(j - lead - rem), deep=True)) == 0
# poles: the weight (1+c) is 2 straight ahead and 0 straight back
assert (1+c).subs(c, 1) == 2 and (1+c).subs(c, -1) == 0

# 3. General d coefficient: d = 1 and d = 3 limits of -2 (2 pi/k)^((d-1)/2) Re[e^{i pi (d-1)/4} f].
x, y = sp.symbols('x y', real=True)
g = x + sp.I*y
gen = lambda d: -2*(2*sp.pi/k)**sp.Rational(d-1, 2)*sp.re(sp.expand_complex(sp.exp(sp.I*sp.pi*(d-1)/4)*g))
assert sp.simplify(gen(3) - 4*sp.pi*y/k) == 0
assert sp.simplify(gen(1) + 2*x) == 0

# 4. Runaway reading of Abraham-Lorentz: a kernel supported on t >= 0 gives the same F.
t, w = sp.symbols('t w', positive=True)
s = sp.symbols('s', positive=True)                      # w = i(1+s), tau = r = 1
lap = sp.integrate(sp.exp(t)*sp.exp(-(1+s)*t), (t, 0, sp.oo), conds='none')
assert sp.simplify(lap - (-1/(1 + sp.I*(sp.I*(1+s))))) == 0
# so "nothing arrives before the direct wave" holds there; what fails is decay.


def pv_half(num, poles, wr):
    """P int_0^oo num(x)/prod(x-p)/(x^2-wr^2), num even, pole set closed under p -> -p."""
    X = sp.symbols('X')
    allp = list(poles) + [sp.Integer(wr), -sp.Integer(wr)]
    total = 0
    for p in allp:
        val = num(p)
        for q in allp:
            if q != p:
                val /= (p - q)
        if p.is_real:
            total += sp.pi*sp.I*val
        elif sp.im(p) > 0:
            total += 2*sp.pi*sp.I*val
    return sp.radsimp(sp.together(total/2))


# 5. Inverted damped oscillator: causal, linear, constant, real, bounded on the axis,
#    positive cross section; the boxed relation still fails (decay is a needed premise).
F_inv = lambda z: z**2/(-2 - z**2 - sp.I*z)             # poles at +i and -2i
I = sp.I
assert sp.simplify(F_inv(I*1) if False else -2 - (I)**2 - I*I) == 0
poles = [I, -I, 2*I, -2*I]                             # |x^2+2+ix|^2 = (x^2+1)(x^2+4)
X = sp.symbols('X', real=True)
assert sp.expand((X**2+2+I*X)*(X**2+2-I*X) - (X**2+1)*(X**2+4)) == 0
for wr in (1, 3):
    # Im F = x^3/((x^2+1)(x^2+4)); sigma = 4 pi Im F / x with c = 1
    integ = pv_half(lambda p: 4*sp.pi*p**2, poles, wr)
    box = sp.simplify(wr**2/(2*sp.pi**2)*integ)
    true = sp.re(sp.expand_complex(sp.radsimp(F_inv(sp.Integer(wr)))))
    assert sp.simplify(box - true) != 0
    # control: the stable oscillator with the same Im F on the axis obeys the box
    F_st = sp.Integer(wr)**2/(2 - wr**2 - 3*I*wr)       # poles -i, -2i; |D|^2 = (x^2+1)(x^2+4)
    st = sp.re(sp.expand_complex(sp.radsimp(F_st)))
    integ_st = pv_half(lambda p: 4*sp.pi*3*p**2, poles, wr)
    assert sp.simplify(wr**2/(2*sp.pi**2)*integ_st - st) == 0

# 6. Circular polarisation on a magnetised target (real causal kernel, lossless line):
#    F_+ = w^2/((wp - w)(wm + w)); box with sigma_+ alone differs from Re F_+.
wp, wm, om = sp.symbols('wp wm om', positive=True)
true = om**2/((wp - om)*(wm + om))
box = om**2*2*wp/((wp + wm)*(wp**2 - om**2))           # from sigma = 4 pi^2 wp/(wp+wm) delta(x-wp)
assert sp.simplify(box.subs(wm, wp) - true.subs(wm, wp)) == 0      # control: no field
assert sp.simplify((box - true).subs({wp: 1, wm: 2, om: 3})) != 0

# 7. Periodic target at w = W/2: the same-frequency amplitude depends on the beam phase.
F1, F1c, m, e2 = sp.symbols('F Fc m e2')
amp = lambda phase2: F1 + m/2*F1c*phase2               # coefficient of e^{-iwt}, per beam amplitude
assert sp.simplify(amp(1) - amp(-1)) == m*F1c
t_ = sp.symbols('t_', real=True)
prod = sp.expand((sp.exp(I*2*t_) + sp.exp(-I*2*t_))/2 * sp.exp(I*t_))   # cos(2wt) times e^{+iwt}, w=1
assert prod.coeff(sp.exp(-I*t_)) == sp.Rational(1, 2)

# 8. Converging wave keeps flux but flips the sign at 0 degrees.
d = sp.symbols('d', real=True)
g = (1 - sp.exp(-2*I*d))/(2*I*k)
gc = (1 - sp.exp(2*I*d))/(-2*I*k)
lhs = 4*sp.pi*g*gc
im_g = (g - gc)/(2*I)
assert sp.simplify(lhs + 4*sp.pi/k*im_g) == 0

# Second round.
# 9. Absorbing shell outside a hard core: S0 = 0 by a complex delta shell at distance L from the core.
q, L = sp.symbols('q L', positive=True)
lam = -I*q - q*sp.cot(q*L)          # jump psi'(a+) - psi'(a-) = lam psi(a)
inner = sp.sin(q*L)
jump = -I*q*sp.exp(-I*q*0) - q*sp.cos(q*L)/inner     # pure ingoing wave outside (S0 = 0)
assert sp.simplify(jump - lam) == 0
assert sp.simplify(sp.im(sp.expand_complex(lam)) + q) == 0   # Im < 0: the shell absorbs, the core takes nothing

# 10. Abraham-Lorentz: two kernels, one algebraic F (r = tau = 1).
v = sp.symbols('v', real=True)
# bounded kernel -e^t on t < 0, transform at real v (s = -t)
bounded = -sp.integrate(sp.exp(-s*1)*sp.cos(v*s), (s, 0, sp.oo), conds='none') \
          + I*sp.integrate(sp.exp(-s)*sp.sin(v*s), (s, 0, sp.oo), conds='none')
assert sp.simplify(bounded - (-1/(1 + I*v))) == 0

# 11. Circular polarisation with damping (decay and regularity hold): w0^2 = 5/2, wc = -1, gamma = 3/2.
Z = sp.symbols('Z')
w02, wc, gam = sp.Rational(5, 2), -1, sp.Rational(3, 2)
D = lambda z: w02 - z**2 - I*gam*z - z*wc
roots = sp.solve(D(Z), Z)
assert all(sp.im(z) < 0 for z in roots)              # response decays; F is regular on the real axis
x_ = sp.symbols('x_', real=True)
sig = lambda x: 4*sp.pi*sp.im(sp.expand_complex(x**2*sp.conjugate(D(x))))/(x*sp.expand(D(x)*sp.conjugate(D(x))))
odd = sp.simplify(sig(x_) - sig(-x_))
assert odd != 0 and sp.simplify(odd.subs(x_, 1)) != 0
# The half-line principal value of r(x)/(x^2-w^2) has the term -(r(w)-r(-w)) ln(w)/(2w)
# (residue theorem with log(-z)); the other terms have no ln(w). So the box with sigma_+ is
# not a rational function of w, while Re F_+ is. They cannot agree on an interval.
print('R288 REVIEW PASS')
