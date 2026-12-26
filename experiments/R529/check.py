"""E-486. Direct optical, hyperfine and mixed ratios. All rates in 1e-18 yr^-1."""
from fractions import Fraction as F
import sympy as sp

A, D, B, k = map(F, ['-8.78', '-6.95', '-0.49', '0.021'])
K, alpha, r, drift = sp.symbols("K alpha r drift", real=True)
p, q = k/K, (B-k*A/K)/D
L, O, R = A*alpha-K*r, D*alpha, B*alpha-k*r
assert sp.cancel(R-p*L-q*O) == 0
assert sp.cancel((R-drift)-p*(L-drift)-q*O-(p-1)*drift) == 0
print("PASS AA1–AA2 null and reference-drift response")
print("K case p q predicted_R residual sd_min sd_max min_abs_z max_abs_z")
for val in map(F,['0.954','0.909','0.893']):
    P = k/val
    Q = (B-P*A)/D
    for case, obs, err in [('2021',F('-6.8'),F('7.5')),('2023',F('-1.2'),F('1.8'))]:
        fitted = P*(-31)+Q*obs
        residual = -136-fitted
        sizes = [F(91), 34*abs(P), err*abs(Q)]
        high = sum(sizes)
        low = max(0, 2*max(sizes)-high)
        assert low > 0 and P > 0 and Q > 0
        # Both endpoints achieved by a single random variable with signed loadings.
        for signs, expected in [([1,-1,-1],high), ([1,1,1],low)]:
            v = sp.Matrix(signs)
            cov = v*v.T
            w = sp.Matrix([sizes[0],-sizes[1],-sizes[2]])
            assert (w.T*cov*w)[0] == expected**2
        assert abs(residual) < 2*low
        print(float(val),case,*[round(float(z),7) for z in
            (P,Q,fitted,residual,low,high,abs(residual)/high,abs(residual)/low)])
assert sp.cancel((R-p*L).subs(K,sp.Rational(954,1000)).diff(alpha)) != 0
print('PASS AA3–AA5 covariance extrema and optical input needed')
