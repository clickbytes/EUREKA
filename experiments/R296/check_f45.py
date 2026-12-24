import sympy as s
R=s.Rational
D=lambda *a:s.diag(*a)
def tnorm(M): return sum(abs(v)*m for v,m in M.eigenvals().items())

# route W bound: diagonal states of a two-level part on four levels
rhos=[D(R(1,2)+e,R(1,2)-e) for e in (R(1,20),-R(1,20),R(1,40),R(0))]
sig=D(R(1,2),R(1,2)); delta=max(tnorm(r-sig) for r in rhos)
Om=sum(rhos,s.zeros(2))/4
for p in ([1,0,0,0],[0,1,0,0],[R(1,2),0,R(1,2),0],[R(1,10),R(2,10),R(3,10),R(4,10)]):
    om=sum((pi*r for pi,r in zip(p,rhos)),s.zeros(2))
    assert tnorm(om-Om)<=2*delta

# zero coupling: eigenstates are products, W fails; also negative control of the bound
bad=[D(1,0),D(1,0),D(0,1),D(0,1)]
Om0=sum(bad,s.zeros(2))/4
assert tnorm(bad[0]-bad[2])==2
assert not tnorm(bad[0]-Om0)<=2*R(1,10)   # negative control

# no repeated gaps, conserved Z on the part: equal mean energy, different end
E=[0,1,3,7]
gaps=[a-b for a in E for b in E if a!=b]
assert len(gaps)==len(set(gaps))
A=[D(1,0),D(0,1),D(0,1),D(1,0)]
p=[R(5,7),0,0,R(2,7)]; q=[0,R(1,2),R(1,2),0]
for w in (p,q): assert sum(w)==1 and sum(a*b for a,b in zip(w,E))==2
assert sum((w*r for w,r in zip(p,A)),s.zeros(2))==D(1,0)
assert sum((w*r for w,r in zip(q,A)),s.zeros(2))==D(0,1)

# window with exactly exponential rest count: Boltzmann ratio
count=lambda x:2**x
W=lambda e:sum(count(x-e) for x in range(20,25))
for e in (1,2,3): assert R(W(e),W(0))==R(1,2**e)
linear=lambda e:sum(x-e for x in range(20,25))
assert R(linear(2),linear(0))!=R(linear(1),linear(0))**2

# bounded density: discrete analogue of Prob_nu(bad) <= C*Prob_uniform(bad)
d=10; C=2; nu=[R(C,d)]*5+[0]*5
assert sum(nu)==1
for bad_set in ([0],[0,1,7],[5,6]): assert sum(nu[i] for i in bad_set)<=C*R(len(bad_set),d)

# Bell eigenbasis: every eigenstate gives 1/2 on A, but a start on two of them need not settle
t=s.symbols('t',real=True); r2=s.sqrt(2); X=s.Matrix([[0,1],[1,0]]); half=s.eye(2)/2
phip,phim,psip,psim=[s.Matrix(v)/r2 for v in ([1,0,0,1],[1,0,0,-1],[0,1,1,0],[0,1,-1,0])]
def ptrA(M): return s.Matrix(2,2,lambda i,j:M[2*i,2*j]+M[2*i+1,2*j+1])
bell=[phip,phim,psip,psim]; EB=[0,1,3,7]
for v in bell: assert ptrA(v*v.H)==half
g=[a-b for a in EB for b in EB if a!=b]; assert len(g)==len(set(g))
def rhoA(terms):  # terms: (amplitude, energy, label, vector); different labels are orthogonal in B
    out=s.zeros(2)
    for a,e,k,v in terms:
        for b,f,l,w in terms:
            if k==l: out+=a*b*s.exp(-s.I*(e-f)*t)*ptrA(v*w.H)
    return out.applyfunc(lambda z:s.simplify(z.rewrite(s.cos)))
one=rhoA([(1/r2,EB[0],1,phip),(1/r2,EB[2],1,psip)])
assert (one-half-s.cos(3*t)*X/2).applyfunc(s.simplify)==s.zeros(2)
assert one.subs(t,0)!=one.subs(t,s.pi/3)          # negative control: it does not settle
# repeated gap with a label k: spread start, still rotating
Delta=5; levels=[0,100,Delta,100+Delta]; assert len(set(levels))==4
two=rhoA([(R(1,2),0,1,phip),(R(1,2),Delta,1,psip),(R(1,2),100,2,phip),(R(1,2),100+Delta,2,psip)])
assert (two-half-s.cos(Delta*t)*X/2).applyfunc(s.simplify)==s.zeros(2)
assert 4*R(1,4)**2==R(1,4)                         # sum of p_n^2 = 1/(2N), N=2

# exceptional eigenstates: small spread and small average error, wrong end state
dR,L=10**6,100
eta=R(L,dR)*tnorm(D(1,0)-half); err=tnorm(D(1,0)-half)
assert R(1,L)*4<1 and eta<R(1,1000) and err==1
K=R(dR,L); assert err<=K*eta                       # the K*eta bound holds, and is useless here

print('PASS R296 F04 F05')
