import mpmath as mp
import sympy as s

mp.mp.dps = 50
values = []
for support, weights in [([3,8],[4,1]), ([0,4,8],[1,6,1]), ([2,6],[1,1]), ([0,5],[1,4])]:
    def mean(fn):
        return sum(w*fn(s.Rational(x,10)) for w,x in zip(weights,support))/sum(weights)
    assert mean(lambda x:x) == s.Rational(2,5)
    assert mean(lambda x:x*x) == s.Rational(1,5)
    values.append(mean(lambda x:s.sqrt(1-x*x)))
assert all(left < right for left,right in zip(values, values[1:]))
print('lower,N,M,upper', *[float(v) for v in values])
B = mp.mpf('.8')
def ramp(t):
    return min(B, max(0,t-mp.mpf('.1')))
points = [0,mp.mpf('.1'),mp.mpf('.9'),1]
assert abs(mp.quad(ramp, points)-B/2) < 1e-12
time = mp.quad(lambda t:mp.sqrt(1-ramp(t)**2),points)
assert abs(time-(mp.mpf('.4')+mp.asin(B)/2)) < 1e-12
assert .8 < time < mp.sqrt(1-(B/2)**2)
print('clipped ramp',float(time))
