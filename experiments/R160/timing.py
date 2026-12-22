"""Exact timing-error identities and rational interpolation bounds for R160 A/B."""
import sympy as s
r, t, u, q, m, j, Q = s.symbols('r t u q m j Q', real=True)
zero = lambda x: s.factor(x) == 0
Y = Q-m-j/2 + m*r + j*r**2/2
# Three-node Newton divided-difference estimator: curvature is invariant to shared Y offset.
def curv3(rs, ys):
    a,b,c=rs
    d1=(ys[1]-ys[0])/(b-a)
    d2=(ys[2]-ys[1])/(c-b)
    return 2*(d2-d1)/(c-a)
rs=[s.Rational(4,5),s.Rational(3,5),s.Rational(1,2)]
ys=[Y.subs(r,x) for x in rs]
assert zero(curv3(rs,ys)-j)
# Four nodes: every triple returns the same curvature for an exact quadratic.
rs4=rs+[s.Rational(2,5)]
ys4=[Y.subs(r,x) for x in rs4]
assert all(zero(curv3([rs4[i] for i in ix],[ys4[i] for i in ix])-j)
           for ix in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)])
# Sensitivity to additive Y errors: each coefficient is an exact rational row.
e=s.symbols('e0:4')
rows=[]
for ix in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]:
    val=curv3([rs4[i] for i in ix],[ys4[i]+e[i] for i in ix])
    rows.append([s.diff(val,e[k]) for k in range(4)])
print('curvature error rows (3 settings):', rows[:1])
print('curvature error rows (four leave-one-out triples):', rows)
print('three node error L1 gain:', s.factor(sum(abs(x) for x in rows[0])))
# Paired reversal: even/odd decomposition. Shared additive momentum zero cancels in
# the signed difference; independent errors do not. Longitudinal support terms remain.
Pp,Pm,sp,sm,zp,zm=s.symbols('Pp Pm sp sm zp zm')
# Pp and Pm are magnitudes of c times momentum transfer in J.
common=s.symbols('common')
assert zero(((Pp+common+sp+zp)-(-Pm+common+sm+zm))-((Pp+sp+zp)+Pm-sm-zm))
# Z identity and timing derivative from R159, with r=sqrt(1-v²/c²)
v,c,dp,E=s.symbols('v c dp E', nonzero=True)
rv=s.sqrt(1-v**2/c**2)
Zv=(Q+v*dp-E)/(1-rv)
assert zero(s.diff(Zv,v)-(dp-Zv*v/(c**2*rv))/(1-rv))
print('PASS exact quadratic recovery, shared-error cancellation, timing derivative')
# Independent ordinate only: a truly linear Y=2+8r is sampled at actual r=.49,
# but that datum is labeled with nominal r=.50. The nominal estimator says -16/3 J.
actual=[s.Rational(4,5),s.Rational(3,5),s.Rational(49,100)]
nominal=[s.Rational(4,5),s.Rational(3,5),s.Rational(1,2)]
linear=[2+8*x for x in actual]
false=curv3(nominal,linear)
assert false == -s.Rational(16,3)
print('PASS independent ordinate witness:', false)
# Interpolation error bounds for the four leave-one-out triples.
print('four-node triple L1 gains:', [sum(abs(x) for x in row) for row in rows])

# Actual paired timing error. The same b enters both r_hat and E-b*L.
beta,b,support = s.symbols('beta b support', real=True)
rtrue=s.sqrt(1-beta**2)
rhat=s.sqrt(1-b**2)
L=beta*((m+support)/rtrue+j)
residual=Y.subs(r,rtrue)+(beta-b)*L-Y.subs(r,rhat)
assert s.simplify(residual - m*((1-b*beta)/rtrue-rhat) - j*(b-beta)**2/2
                  + (b-beta)*beta*support/rtrue)==0
assert s.simplify((1-b*beta)**2-(rtrue*rhat)**2-(b-beta)**2)==0
witness=residual.subs({m:8,j:0,support:0,beta:s.Rational(12,13),b:s.Rational(4,5)})
assert witness==s.Rational(16,25)
assert witness*rows[0][1]==-64
gains=[sum(abs(y) for y in row) for row in rows]
assert gains[0]==200
eta=s.Rational(2,10000)+s.Rational(1,1000)**2*(8*27+2)/2
assert gains[0]*eta==s.Rational('0.0618')
assert gains[0]*(eta+s.Rational(3,1000))==s.Rational('0.6618')
plus,minus=s.symbols('plus minus')
assert zero(-minus*plus/(plus-minus)+plus*minus/(plus-minus))
print("PASS joint signed timing residual, exact alias and stress-sensitive bound")
