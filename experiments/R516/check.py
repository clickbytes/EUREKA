"""Exact identity and failure-witness checks for R516; no numerical study."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# N1: orientation reversal and network cycle closure.
k1, a1, k2, a2, kc, ac, r, a = sp.symbols(
    "k1 a1 k2 a2 kc ac r a", real=True
)
s1, s2, sc, x = sp.Matrix([k1, a1]), sp.Matrix([k2, a2]), sp.Matrix([kc, ac]), sp.Matrix([r, a])
row_1c, row_2c = s1 - sc, s2 - sc
require(sp.simplify((row_1c + (s2 - s1) - row_2c).norm()) == 0, "N1 cycle")
require(sp.simplify((s1 - s2) + (s2 - s1)) == sp.zeros(2, 1), "N1 reverse")

# N2: L cancels one shared error iff L*1=0; signal can also be erased.
L = sp.Matrix([[1, -1, 0], [0, 1, -1]])
ones = sp.ones(3, 1)
require(L * ones == sp.zeros(2, 1), "N2 common reference cancellation")
signals = sp.Matrix([[1, 0], [1, 0], [1, 0]])
require(L * signals == sp.zeros(2, 2), "N2 equal-sensitivity signal erased")
independent = sp.Matrix([[sp.Symbol("e1")], [sp.Symbol("e2")], [sp.Symbol("e3")]])
require((L * independent).has(sp.Symbol("e1"), sp.Symbol("e2"), sp.Symbol("e3")), "N2 independent errors survive")

# N3: corrected Cs normalization and generalized alpha contrast.
k_cs_abs = sp.Rational(1) + sp.Rational(952, 1000) + sp.Rational(2, 1000)
require(k_cs_abs == sp.Rational(1954, 1000), "N3 absolute Cs scale coefficient")
require(k_cs_abs - 1 == sp.Rational(954, 1000), "N3 Cs/optical scale coefficient")
AO, AC = sp.symbols("AO AC", real=True)
require(sp.Matrix([k_cs_abs, AC]) - sp.Matrix([1, AO]) == sp.Matrix([sp.Rational(954, 1000), AC - AO]), "N3 general differential alpha sensitivity")
require(sp.Rational(31, 10) + 2 * sp.Rational(34, 10) == sp.Rational(99, 10), "N3 numerator arithmetic")
require(abs(sp.simplify(sp.Rational(99, 10) * 10**-17 / sp.Rational(954, 1000) - sp.Rational(1038, 10**19))) < sp.Rational(1, 10**19), "N3 bound rounded value")

# N4: a redundant optical quotient removes common Cs drift and also r.
AO1, AO2, AS, KS = sp.symbols("AO1 AO2 AS KS", real=True)
q = sp.symbols("q", real=True)
y1 = (sp.Matrix([1, AO1]) - sp.Matrix([sp.Rational(1954, 1000), AC])).dot(sp.Matrix([r, a])) - q
y2 = (sp.Matrix([1, AO2]) - sp.Matrix([sp.Rational(1954, 1000), AC])).dot(sp.Matrix([r, a])) - q
optical_quotient = sp.expand(y1 - y2)
require(sp.simplify(optical_quotient - (AO1 - AO2) * a) == 0, "N4 shared Cs drift cancels")
require(sp.diff(optical_quotient, r) == 0, "N4 optical quotient erases r")
require(sp.diff(y1, q) == -1 and sp.diff(y2, q) == -1, "N4 individual quotient retains Cs nuisance")

# N5: three clocks against C, two independent common-reference-canceling contrasts.
M = sp.Matrix([[0, AO1 - AO2], [1 - KS, AO1 - AS]])
det = sp.factor(M.det())
require(sp.simplify(det + (AO1 - AO2) * (1 - KS)) == 0, "N5 determinant")
require(det.subs(KS, 1) == 0, "N5 third-species equal scale sensitivity witness")
require(det.subs(AO1, AO2) == 0, "N5 equal optical alpha coefficients witness")
require(M.subs({KS: sp.Rational(3, 2), AO1: 0, AO2: 1, AS: 2}).rank() == 2, "N5 full-rank conditional witness")
independent_em = sp.Matrix([[sp.Rational(954, 1000), AC - AO], [0, 1]])
require(independent_em.det() == sp.Rational(954, 1000), "N5 independent EM plus reference-corrected scale rank")

print("PASS R516 N1 orientation and cycle")
print("PASS R516 N2 nuisance projection and zero-signal branch")
print("PASS R516 N3 corrected Cs normalization, general alpha sensitivity and bound arithmetic")
print("PASS R516 N4 common Cs nuisance cancellation erases optical-pair r response")
print(f"PASS R516 N5 exact common-mode rank criterion; det={det}")
print("PASS R516 N5 singular and full-rank conditional witnesses")
