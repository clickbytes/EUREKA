import sympy as s
R=s.Rational
def ptr(M,a,b,keep):
    if keep=='A': return s.Matrix(a,a,lambda i,j:sum(M[i*b+k,j*b+k] for k in range(b)))
    return s.Matrix(b,b,lambda i,j:sum(M[k*b+i,k*b+j] for k in range(a)))
def proj(V): return V*(V.T*V).inv()*V.T
# exact second moment: <psi_i psi_k psi_j* psi_l*> = (P_ij P_kl + P_il P_kj)/(d(d+1))
def check(V,a,b):
    P=proj(V); d=V.shape[1]; n=a*b
    m=0
    for i in range(a):
      for j in range(a):
        for k in range(b):
          for l in range(b):
            u,v,x,y=i*b+k,j*b+k,j*b+l,i*b+l  # (rhoA)_ij (rhoA)_ji
            m+=P[u,v]*P[x,y]+P[u,y]*P[x,v]
    m=m/(d*(d+1)); O=P/d; A=ptr(O,a,b,'A'); B=ptr(O,a,b,'B'); pa=(A*A).trace(); pb=(B*B).trace()
    assert s.simplify(m-R(d,d+1)*(pa+pb))==0
    assert s.simplify(m-pa-(d*pb-pa)/(d+1))==0
    assert 0<=m-pa<=pb<=R(a,d)
check(s.Matrix([[1,0,0],[1,1,0],[0,1,1],[0,0,1]]),2,2)
check(s.Matrix([[1,0,0],[0,1,1],[1,0,2],[0,1,0],[0,0,1],[2,1,0]]),2,3)
check(s.eye(6),2,3)
print('PASS R296 F01')
