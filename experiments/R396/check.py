"""Finite instrument-age gates. Endpoints measured in nominal seconds."""
from sympy import symbols, exp, simplify, diff, limit, Rational

k, h, start = symbols("k h l", real=True)
width, shift, scale = symbols("w d r", positive=True)


def integral(left, length, slope):
    return exp(-slope*left)*(1-exp(-slope*length))/slope


I = integral(start, width, k)
assert limit(I,k,0) == width
assert simplify(diff(I,width)-exp(-k*(start+width))) == 0
assert simplify(integral(start+shift,width,k)/I-exp(-k*shift)) == 0
changed = integral(scale*start+shift, scale*width, k/scale)
assert simplify(changed/I-scale*exp(-k*shift/scale)) == 0
for missed in (0, 1):
    gates = [(0,1),(3,4+missed),(6+missed,7+missed)]
    assert all(l%1 == u%1 == 0 for l,u in gates)
    assert gates[2][0]-gates[1][1] == 2
    widths = [u-l for l,u in gates]
    assert widths[0] == widths[-1] == 1
    assert widths[1]/Rational(4,5) == [Rational(5,4),Rational(5,2)][missed]
print("PASS R396 finite primitive, zero slope, affine scale, one cycle alias")
