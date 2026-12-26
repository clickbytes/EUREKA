"""R531 exact harmonic transfer identities and stable window-scale evaluation."""
import sympy as sp
import mpmath as mp

# AC1: exact derivative/curvature ellipse and sharp amplitudes.
U, w, theta = sp.symbols('U w theta', positive=True, real=True)
y = U * (1 + sp.cos(theta)) / 2
D = sp.diff(y, theta) * 2*w
C = sp.diff(D, theta) * 2*w
N = 2*w**2*U
assert sp.trigsimp(D + U*w*sp.sin(theta)) == 0
assert sp.trigsimp(C + 2*U*w**2*sp.cos(theta)) == 0
assert sp.trigsimp((D/(U*w))**2 + (C/N)**2 - 1) == 0
assert sp.simplify(N/(2*w) - U*w) == 0
print('PASS AC1 exact derivative-curvature ellipse and sharp scales')

# AC2: for H=A+iB, phase maximization of the imaginary projection is |H-1|.
A, B = sp.symbols('A B', real=True)
H = A + sp.I*B
bias_coeff = sp.expand_complex(H - 1)
assert sp.simplify(sp.re(bias_coeff)**2 + sp.im(bias_coeff)**2 - ((A-1)**2+B**2)) == 0
# Exact Taylor coefficients for the first two kernel moments.
M1, M2 = sp.symbols('M1 M2', real=True)
q = sp.symbols('q', real=True)
assert sp.diff(sp.exp(sp.I*q), q).subs(q, 0) == sp.I
assert sp.diff(sp.exp(sp.I*q), q, 2).subs(q, 0) == -1
# Symmetric top-hat transfer is sinc(w*L), real; its first moment vanishes.
L = sp.symbols('L', positive=True, real=True)
tau = sp.symbols('tau', real=True)
Htop = sp.integrate(sp.exp(2*sp.I*w*tau)/L, (tau, -L/2, L/2))
assert sp.simplify(sp.expand_complex(Htop) - sp.sin(w*L)/(w*L)) == 0
print('PASS AC2 first/second moments and symmetric top-hat transfer')

# AC3: equal top-hats have the stated transfer-difference modulus.
Delta = sp.symbols('Delta', real=True)
H1 = sp.sin(w*L)/(w*L)
H2 = sp.exp(2*sp.I*w*Delta)*H1
modsq = sp.expand_complex((H1-H2)*sp.conjugate(H1-H2))
assert sp.trigsimp(modsq - 4*H1**2*sp.sin(w*Delta)**2) == 0
print('PASS AC3 exact equal-window phase-free difference')

# AC5 smooth alpha-curvature witness: symmetric window average of q_alpha*t is q_alpha*center.
ca, qalpha = sp.symbols('ca qalpha', real=True)
alpha_rate = qalpha*tau
avg_centered = sp.integrate(alpha_rate, (tau, ca-L/2, ca+L/2))/L
assert sp.simplify(avg_centered - qalpha*ca) == 0
print('PASS AC5 exact smooth alpha-curvature mimic')

# AC4 stable numerical values. Evaluate 1-sinc(z) from its alternating series.
mp.mp.dps = 60
HBAR = mp.mpf('6.582119569e-16')
SEC_PER_YEAR = mp.mpf('31557600')
H0 = mp.mpf('67.4')/mp.mpf('977.8e9')
OMEGA_M = mp.mpf('0.315')
SHARE = mp.mpf('0.0085')
N5 = mp.mpf('1.04e-16')
N = 6*H0**2*OMEGA_M*SHARE

def one_minus_sinc(z):
    # Sum (-1)^(k+1) z^(2k)/(2k+1)!; z here is < 3e-5.
    total = mp.mpf('0')
    term = z*z/6
    k = 1
    while True:
        total += term
        next_term = -term*z*z/((2*k+2)*(2*k+3))
        if abs(next_term) < mp.mpf('1e-70'):
            break
        term = next_term
        k += 1
    return total

print('N [yr^-2], N5 [yr^-1], N*10yr/N5', mp.nstr(N, 14), mp.nstr(N5, 14), mp.nstr(N*10/N5, 14))
for mass_text in ('7.4e-30', '5.08e-29'):
    mass = mp.mpf(mass_text)
    omega = mass*SEC_PER_YEAR/HBAR
    length = mp.mpf(10)
    z = omega*length
    amp = N/(2*omega)
    Uval = N/(2*omega**2)
    center_bias = amp*one_minus_sinc(z)
    sinc = 1-one_minus_sinc(z)
    pair_bias = 2*amp*sinc*abs(mp.sin(z))
    print('m, omega, U, center bias, center/N5, pair bias, pair/N5')
    print(mass_text, mp.nstr(omega, 15), mp.nstr(Uval, 15),
          mp.nstr(center_bias, 15), mp.nstr(center_bias/N5, 12),
          mp.nstr(pair_bias, 15), mp.nstr(pair_bias/N5, 12))
    assert center_bias > 0 and pair_bias > 0
    assert abs(center_bias/(N*omega*length**2/12)-1) < mp.mpf('1e-8')
    assert abs(pair_bias/(N*length)-1) < mp.mpf('1e-8')
print('PASS AC4 high-precision decade bias scales')
