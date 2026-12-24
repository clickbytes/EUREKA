"""F02: the default model satisfies all 22 statements; a few are also checked by direct computation."""
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from models import BASE, I, evaluate, failing, t, zero  # noqa: E402

assert not failing("base")
assert len(evaluate("base")) == 22

# motion Phi(t) = diag(exp(-i E t)): unitary, group, reversed by complex conjugation
s = sp.Symbol("s", real=True)
Phi = lambda u: sp.diag(*[sp.exp(-I * BASE.E[i, i] * u) for i in range(4)])
assert zero((Phi(t).H * Phi(t) - sp.eye(4)).applyfunc(sp.simplify))
assert zero((Phi(t) * Phi(s) - Phi(t + s)).applyfunc(sp.powsimp))
assert zero((Phi(t).conjugate() * Phi(t) - sp.eye(4)).applyfunc(sp.simplify))      # K Phi K Phi = 1
# resting state: Gibbs weights 2^-E, stationary and real
p = [sp.Rational(1, 2) ** BASE.E[i, i] for i in range(4)]
assert zero(BASE.omega - sp.diag(*p) / sum(p))
assert zero(BASE.G * BASE.omega - BASE.omega * BASE.G)
# control: the same motion with a damped level is not unitary
bad = sp.diag(1, sp.exp(-t), 1, 1)
assert not zero(bad.H * bad - sp.eye(4))
print("PASS F02 all 22 statements hold in the default model")
