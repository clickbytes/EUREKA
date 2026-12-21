"""Exact rational moment-feasibility and at-most-three-atom checks."""
import sympy as s

M,S,a=s.symbols('M S a', nonnegative=True)
t=(M+S)/2
alo=(M+S)**2/(1+2*M+S)
a1=(S-M**2)/(1+S-2*M)
# Piecewise mass inequalities reduce exactly to these endpoint conditions.
mass_left=(M+S-a)**2/a+(S-a)  # a <= t
assert s.factor((mass_left-1)) == s.factor(((M+S)**2-a*(1+2*M+S))/a)
mass_right=a+(a-M)**2/(S-a)   # a >= t
assert s.factor((mass_right-1)) == s.factor((a*(1+S-2*M)-(S-M**2))/(S-a))

def bounds(m, ss):
    Mv=abs(m)
    if Mv==1:
        assert ss==1
        return (s.Integer(m),s.Integer(m))
    tval=(Mv+ss)/2
    low=(Mv+ss)**2/(1+2*Mv+ss)
    upper1=(ss-Mv**2)/(1+ss-2*Mv)
    high=min(ss,upper1) if upper1>=tval else min(ss,tval)
    if m>=0:
        return (s.factor(2*low-ss),s.factor(2*high-ss))
    return (s.factor(ss-2*high),s.factor(ss-2*low))

def atoms(m,ss,split):
    if m==0 and ss==0:
        return [(s.Integer(1),s.Integer(0))]
    Mv=abs(m); sign=1 if m>=0 else -1
    aa=split; bb=ss-aa
    if bb==0:
        q=Mv
        mass=Mv**2/aa
        return [(s.factor(mass),s.factor(sign*aa/q)),(s.factor(1-mass),s.Integer(0))]
    if aa==0:
        # By feasibility this only occurs at the zero measure boundary.
        return [(s.Integer(1),s.Integer(0))]
    q=max(aa,Mv+bb); w=q-Mv
    wp=s.factor(q**2/aa); wn=s.factor(w**2/bb)
    return [(wp,s.factor(sign*aa/q)),(wn,s.factor(-sign*bb/w)),(s.factor(1-wp-wn),s.Integer(0))]

def moments(distribution):
    m=sum(w*x for w,x in distribution)
    ss=sum(w*x*x for w,x in distribution)
    hh=sum(w*x*abs(x) for w,x in distribution)
    return s.factor(m),s.factor(ss),s.factor(hh)

# T02 zero-flux and rational nonzero witnesses.
for mval,sval,expected in [(s.Rational(0),s.Rational(1,2),(-s.Rational(1,6),s.Rational(1,6))),
                            (s.Rational(1,2),s.Rational(1,2),(s.Rational(3,10),s.Rational(1,2))),
                            (s.Rational(-1,2),s.Rational(1,2),(-s.Rational(1,2),-s.Rational(3,10)))]:
    assert bounds(mval,sval)==expected
    lowh,highh=bounds(mval,sval)
    # Convert h endpoint to the major-side second-moment split.
    if mval>=0: splits=((lowh+sval)/2,(highh+sval)/2)
    else: splits=((sval-lowh)/2,(sval-highh)/2)
    for split,target in zip(splits,(lowh,highh)):
        dist=atoms(mval,sval,split)
        mm,ss2,hh=moments(dist)
        assert s.simplify(mm-mval)==0 and s.simplify(ss2-sval)==0
        assert s.simplify(hh-target)==0
        assert all(w>=0 and -1<=x<=1 for w,x in dist)
        assert s.simplify(sum(w for w,x in dist)-1)==0

# Endpoint degeneracies: deterministic angle and two endpoint directions.
for mv in (s.Rational(-3,4),s.Rational(0),s.Rational(2,3),s.Integer(1),s.Integer(-1)):
    ss=mv**2
    assert bounds(mv,ss)==(mv*abs(mv),mv*abs(mv))
for mv in (s.Rational(-1,2),s.Rational(0),s.Rational(3,4)):
    assert bounds(mv,s.Integer(1))==(mv,mv)
assert bounds(s.Integer(0),s.Integer(0))==(0,0)

# Dense rational feasibility controls across m^2 <= s <= 1.
for mi in range(-10,11):
    mr=s.Rational(mi,10)
    for si in range(0,101):
        sr=s.Rational(si,100)
        if mr**2<=sr<=1:
            lowh,highh=bounds(mr,sr)
            for hh in (lowh,highh):
                split=(hh+sr)/2 if mr>=0 else (sr-hh)/2
                dist=atoms(mr,sr,split)
                mm,ss2,h2=moments(dist)
                assert s.simplify(mm-mr)==0 and s.simplify(ss2-sr)==0 and s.simplify(h2-hh)==0
                assert all(w>=0 and -1<=x<=1 for w,x in dist)
                assert s.simplify(sum(w for w,x in dist)-1)==0

print('PASS exact piecewise split inequalities and sharp h endpoint formula')
print('PASS at-most-three-atom reconstructions for dense rational feasible (m,s) grid')
print('zero-flux (m,s)=(0,1/2): h interval [-1/6,1/6]')
print('nonzero (m,s)=(1/2,1/2): h interval [3/10,1/2]')
