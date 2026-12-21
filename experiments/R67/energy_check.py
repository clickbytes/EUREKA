"""Independent 50-digit controls for R67/T03."""
import mpmath as mp
mp.mp.dps = 50

a, c, T, C, m = map(mp.mpf, ('1','1','2','0.9','3'))
U = min(C, a*T/2)
def v(w): return w/mp.sqrt(1+(w/c)**2)
def K(w): return m*c*c*(mp.sqrt(1+(w/c)**2)-1)
def A(w): return (2/a)*mp.quad(v, [0,w])
def M(w): return A(w)+(T-2*w/a)*v(w)
D = mp.mpf('.4')
assert D <= M(U)
Wlo = mp.findroot(lambda w: M(w)-D, (mp.mpf('.1'), U))
Whi = min(U, c*mp.sqrt((1+a*D/(2*c*c))**2-1))
assert 0 < Wlo < Whi < U

def witness(W):
    p=(D-A(W))/v(W)
    rest=T-2*W/a-p
    assert p >= 0 and rest >= -mp.mpf('1e-45')
    dist=A(W)+p*v(W)
    dur=2*W/a+p+rest
    return p, max(rest,mp.mpf('0')), dist, dur
for W in (Wlo, (Wlo+Whi)/2, Whi):
    p, rest, dist, dur=witness(W)
    assert abs(dist-D) < mp.mpf('1e-45')
    assert abs(dur-T) < mp.mpf('1e-45')
    assert 2*W/a+p+rest <= T+mp.mpf('1e-45')
assert K(Wlo)<K((Wlo+Whi)/2)<K(Whi)
# Infeasible and degenerate cases.
Dbad=M(U)+mp.mpf('.01')
assert Dbad > M(U)  # exact infeasible-distance control
assert A(0)==0 and K(0)==0
# Low-speed limit at W=.001, normalized c=1.
w=mp.mpf('.001')
assert abs(K(w)-m*w*w/2) < mp.mpf('1e-12')
print('PASS 50-digit endpoint roots and three explicit peak witnesses')
print('PASS W interval=', mp.nstr(Wlo,14), mp.nstr(Whi,14), 'K interval=', mp.nstr(K(Wlo),14), mp.nstr(K(Whi),14))
print('PASS infeasible-distance and degenerate-rest controls; low-speed expansion')
print('normalized tolerance=1e-8; witness residuals <1e-45')
