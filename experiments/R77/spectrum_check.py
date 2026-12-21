"""Exact rational enumeration controls for R77 T01-T02."""
from fractions import Fraction as F
from itertools import combinations

def bits(z,n): return [(z>>i)&1 for i in range(n)]
def spin(z,n): return [1]+[1-2*q for q in bits(z,n)]

def energy_bit(z,c,a,J):
    n=len(a); q=bits(z,n)
    return c+sum(a[i]*q[i] for i in range(n))-sum(J[i,j]*q[i]*q[j] for i,j in combinations(range(n),2))

def edge_coeff(c,a,J):
    n=len(a); K={}
    C=c+sum(a,F(0))/2-sum(J.values(),F(0))/4
    for i in range(n): K[0,i+1]=-a[i]/2+sum((J[min(i,j),max(i,j)] for j in range(n) if j!=i),F(0))/4
    for i,j in combinations(range(n),2): K[i+1,j+1]=-J[i,j]/4
    return C,K

def edge_energy(z,n,C,K):
    s=spin(z,n)
    return C+sum(k*s[i]*s[j] for (i,j),k in K.items())

def relabel(z,n,k):
    q=bits(z,n); q2=q[:]
    for i in range(n):
        if i!=k: q2[i]=q[i]^q[k]
    return sum(bit<<i for i,bit in enumerate(q2))

def swap_edges(K,k):
    p=lambda i:k if i==0 else (0 if i==k else i)
    return {(min(p(i),p(j)),max(p(i),p(j))):v for (i,j),v in K.items()}

def moments(values):
    N=len(values); mean=sum(values,F(0))/N
    var=sum((x-mean)**2 for x in values)/N
    third=sum((x-mean)**3 for x in values)/N
    return mean,var,third

def graph_moments(C,K,n):
    edges=[(i,j) for i in range(n+1) for j in range(i+1,n+1)]
    var=sum((v*v for v in K.values()),F(0))
    tri=F(0)
    for i,j,k in combinations(range(n+1),3):
        tri+=K.get((i,j),F(0))*K.get((i,k),F(0))*K.get((j,k),F(0))
    return C,var,6*tri

def main():
    # Exact random rational n=4 and n=5 coefficient transforms.
    for n in (4,5):
        c=F(3,7); a=[F(i+1,11) for i in range(n)]
        J={(i,j):F(i+2*j+1,17) for i,j in combinations(range(n),2)}
        C,K=edge_coeff(c,a,J)
        for z in range(1<<n):
            assert energy_bit(z,c,a,J)==edge_energy(z,n,C,K)
        k=n-2; K2=swap_edges(K,k+1)
        for z in range(1<<n):
            assert edge_energy(z,n,C,K2)==energy_bit(relabel(z,n,k),c,a,J)
        vals=[edge_energy(z,n,C,K) for z in range(1<<n)]
        assert moments(vals)==graph_moments(C,K,n)
    # Distinct n=4 spectra with identical first three moments.
    C=F(0); K_a={(0,1):F(2)}
    K_b={(0,1):F(1),(1,2):F(1),(2,3):F(1),(0,3):F(1)}
    ma=graph_moments(C,K_a,4); mb=graph_moments(C,K_b,4)
    va=sorted(edge_energy(z,4,C,K_a) for z in range(16))
    vb=sorted(edge_energy(z,4,C,K_b) for z in range(16))
    assert ma==mb==(F(0),F(4),F(0)) and va!=vb
    assert sorted(set(va))==[F(-2),F(2)]
    assert sorted(set(vb))==[F(-4),F(0),F(4)]
    # Distinct support topology: one edge versus a 4-cycle, no vertex permutation maps them.
    print('PASS n=4/n=5 exact bit-to-edge transform and relative-reference swap')
    print('PASS n=4 exact mean, variance and triangle third moment')
    print('PASS same first three moments but distinct spectra/support graphs')
    print('moments =',tuple(str(x) for x in ma))
    print('one-edge distinct spectrum/multiplicity =',[(str(x),va.count(x)) for x in sorted(set(va))])
    print('4-cycle distinct spectrum/multiplicity =',[(str(x),vb.count(x)) for x in sorted(set(vb))])

if __name__=='__main__':main()
