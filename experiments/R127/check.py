"""A01 exact transition and reaction controls. No numerical experiment."""
import sympy as s


def balances():
    x, L, angle, c, M, U = s.symbols('x L phi c M U',positive=True)
    d,p = s.symbols('d p',real=True)
    gamma = 1/s.sqrt(1-x**2)
    rays = [L*gamma*(1+j*x*s.cos(angle))/2 for j in (-1,1)]
    assert s.simplify(sum(rays)-L*gamma)==0
    assert s.limit(2*L*(gamma-1)/(x*c)**2,x,0)==L/c**2
    H = d+s.sqrt(M**2+(p*c)**2)
    assert H.subs(p,0)==M+d
    assert s.diff(H,p,2).subs(p,0)==c**2/M
    # Positive branch parameterized by rapidity using t=exp(rapidity)>0.
    t = s.symbols('t',positive=True)
    g,r = (t+1/t)/2,(t-1/t)/2
    assert s.expand(g**2-r**2)==1
    assert s.simplify((H-d).subs(p,M*r/c)**2-(M*g)**2)==0
    # g>0 fixes the root without squaring away the velocity sign.
    assert g.is_positive and M.is_positive
    velocity = s.diff(H,p)
    assert s.simplify(velocity*(H-d)-p*c**2)==0
    assert s.simplify((M*r/c)*c**2/(M*g)-c*r/g)==0
    assert s.simplify(velocity.subs(p,-M/c)+c/s.sqrt(2))==0
    assert s.expand(d+g*M-g*(M+d)-(1-g)*d)==0
    assert s.expand((1-g)*d+d*(t-1)**2/(2*t))==0
    z = p*c/U
    for f in (s.sqrt(1+z**2),1+s.log(s.cosh(z))):
        assert s.diff(U*f,p,2).subs(p,0)==c**2/U
    print('PASS two light pulses, low-speed coefficient, curvature and absolute boost obstruction')


def network():
    # Path sums and a disjoint state. The third edge closes the oriented cycle.
    D = s.Matrix([[1,-1,0,0],[0,1,-1,0],[1,0,-1,0]])
    assert D.rank()==2 and D*s.Matrix([3,3,3,-7])==s.zeros(3,1)
    assert D.row_join(s.Matrix([1,1,2])).rank()==2
    assert D.row_join(s.Matrix([1,1,3])).rank()==3
    assert D.col_join(s.Matrix([[1,0,0,0],[0,0,0,1]])).rank()==4
    N = s.Matrix([[1,-1,0,0],[0,1,1,-1],[0,2,0,-1]])
    B = s.Matrix([[1,0,0],[1,0,0],[0,1,0],[0,0,1]])
    M = s.Matrix([5,4,3,6])
    charge = s.Matrix([1,1,1,2])
    L = s.Matrix([1,1,2])
    assert N*M==L and N*charge==s.zeros(3,1)
    assert N.rank()==3 and 3-(N[1:,:]*B).rank()==1
    assert N.col_join(s.Matrix([[0,1,-1,0]])).rank()==3
    anchored = N.col_join(s.Matrix([[0,0,0,1]]))
    assert anchored.rank()==4
    assert anchored.inv()*L.col_join(s.Matrix([8]))==M+charge
    assert anchored.inv()*L.col_join(s.Matrix([6]))==M
    assert not all(v>0 for v in anchored.inv()*L.col_join(s.Matrix([0])))
    # Same losses in two assignments at every matched rapidity.
    t = s.symbols('t',positive=True)
    for offset in (s.zeros(4,1),charge):
        assert N*(M+offset)==L and all(v>0 for v in M+offset)
        assert N*((t+1/t)*M/2+offset)==L*(t+1/t)/2
        assert N*((t-1/t)*M/2)==L*(t-1/t)/2
    assert (M+charge)[3]-M[3]==2
    assert s.Matrix([[1,-1],[2,-1]]).rank()==2
    print('PASS cycles, isolated component, two count-changing rows, charge, two anchors and positivity')


if __name__=='__main__':
    balances()
    network()
