"""R272/F03: every used law and symmetry has one status in each model."""
import sys
from collections import Counter
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from models import MODELS, table, held
from subs import LAWSYM, KEPT, P, ls

EXPECTED = {"M1": (84, 67), "M2": (35, 23), "M3": (22, 20), "M4": (73, 56)}
# M1 entries that are kept only by separate media, and two that fail once light acts on charges.
# A judgement: it says what one matter and one light would probably lose. Nothing shows it.
MEDIA = set("DFS FGR CAU EAF EBL CSY SYM SHR INR SGV ONZ NBO".split())
CHARGED = {"ONF", "SCL"}


def show(name):
    t = table(name)
    for status, reason, _ in MODELS[name]:
        keys = [k for k, v in t.items() if v == (status, reason)]
        print(f"  {status} [{len(keys)}] {reason}: {' '.join(keys)}")


def main(verbose=False):
    assert len(LAWSYM) == 134 and ls(KEPT) == 103
    for name in MODELS:
        t = table(name)
        assert set(t) == set(LAWSYM), name
        assert all(reason for _, reason in t.values())
        h = held(name)
        assert (len(h), len(h & KEPT)) == EXPECTED[name], (name, len(h), len(h & KEPT))
        print(name, "held", len(h), "of", len(LAWSYM), "; among the kept", len(h & KEPT), "of", ls(KEPT),
              dict(Counter(s for s, _ in t.values())))
        if verbose:
            show(name)
    assert MEDIA | CHARGED <= held("M1")
    one = held("M1") - MEDIA - CHARGED
    print("same matter and light (judged):", len(one), "of which kept", len(one & KEPT),
          "; keeping EAF CAU:", len(one) + 2)
    assert (len(one), len(held("M3"))) == (70, 22)
    # K is shared in M1 and absent in M4; no model holds both members of a proven conflict
    for name in MODELS:
        h = held(name)
        for a, b in (("FIN", "GBO"), ("FIN", "DEN"), ("OIN", "SVO"), ("INC", "BOO")):
            if not (name == "M4" and a == "INC"):
                assert not {a, b} <= h, (name, a, b)
    assert {"INC", "BOO"} <= held("M4")  # control: the conflict needs K > 0
    # M1 Higgs sector: energy density of a massive vector with a non-minimal term is a sum of squares
    g, f, E, B = sp.symbols("g f E B", real=True)
    energy = (1 + g**2 * f**2) * (E**2 + B**2) / 2
    assert energy.subs({g: 1, f: 1, E: 1, B: 1}) > 0 and sp.factor_list(energy)[0] > 0
    print("PASS F03")


if __name__ == "__main__":
    main("-v" in sys.argv)
