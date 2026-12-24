from sympy import Rational as R

# Garrison-Chiao Table I, data of Jones and Leslie: (ratio, sigma, phase index, 1/n_g)
q = R
rows = {
    'benzene': (q('1.4970'), q('0.0021'), q('1.4974'), q('0.6475')),
    'toluene': (q('1.4898'), q('0.0018'), q('1.4921'), q('0.6525')),
    'CCl4': (q('1.4614'), q('0.0021'), q('1.4581'), q('0.6732')),
    'isopropanol': (q('1.3762'), q('0.0020'), q('1.3756'), q('0.7175')),
    'ethanol': (q('1.3594'), q('0.0022'), q('1.3606'), q('0.7259')),
    'methanol': (q('1.3281'), q('0.0018'), q('1.3275'), q('0.7453')),
    'acetone': (q('1.3553'), q('0.0018'), q('1.3563'), q('0.7262')),
}
for name, (r, s, n, inv) in rows.items():
    assert abs(r - n) <= R(17, 10)*s, name
    assert abs(r - inv) > 100*s, name     # negative control
assert len(rows) == 7
r, s, n, inv = rows['benzene']
assert abs(r - n)/s < R(1, 4) and 400 < (r - inv)/s < 410
print('F05 ok')
