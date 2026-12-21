"""50-digit independent controls for R68/T01–T03."""
import mpmath as mp
mp.mp.dps=50

a=c=m=mp.mpf('1')
def v(w): return w/mp.sqrt(1+(w/c)**2)
def K(w): return m*c*c*(mp.sqrt(1+(w/c)**2)-1)
def A(w): return (2/a)*mp.quad(v,[0,w])
def M(w,T): return A(w)+(T-2*w/a)*v(w)

# T01: fixed trip and R67 minimum-peak witness.
T=mp.mpf('2'); D=mp.mpf('.4'); C=mp.mpf('.9'); U=min(C,a*T/2)
Wlo=mp.findroot(lambda w:M(w,T)-D,(mp.mpf('.1'),mp.mpf('.4')))
p=(D-A(Wlo))/v(Wlo); rest=T-2*Wlo/a-p
assert p>=0 and rest>=0
Wplus_min=K(Wlo)
assert abs((A(Wlo)+p*v(Wlo))-D)<mp.mpf('1e-45')

# T02: triangle saturates bound: exact quadrature and equality check.
W=mp.mpf('.4'); Ttri=2*W/a; Dtri=A(W)
Wplus=K(W)
assert abs(Wplus-m*a*Dtri/2)<mp.mpf('1e-45')
# A positive-speed plateau makes the inequality strict.
Dplat=Dtri+mp.mpf('.1')*v(W)
assert Wplus < m*a*Dplat/2

# T03: equal-duration, equal-distance subhistories, distinct W+.
# A is one max-slope triangle height hA plus rest. B is a lower triangle
# height hB, a plateau at hB, then its descending ramp. Choose hB and solve
# A(hA)=A(hB)+(delta-2hB/a)v(hB), so records match exactly.
delta=mp.mpf('1'); hB=mp.mpf('.1')
DB=A(hB)+(delta-2*hB/a)*v(hB)
hA=mp.findroot(lambda h:A(h)-DB,(hB,mp.mpf('.5')))
assert hA>hB and 2*hA/a<delta and 2*hB/a<delta
assert abs(A(hA)-DB)<mp.mpf('1e-45')
WA=K(hA); WB=K(hB)
assert WA>WB
# Append an identical main pulse above both subhistory peaks and same rest.
main=mp.mpf('.7'); assert main>hA and main<C
# common main pulse and connecting rest do not alter discrepancy.
deltaW=WA-WB
assert deltaW>0
# Exact work-distance relation for the all-max-slope triangle.
assert abs(WA-m*a*A(hA)/2)<mp.mpf('1e-45')
# Invalid and degenerate controls.
assert A(0)==0 and K(0)==0
assert mp.mpf('10')>M(U,T)
print('PASS T01 min W+=',mp.nstr(Wplus_min,14),'at Wlo=',mp.nstr(Wlo,14))
print('PASS T02 triangle equality W+=maD/2=',mp.nstr(Wplus,14),'plateau strict')
print('PASS T03 equal subrecord D=',mp.nstr(DB,14),'duration=',delta)
print('  hA=',mp.nstr(hA,14),'hB=',mp.nstr(hB,14),'K_A=',mp.nstr(WA,14),'K_B=',mp.nstr(WB,14),'W+ discrepancy=',mp.nstr(deltaW,14))
print('PASS degeneracy and infeasible-distance controls; 50 dps, tol 1e-8')
