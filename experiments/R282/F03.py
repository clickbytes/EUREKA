"""F03: the table variant x statement, controls, and planted wrong codings. `--plant` must fail."""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import models as m  # noqa: E402
from models import ALL, KEYS, STATEMENTS, VARIANTS, evaluate, failing, independent_claim  # noqa: E402

SINGLE = [n for n, (f, _, _) in VARIANTS.items() if len(f) == 1]
EXPECT = {name: set(VARIANTS[name][0]) if name in VARIANTS else set() for name in ALL}
for name in ALL:
    assert failing(name) == EXPECT[name], (name, sorted(failing(name)), sorted(EXPECT[name]))

claims = {name: VARIANTS[name][0][0] for name in SINGLE}
if "--plant" in sys.argv:
    claims["DATE"] = "GRP"          # false: the date-dependent energy also breaks ACT
for name, key in claims.items():
    if not independent_claim(name, key):
        sys.exit(f"FAIL F03: {name} is not a witness for {key}; fails {sorted(failing(name))}")
for name, key in (("DATE", "GRP"), ("DATE", "ACT"), ("FLOW", "MES"), ("p4", "NOS"), ("LABEL", "SVO")):
    assert not independent_claim(name, key), (name, key)

# the first wording of PIN breaks the OUT variant's independence
assert not m.PIN_first(ALL["OUT"])[0] and m.PIN(ALL["OUT"])[0]
assert all(m.PIN_first(ALL[n])[0] == m.PIN(ALL[n])[0] for n in ALL if n != "OUT")


# ---- planted wrong codings: does the comparison with the expected table notice them? ----
def caught(key, coding):
    """True if some model's value under the wrong coding differs from the expected one."""
    for name, model in ALL.items():
        try:
            value = bool(coding(model)[0])
        except (AssertionError, m.Undecided):
            return True
        if value != (key not in EXPECT[name]):
            return True
    return False


lenient_missed = {k for k in KEYS if not caught(k, lambda _: (True, ""))}
strict_missed = {k for k in KEYS if not caught(k, lambda _: (False, ""))}
assert lenient_missed == {"NRM", "BND", "LFE"} and not strict_missed


def one_copy(mod):                    # CPS asked of one copy only: too lenient
    e, p = m.levels(mod)
    bad = any((p[i] - p[j]) * (e[i] - e[j]) > 0 and (mod.N is None or mod.N[i, i] == mod.N[j, j])
              for i, j in itertools.combinations(range(4), 2))
    return not bad, ""


def grp_matrix(mod):                  # date independence asked of the matrix G, not of the motion
    return m.zero(mod.G.diff(m.t)), ""


def nos_relabel(mod):                 # no signalling tried with relabellings of the other side only
    flip = [[0, 1], [1, 0]]
    return all(m.rule(mod.rule, *m.data(m.turn(flip, M, m.BASES[0])))[2] ==
               m.rule(mod.rule, *m.data(M))[2] for M in m.STATES), ""


def rev_any_dates(mod):               # reversal without the condition on the dates
    if mod.kind == "dephasing":
        return False, ""
    G0 = mod.G.subs(m.t, 0)
    return m.scalar(mod.U * G0.conjugate() * mod.U.H - G0), ""


def crt_one_side(mod):                # certainty asked of the single system only
    return m.same(m.of_pure(mod.rule, [1, 0]), [1, 0]), ""


def cnd_born(mod):                    # the conditional rule forced to be the square: too strict
    for M in m.STATES:
        J, ra, _ = m.rule(mod.rule, *m.data(M))
        for a in (0, 1):
            if M[a] != [0, 0] and not m.same(J[a], [ra[a] * v for v in m.of_pure("born", M[a])]):
                return False, ""
    return True, ""


def eqw_lowest(mod):                  # equal weight asked of the lowest level only
    e, p = m.levels(mod)
    return len({p[i] for i in range(4) if e[i] == min(e)}) == 1, ""


def pos_weights(mod):                 # hidden weights asked to be non-negative, responses not
    out = m.description(mod, m.STATES[0], m.BASES[0], m.BASES[0])
    return all(o[0] >= 0 for o in out), ""


def rvs_no_state(mod):                # reversal keeps the variables; the resting state is not asked
    if mod.kind == "dephasing":
        return False, ""
    if not m.reverses(mod):
        return False, ""
    ok = all(m.zero(mod.U * A.conjugate() * mod.U.H - A) or m.zero(mod.U * A.conjugate() * mod.U.H + A)
             for A in mod.variables)
    return ok, ""


WRONG = {"EQW on the lowest level only": ("EQW", eqw_lowest),
         "POS on the weights only": ("POS", pos_weights),
         "RVS without the resting state": ("RVS", rvs_no_state),
         "CPS one copy only": ("CPS", one_copy),
         "PIN read off the rule, not the description": ("PIN", m.NOS),
         "CRT on one system only": ("CRT", crt_one_side),
         "PIN as first worded (sum)": ("PIN", m.PIN_first),
         "NOS tried with relabellings only": ("NOS", nos_relabel),
         "REV without the date condition": ("REV", rev_any_dates),
         "GRP on the matrix G": ("GRP", grp_matrix),
         "CND with the square rule": ("CND", cnd_born)}
missed = {name for name, (key, coding) in WRONG.items() if not caught(key, coding)}
assert missed == {"CPS one copy only", "CRT on one system only", "REV without the date condition",
                  "EQW on the lowest level only", "POS on the weights only",
                  "RVS without the resting state"}, missed

if __name__ == "__main__":
    cols = list(ALL)
    res = {c: evaluate(c) for c in cols}
    print("x = fails, . = holds")
    for i, c in enumerate(cols):
        what = VARIANTS[c][1] if c in VARIANTS else {"base": "default model",
                                                    "PHASE": "control: G = E + t (same motion)"}[c]
        print(f"  {i:2d} {c}: {what}")
    print("     " + " ".join(f"{i:2d}" for i in range(len(cols))) + "   kind of check (default model)")
    for k in KEYS:
        print(f"{k:4s} " + " ".join(" x" if not res[c][k][0] else " ." for c in cols)
              + "   " + res["base"][k][1])
    print("wrong codings caught: always false (all 22); always true (all but NRM, BND, LFE, which no column breaks);",
          ", ".join(sorted(set(WRONG) - missed)))
    print("wrong codings NOT caught:", ", ".join(sorted(missed)))
print(f"PASS F03 {len(SINGLE)} statements have a variant that breaks only them")
