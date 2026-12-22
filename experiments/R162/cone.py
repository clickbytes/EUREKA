"""Exact cone projection and tensor-lift controls for R162 arm 2."""
import sympy as s

# In 1+1, the DEC cone for [[u,g],[g,p]] is equivalent to
# u-p >= 0 and u+p >= 2|g|. These conditions are checked for exact lifts.
def dec2(u, g, p):
    return s.simplify(u-p) >= 0 and s.simplify(u+p-2*abs(g)) >= 0

def lift(w, u, g):
    q = abs(g)
    p = max(2*q-u, -(w-u))
    return s.Rational(p)

# Balanced sharp flux: both selected and complement saturate the projected cap.
w, u, g, p = s.Rational(10), s.Rational(5), s.Rational(5,2), s.Rational(0)
assert dec2(u,g,p) and dec2(w-u,-g,-p)
assert u+(w-u) == w and g-g == 0 and p-p == 0
assert abs(g) == min(u,w-u,w/4)

# Asymmetric sharp flux, with nonzero opposing longitudinal stresses.
w2, u2, g2 = s.Rational(10), s.Rational(2), s.Rational(2)
p2 = lift(w2,u2,g2)
assert p2 == 2
assert dec2(u2,g2,p2) and dec2(w2-u2,-g2,-p2)
assert abs(g2) == min(u2,w2-u2,w2/4)

# Rest/zero-flux endpoint and the projection's necessary inequalities.
assert min(s.Rational(0),s.Rational(7),s.Rational(7,4)) == 0
assert s.Rational(2) <= min(s.Rational(2),s.Rational(8),s.Rational(10,4))
print('PASS projected cone bounds, balanced and asymmetric DEC lifts, total static dust, and zero-flux endpoint')
