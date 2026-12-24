"""F04: identities used in the dependence proofs, and the bounds computed from the table."""
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import models as m  # noqa: E402
from models import ALL, KEYS, VARIANTS, evaluate, failing, I  # noqa: E402

# D6/GRP: the generator of a motion on states is fixed only up to a multiple of 1 that may carry a date
E0 = sp.diag(0, 0, 1, 3)
assert m.zero(m.bare(E0 + m.t * sp.eye(4)) - m.bare(E0))
assert not m.class_ok(m.replace(ALL["base"], G=E0 + m.t * sp.eye(4), E=E0 + m.t * sp.eye(4),
                                family=m.FAMILY + m.t * sp.eye(4)))     # the convention excludes it

# D7: with weights free of the settings and PIN, Bob's weight does not depend on x
q = sp.symbols("q0:3")
bob = sp.symbols("b0:3")          # P(b | y, lambda), the same for both x by PIN
marg = [sum(q[k] * bob[k] for k in range(3)) for _x in (0, 1)]
assert sp.expand(marg[0] - marg[1]) == 0      # trivial algebra; the content is in the premises

# D2: G = (E - c)/lam with E Hermitian is Hermitian
lam, c0 = sp.symbols("lam c", real=True, nonzero=True)
h = sp.symbols("h0:4", real=True)
E = sp.Matrix([[h[0], h[2] + I * h[3]], [h[2] - I * h[3], h[1]]])
G = (E - c0 * sp.eye(2)) / lam
assert (G.H - G).applyfunc(sp.expand) == sp.zeros(2, 2)

# MES does not follow from REV: the flow variant
flow = evaluate("FLOW")
assert flow["REV"][0] and not flow["MES"][0] and flow["GRP"][0] and flow["TRV"][0]

# E2: with an indefinite form, two levels, BND, LFE, MES and PSN fail together
pair = m.replace(ALL["base"], eta=sp.diag(1, -1), E=sp.Matrix([[0, 2], [-2, 0]]))
assert not m.BND(pair)[0] and not m.LFE(pair)[0] and not m.PSN(pair)[0]
assert not m.herm(pair.E) and m.herm(pair.eta * pair.E)

# PSN can also fail on two superselected levels of zero energy. That keeps every other statement,
# with h read either as the ordinary product or as the eta-product (eta E = E here).
split = m.replace(ALL["base"], eta=sp.diag(-1, -1, 1, 1))
assert split.eta * split.E == split.E
assert [k for k in KEYS if k != "PIN" and not m.STATEMENTS[k](split)[0]] == ["PSN"]

# G8: MES without date independence gives no mirrored reversal. G(t) = e^t diag(0,1,3)
c_, tt = sp.symbols("c tt", real=True)
gaps = lambda v: (v[1] - v[0], v[2] - v[1])
assert gaps([0, 1, 3]) == (1, 2) and gaps([-3, -1, 0]) == (2, 1)
# antiunitary Theta needs e^t = e^(2c-t) for all t: true only at t = c
assert sp.expand_log(sp.log(sp.exp(tt) / sp.exp(2 * c_ - tt)), force=True) == 2 * tt - 2 * c_
# unitary Theta needs r (1, 2) = (2, 1) with r = e^t / e^(2c-t): no r
r = sp.Symbol("r", positive=True)
assert sp.solve([r - 2, 2 * r - 1], r) == []

IMPLIES = [("BND", "PSN"), ("LFE", "PSN"), ("MES", "EGN PSN"), ("REV", "RVS"), ("TRV", "REV"), ("NOS", "PIN OUT"),
           ("SVO", "CND CRT NOS OUT"), ("GRP", "ACT"), ("ACT", "EGN GRP PSN")]
AUTOMATIC = {"NRM"}
for concl, prem in IMPLIES:                              # no model in the table contradicts a proof
    for name in ALL:
        res = evaluate(name)
        assert not all(res[p][0] for p in prem.split()) or res[concl][0], (concl, name)
for name in ALL:
    assert not failing(name) & AUTOMATIC


def closure(S):
    out = set(S) | AUTOMATIC
    while True:
        new = {c for c, prem in IMPLIES if set(prem.split()) <= out} - out
        if not new:
            return out
        out |= new


def needed(fails, keys=KEYS):
    return {k for k in keys if {k} in fails.values()}


FAILS = {n: failing(n) for n in VARIANTS}
essential = needed(FAILS)
assert essential == set("RVS EGN PSN CRT CND OUT POS PIN CPS ALU EQW GDC".split())
upper = essential | {"ACT"}
assert closure(upper) == set(KEYS) and closure(essential | {"GRP"}) == set(KEYS)
assert FAILS["DATE"] == {"GRP", "ACT"} and closure(essential) != set(KEYS)
for k in upper:                        # each member fails in a model in which the other members hold
    assert any(f & upper == {k} for f in FAILS.values()), k
assert len(essential) + 1 == len(upper) == 13
assert all(closure(upper - {k}) != set(KEYS) for k in upper)

# PIN as first worded: the OUT variant breaks PIN too, so OUT is no longer shown needed
first = {n: (FAILS[n] - {"PIN"}) | ({"PIN"} if not m.PIN_first(ALL[n])[0] else set()) for n in VARIANTS}
ess_first = needed(first)
assert ess_first == essential - {"OUT"} and first["OUT"] == {"OUT", "PIN"}
assert len(ess_first) + 1 == 12 and closure(upper) == set(KEYS)

# without the three statements whose only variants change nothing observable
blind = {"PSN", "PIN", "POS"}
obs = {n: f - blind for n, f in FAILS.items()}
obs_essential = needed(obs, [k for k in KEYS if k not in blind])
assert obs_essential == set("RVS EGN CRT CND OUT NOS CPS ALU EQW GDC".split())
# the set of 11 ASSUMES PSN, PIN and POS; it does not do without them (MES, BND, LFE use PSN)
assert closure(obs_essential | {"ACT"}) != set(KEYS)
assert obs["DATE"] == {"GRP", "ACT"}
assert closure(obs_essential | {"ACT"} | blind) == set(KEYS)
print(f"PASS F04 {len(essential)} needed, 9 derived, 1 cannot fail; smallest generating set "
      f"{len(upper)} (first wording of PIN: 12 to 13); assuming PSN, PIN, POS {len(obs_essential) + 1}")
