"""R487: algebra behind the two remarks. Inputs are numbers printed in the papers."""
import sympy as sp

# A. arXiv:0807.4943v2, eqs. (1), (2), (6), (7)
w, Eso, kso, kb = sp.symbols("w Eso kso kb")
Eb = w - Eso
shift = Eb * kb + Eso * kso
assert sp.simplify(shift / w - (kb + Eso / w * (kso - kb))) == 0
# the paper's inputs: energies in eV
for e_so, omega in [(-1.04e6, 7.6), (-1.0e6, 7.6), (-1.04e6, 8.36)]:
    d = float(shift.subs({w: omega, Eso: e_so, kso: -0.22, kb: -1.45}))
    k = d / omega
    assert d < 0 and 1.4e5 < -k < 1.75e5
    print(f"Eso={e_so/1e6} MeV, w={omega} eV: d_omega={d/1e6:.3f} MeV, K_q={k:.3g}")
# sign of the input Eso: Eso = V_ls * (<l.s>_excited - <l.s>_ground), asymptotic <l.s> = Lambda*Sigma
ls = lambda lam, sig: lam * sig
diff = ls(1, 0.5) - ls(3, -0.5)          # [631]3/2 minus [633]5/2
assert diff == 2 and -0.85 * diff < 0    # V_ls = -0.85 MeV (paper)
assert abs(-0.85 * 1.22 + 1.04) < 0.005
# 2006 paper (physics/0604188): same difference, Walecka coefficients, gives the other sign
k2006 = (-1.4e6 / 3.5) * (-2 * 0.05 - 0.11)
assert k2006 > 0

# B. arXiv:2508.07266v4. mq and ms move together.
L, q = sp.symbols("L q")                 # d ln Lambda, d ln m_q
mN = 0.909 * L + (0.084 + 0.043) * q     # eq. (12), mass-difference term dropped
mpi = (L + q) / 2                        # eq. (13)
ES = sp.expand(12 * mN - 6 * mpi)        # eqs. (28)-(30)
assert abs(ES.coeff(L) - 7.9) < 0.02 and abs(ES.coeff(q) + 1.5) < 0.03
assert abs(ES.coeff(L) + ES.coeff(q) - 6.4) < 0.05    # printed sum; an energy needs 1
r0 = sp.expand(1.8 * mpi - 4.8 * mN)     # eqs. (11), (14)
assert abs(r0.coeff(L) + 3.5) < 0.05 and abs(r0.coeff(q) - 0.3) < 0.02
assert abs(r0.coeff(L) + r0.coeff(q) + 3.2) < 0.05    # a length needs -1
# eq. (35): d ln w = K (d ln E_C - d ln E_S), E_C ~ alpha*Lambda
a, K = sp.symbols("a K")
dw = sp.expand(K * (a + L - (sp.Rational(79, 10) * L - sp.Rational(3, 2) * q)))
assert dw.coeff(L) == -sp.Rational(69, 10) * K and dw.coeff(q) == sp.Rational(3, 2) * K
# at fixed alpha d ln w must have coefficients summing to 1; it gives -5.4 K
assert dw.coeff(L) + dw.coeff(q) == -sp.Rational(27, 5) * K
print("PASS R487")
