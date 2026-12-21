"""Exact interval and 50-digit grid controls for R88/T02–T05."""
import mpmath as mp
import sympy as s

r, h, mu, A, B, b, eps = s.symbols("r h mu A B b eps", positive=True)
L_known = A*s.exp(-mu*r)+B
L_unknown = A*s.exp(-mu*r)+B+b*r
d = s.simplify(L_known.subs(r,r+h)-L_known)
c = s.simplify(L_unknown.subs(r,r+2*h)-2*L_unknown.subs(r,r+h)+L_unknown)
q = s.exp(-mu*h)
assert s.simplify(d-A*s.exp(-mu*r)*(q-1)) == 0
assert s.simplify(c-A*s.exp(-mu*r)*(q-1)**2) == 0
assert s.simplify(eps*(r+r+h)) == eps*(2*r+h)
assert s.simplify(eps*(r+2*(r+h)+(r+2*h))-eps*(4*r+4*h)) == 0

def quotient_interval(v1, v2, e1, e2):
    lo1, hi1 = v1-e1, v1+e1
    lo2, hi2 = v2-e2, v2+e2
    if lo1 <= 0 <= hi1:
        return None
    vals = [lo2/lo1, lo2/hi1, hi2/lo1, hi2/hi1]
    qlo, qhi = min(vals), max(vals)
    qlo, qhi = max(qlo, mp.mpf('0')), min(qhi, mp.mpf('1'))
    if qlo > qhi:
        return None
    return qlo, qhi

def mu_interval(v1,v2,e1,e2,spacing):
    qi=quotient_interval(v1,v2,e1,e2)
    if qi is None or qi[0] == 0: return None
    return (-mp.log(qi[1])/spacing, -mp.log(qi[0])/spacing)

mp.mp.dps=50
mu0=mp.mpf('0.5'); A0=mp.mpf('1'); E=mp.mpf('1e-8')
known_r=[mp.mpf(2),mp.mpf(4),mp.mpf(6)]
L=[A0*mp.exp(-mu0*rr) for rr in known_r]
d1,d2=L[1]-L[0],L[2]-L[1]
e1,e2=E*(known_r[0]+known_r[1]),E*(known_r[1]+known_r[2])
ki=mu_interval(d1,d2,e1,e2,mp.mpf(2))
assert ki is not None

unknown_r=[mp.mpf(2),mp.mpf(10)/3,mp.mpf(14)/3,mp.mpf(6)]
U=[A0*mp.exp(-mu0*rr) for rr in unknown_r]
c1,c2=U[2]-2*U[1]+U[0],U[3]-2*U[2]+U[1]
f1=E*(unknown_r[0]+2*unknown_r[1]+unknown_r[2])
f2=E*(unknown_r[1]+2*unknown_r[2]+unknown_r[3])
ui=mu_interval(c1,c2,f1,f2,mp.mpf(4)/3)
assert ui is not None
assert ki[1]-ki[0] < ui[1]-ui[0]

def grid_width(n, start, step, mode):
    rs=[start+i*step for i in range(n)]
    vals=[A0*mp.exp(-mu0*rr) for rr in rs]
    if mode=='known':
        v1,v2=vals[1]-vals[0],vals[2]-vals[1]
        ee1,ee2=E*(rs[0]+rs[1]),E*(rs[1]+rs[2])
    else:
        v1,v2=vals[2]-2*vals[1]+vals[0],vals[3]-2*vals[2]+vals[1]
        ee1=E*(rs[0]+2*rs[1]+rs[2]);ee2=E*(rs[1]+2*rs[2]+rs[3])
    mii=mu_interval(v1,v2,ee1,ee2,step)
    return mp.inf if mii is None else mii[1]-mii[0]

