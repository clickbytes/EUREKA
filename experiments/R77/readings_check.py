"""Exact finite truth-table controls for R77/T03–T04."""
from itertools import product


def configs(n):
    return list(product((0,1), repeat=n))


def relative(z, ref):
    """D5-001 relative reading; ref=0 denotes original labeling."""
    if ref==0:
        return z
    k=ref-1
    return tuple(z[i] if i==k else z[i]^z[k] for i in range(len(z)))


def compatible_single(zs, ref, bit):
    vals=[z[bit] for z in zs]
    coords=list(zip(*(relative(z,ref) for z in zs)))
    return [j for j,col in enumerate(coords)
            if list(col)==vals or list(col)==[1-v for v in vals]]


def compatible_pair(zs, ref, bits):
    coord_options=[compatible_single(zs,ref,i) for i in bits]
    return any(j!=k for j in coord_options[0] for k in coord_options[1])

for n in (4,5):
    zs=configs(n)
    refs=range(n+1)
    for i in range(n):
        classes=[ref for ref in refs if compatible_single(zs,ref,i)]
        assert classes==[0,i+1], (n,i,classes)
    for i in range(n):
        for j in range(i+1,n):
            classes=[ref for ref in refs if compatible_pair(zs,ref,(i,j))]
            assert classes==[0], (n,i,j,classes)
    print(f"n={n}: one-bit class count 2; every distinct two-bit pair selects original reference")
# Explicit nongeneric warning: if E depends on one bit only, each energy level
# has 2^(n-1) configurations, so another physical bit is not a function of E.
n=4
zs=configs(n)
energy=lambda z:z[0]
for level in (0,1):
    states=[z for z in zs if energy(z)==level]
    assert len(states)==2**(n-1)
    assert len({z[1] for z in states})==2
# D5-004 n>=4 scope; n=3 is not certified by this count.
assert len(configs(3))==8
print("PASS R77/T03–T04 exact truth-table reference constraints and degeneracy control")
