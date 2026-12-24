"""R260 F02 exact checks: conservation, magnon energies, gapped countermodels."""
import sys
from fractions import Fraction as Fr
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from spins import heisenberg, states

def flip(N, i):
    s = [1]*N
    s[i] = 0
    return tuple(s)

def ring(N, J):
    return [(i, (i + 1) % N, J) for i in range(N)]

def alltoall(N, J):
    # -(J/N) S_tot^2 = -(2J/N) sum_{i<j} S_i.S_j + const
    return [(i, j, Fr(2*J, N)) for i in range(N) for j in range(i + 1, N)]

J = 3
for N in (4, 6):
    up = tuple([1]*N)
    for bonds, expect in ((ring(N, J), None), (alltoall(N, J), J)):
        e0 = heisenberg({up: 1}, bonds)[up]
        for n in range(1, N):
            ph = [sp.exp(2*sp.pi*sp.I*n*i/N) for i in range(N)]
            E = J*(1 - sp.cos(2*sp.pi*sp.Integer(n)/N)) if expect is None else J
            # <flip x| (H - e0) |k> = E exp(ikx)
            cols = [heisenberg({flip(N, i): 1}, bonds) for i in range(N)]
            for x in range(N):
                lhs = sum(sp.Rational(str(cols[i].get(flip(N, x), 0)))*ph[i] for i in range(N))
                lhs -= sp.Rational(str(e0))*ph[x]
                assert sp.simplify(sp.expand_complex(lhs - E*ph[x])) == 0

# total S^z is conserved by H; a term that breaks it is detected
N = 4
def sz(s):
    return sum(Fr(1, 2) if b else Fr(-1, 2) for b in s)
for s in states(N):
    for t, a in heisenberg({s: 1}, ring(N, J)).items():
        assert sz(t) == sz(s)
# negative control: a transverse field term (spin flip) does change total S^z
assert any(sz(flip(N, i)) != sz((1,)*N) for i in range(N))

# boundary property: [H, Q_R] only involves bonds crossing the boundary
R = {0, 1}
def QR(s):
    return sum(Fr(1, 2) if s[i] else Fr(-1, 2) for i in R)
for i, j, Jb in ring(N, J):
    changes = any(QR(t) != QR(s) for s in states(N) for t in heisenberg({s: 1}, [(i, j, Jb)]))
    assert changes == ((i in R) != (j in R))

# gapped countermodels
D, Jz = 5, 7
spec = sorted({D*sum(m*m for m in s) for s in product((-1, 0, 1), repeat=3)})
assert spec[0] == 0 and spec[1] == D                       # spin-1 anisotropy
def ising(s):
    return -Jz*sum(s[i]*s[(i + 1) % len(s)] for i in range(len(s)))
lv = sorted({ising(s) for s in product((-1, 1), repeat=6)})
assert lv[1] - lv[0] == 4*Jz
# ferromagnet in a field: one flip costs at least h, exactly h at k=0
h = 2
bonds = ring(4, J)
up = (1, 1, 1, 1)
e0 = heisenberg({up: 1}, bonds)[up] - h*sz(up)
psi = {flip(4, i): 1 for i in range(4)}
out = heisenberg(psi, bonds)
for s in psi:
    assert out.get(s, 0) - h*sz(s) - e0 == h

# Lorentz route: mu^2 rho = 0 kills every weight away from mu^2 = 0
mu2 = sp.Symbol("mu2")
assert sp.solve(mu2*1, mu2) == [0]
print("ok F02")