scan={}
for n, mode in ((3,'known'),(4,'unknown')):
    candidates=[]
    for istep in range(1, 24//(n-1)+1):
        step=mp.mpf(istep)/6
        for istart in range(0, 24-(n-1)*istep+1):
            start=mp.mpf(12+istart)/6
            width=grid_width(n,start,step,mode)
            candidates.append((width,start,step))
    scan[mode]=min(candidates,key=lambda row:row[0])
assert scan['known'][1] == 2 and scan['known'][2] == 2
assert scan['unknown'][1] == 2 and scan['unknown'][2] == mp.mpf(4)/3

# Small-range pressure signal: A proportional to mu^2 makes both denominator
# intervals include zero at the declared noise floor.
mus=mp.mpf('0.001'); As=mus**2
rsK=[mp.mpf(2),mp.mpf(4),mp.mpf(6)]
vsK=[As*mp.exp(-mus*rr) for rr in rsK]
small_known=mu_interval(vsK[1]-vsK[0],vsK[2]-vsK[1],E*(rsK[0]+rsK[1]),E*(rsK[1]+rsK[2]),mp.mpf(2))
rsU=[mp.mpf(2),mp.mpf(10)/3,mp.mpf(14)/3,mp.mpf(6)]
vsU=[As*mp.exp(-mus*rr) for rr in rsU]
small_unknown=mu_interval(vsU[2]-2*vsU[1]+vsU[0],vsU[3]-2*vsU[2]+vsU[1],
 E*(rsU[0]+2*rsU[1]+rsU[2]),E*(rsU[1]+2*rsU[2]+rsU[3]),mp.mpf(4)/3)
assert small_known is None and small_unknown is None

# Exact sign/domain and degeneracy controls.
assert quotient_interval(mp.mpf(0),mp.mpf(0),E,E) is None
q1_interval=mu_interval(mp.mpf(1),mp.mpf(1),E,E,mp.mpf(1))
assert q1_interval is not None and q1_interval[0] == 0  # zero range remains included
assert mu_interval(mp.mpf(-1),mp.mpf(1),E,E,mp.mpf(1)) is None  # sign-inconsistent q

# Near-zero scaling from exact symbolic leading terms.
qmu=s.symbols('qmu', positive=True)
first=s.series(s.exp(-qmu*r)*(s.exp(-qmu*h)-1),qmu,0,3).removeO()
second=s.series(s.exp(-qmu*r)*(s.exp(-qmu*h)-1)**2,qmu,0,4).removeO()
assert s.simplify(first+qmu*h-qmu**2*(r*h+h**2/2)) == 0
assert s.simplify(second-qmu**2*h**2+qmu**3*(r*h**2+h**3)) == 0
# R87 amplitude adds O(mu^2), giving O(mu^3) and O(mu^4) difference scales.
print('PASS exact first/second difference identities and deterministic error radii')
print('PASS interval quotient/domain and sign controls')
print('known b grid [2,4,6]: mu interval =', mp.nstr(ki[0],18), mp.nstr(ki[1],18), 'width=',mp.nstr(ki[1]-ki[0],12))
print('unknown b grid [2,10/3,14/3,6]: mu interval =',mp.nstr(ui[0],18),mp.nstr(ui[1],18),'width=',mp.nstr(ui[1]-ui[0],12))
print('grid scan /6 increments optimal (known b): start, step, width =',mp.nstr(scan['known'][1],8),mp.nstr(scan['known'][2],8),mp.nstr(scan['known'][0],12))
print('grid scan /6 increments optimal (unknown b): start, step, width =',mp.nstr(scan['unknown'][1],8),mp.nstr(scan['unknown'][2],8),mp.nstr(scan['unknown'][0],12))
print('PASS small-range A=mu^2 signal rejected as unbounded under 1e-8 noise')
print('50-digit nominal residuals:', mp.nstr(abs(d2/d1-mp.exp(-mu0*2)),8), mp.nstr(abs(c2/c1-mp.exp(-mu0*mp.mpf(4)/3)),8))
